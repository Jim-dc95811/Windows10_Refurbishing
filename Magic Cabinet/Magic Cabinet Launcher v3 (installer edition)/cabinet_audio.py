#!/usr/bin/env python3
"""
Magic Cabinet - AUDIO: the "with sound" half of the cabinet. An ISOLATED service.

Captures the VM's system audio via WASAPI loopback (PyAudioWPatch) and streams
raw PCM over a hand-rolled stdlib WebSocket to the viewer's Web Audio API. Own
process, own port (8811), ZERO shared state with the video pipe (brick6).

Architecture (v2 - the first cut stalled after ~3 s; a Wireshark capture showed
the SERVER stopped producing while the browser's TCP window stayed wide open):
  * CAPTURE via the PyAudioWPatch CALLBACK api, not a blocking stream.read().
    Blocking read on a WASAPI loopback stream stalls; the sourced examples
    (pawp_record_wasapi_loopback.py + the ChronoMonochrome gist) all use the
    callback. The callback must return fast, so it only fans PCM into per-client
    queues - never touches a socket.
  * SEND is decoupled: each client has its own bounded queue + sender thread with
    a socket send-timeout. A slow/stuck client DROPS audio (old audio is useless)
    and is dropped on timeout - it can never stall the capture callback. (This is
    the family's proven Lookout-audio design: lock-free fan-out + stuck-listener
    drop.)

Capture device (sourced): PyAudioWPatch `get_default_wasapi_loopback()` returns
the default speakers' loopback device (an INPUT device); open a paInt16 stream on
it at the device's own defaultSampleRate / maxInputChannels.

Run ON the VM, beside brick6_vm_hub.py:
    pip install PyAudioWPatch          (internet-once)
    python cabinet_audio.py
Then click the Listen button in the viewer. (The VM must have audio enabled and
something playing for there to be sound to capture.)
"""
import socket, threading, struct, hashlib, base64, json, time, sys
from collections import deque

PORT = 8811
FRAMES = 2048                 # per callback buffer (~43 ms @ 48 kHz)
QUEUE_CAP = 64                # per-client chunk backlog; beyond this, drop OLDEST (old audio is useless)
WS_MAGIC = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"   # RFC 6455 GUID

clients = []; clients_lock = threading.Lock()
cfg = {"rate": 48000, "channels": 2}
cfg_ready = threading.Event()


class _Client:
    __slots__ = ("conn", "q", "ev", "alive")
    def __init__(self, conn):
        self.conn = conn; self.q = deque(); self.ev = threading.Event(); self.alive = True


# ---- hand-rolled WebSocket (server->client only; the proven Lookout framing) ----
def ws_handshake(conn):
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = conn.recv(1024)
        if not chunk:
            return False
        data += chunk
        if len(data) > 65536:
            return False
    key = None
    for line in data.split(b"\r\n"):
        if line.lower().startswith(b"sec-websocket-key:"):
            key = line.split(b":", 1)[1].strip().decode()
    if not key:
        return False
    accept = base64.b64encode(hashlib.sha1((key + WS_MAGIC).encode()).digest()).decode()
    conn.sendall(("HTTP/1.1 101 Switching Protocols\r\n"
                  "Upgrade: websocket\r\nConnection: Upgrade\r\n"
                  "Sec-WebSocket-Accept: " + accept + "\r\n\r\n").encode())
    return True


def ws_frame(payload, opcode=0x2):
    """One unmasked server->client frame. opcode 0x1 = text, 0x2 = binary."""
    b = bytearray([0x80 | opcode])
    n = len(payload)
    if n < 126:
        b.append(n)
    elif n < 65536:
        b.append(126); b += struct.pack(">H", n)
    else:
        b.append(127); b += struct.pack(">Q", n)
    b += payload
    return bytes(b)


def sender(cl):
    """One per client: drain its queue to the socket. A stuck socket times out
    and the client is dropped - it never blocks the capture callback."""
    try:
        cl.conn.settimeout(10.0)     # generous: a video-burst stall must NOT trip this and kill audio
    except OSError:
        pass
    cfg_ready.wait(3.0)
    try:
        cl.conn.sendall(ws_frame(json.dumps(cfg).encode(), 0x1))   # text: {rate, channels}
    except (OSError, socket.timeout):
        cl.alive = False
    while cl.alive:
        cl.ev.wait(0.5); cl.ev.clear()
        while cl.q:
            try:
                chunk = cl.q.popleft()           # deque popleft is atomic in CPython
            except IndexError:
                break
            try:
                cl.conn.sendall(ws_frame(chunk, 0x2))
            except (OSError, socket.timeout):
                cl.alive = False; break
    with clients_lock:
        if cl in clients:
            clients.remove(cl)
    try:
        cl.conn.close()
    except OSError:
        pass


def client_thread(conn):
    if not ws_handshake(conn):
        try: conn.close()
        except OSError: pass
        return
    cl = _Client(conn)
    with clients_lock:
        clients.append(cl)
    sender(cl)


def capture_loop():
    try:
        import pyaudiowpatch as pyaudio
    except ImportError as e:
        print("cabinet_audio needs PyAudioWPatch:  pip install PyAudioWPatch   (", e, ")")
        cfg_ready.set(); return
    p = pyaudio.PyAudio()
    lb = None
    try:
        lb = p.get_default_wasapi_loopback()
    except Exception:
        try:
            for d in p.get_loopback_device_info_generator():
                lb = d; break
        except Exception:
            lb = None
    if lb is None:
        print("no WASAPI loopback device found - is audio enabled in the VM?")
        cfg_ready.set(); return
    cfg["rate"] = int(lb["defaultSampleRate"]); cfg["channels"] = int(lb["maxInputChannels"])
    cfg_ready.set()
    print("capturing system audio: %s  %d Hz  %d ch" % (lb["name"], cfg["rate"], cfg["channels"]))

    def cb(in_data, frame_count, time_info, status):
        # MUST return fast: only fan PCM into per-client queues, never touch a socket.
        with clients_lock:
            cur = tuple(clients)
        for cl in cur:
            cl.q.append(in_data)                 # deque append is atomic
            if len(cl.q) > QUEUE_CAP:
                try: cl.q.popleft()              # drop oldest - stale audio is useless
                except IndexError: pass
            cl.ev.set()
        return (None, pyaudio.paContinue)

    stream = p.open(format=pyaudio.paInt16, channels=cfg["channels"], rate=cfg["rate"],
                    frames_per_buffer=FRAMES, input=True, input_device_index=lb["index"],
                    stream_callback=cb)
    stream.start_stream()
    try:
        while stream.is_active():
            time.sleep(0.2)
    except Exception:
        pass
    finally:
        try: stream.stop_stream(); stream.close()
        except Exception: pass


def main():
    threading.Thread(target=capture_loop, daemon=True).start()
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("0.0.0.0", PORT)); srv.listen(16)
    print("Magic Cabinet audio on ws://<this VM's LAN IP>:%d/   Ctrl+C to stop" % PORT)
    try:
        while True:
            conn, _ = srv.accept()
            threading.Thread(target=client_thread, args=(conn,), daemon=True).start()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
