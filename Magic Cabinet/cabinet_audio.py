#!/usr/bin/env python3
"""
Magic Cabinet - AUDIO: the "with sound" half of the cabinet. An ISOLATED service.

Captures the VM's system audio via WASAPI loopback (PyAudioWPatch) and streams
raw PCM over a hand-rolled stdlib WebSocket to the viewer's Web Audio API. Own
process, own port (8811), ZERO shared state with the video pipe (brick6) - audio
up/down/absent never touches the mirror. Same wall + the same proven stdlib-WS +
Web-Audio pattern the family's Lookout audio used; only the capture end is new
(ALSA arecord -> Windows WASAPI loopback).

Capture (sourced): PyAudioWPatch `get_default_wasapi_loopback()` returns the
default speakers' loopback device, which is an INPUT device; open a paInt16
stream on it at the device's own defaultSampleRate / maxInputChannels and read().

Run ON the VM, beside brick6_vm_hub.py:
    pip install PyAudioWPatch          (internet-once)
    python cabinet_audio.py
Then click the Listen button in the viewer. (The VM must have audio enabled and
something playing for there to be sound to capture.)
"""
import socket, threading, struct, hashlib, base64, json, time, sys

PORT = 8811
CHUNK = 2048                 # frames per read (~43 ms @ 48 kHz)
WS_MAGIC = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"   # RFC 6455 GUID

clients = []; clients_lock = threading.Lock()
cfg = {"rate": 48000, "channels": 2}
cfg_ready = threading.Event()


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


def client_thread(conn):
    if not ws_handshake(conn):
        try: conn.close()
        except OSError: pass
        return
    cfg_ready.wait(3.0)                       # don't announce a format before capture settled it
    cl = {"conn": conn, "alive": True}
    try:
        conn.sendall(ws_frame(json.dumps(cfg).encode(), opcode=0x1))   # text: {rate, channels}
    except OSError:
        try: conn.close()
        except OSError: pass
        return
    with clients_lock:
        clients.append(cl)
    try:
        conn.settimeout(1.0)
        while cl["alive"]:
            try:
                if not conn.recv(1024):      # client closed the socket
                    break
            except socket.timeout:
                continue
            except OSError:
                break
    finally:
        cl["alive"] = False
        with clients_lock:
            if cl in clients:
                clients.remove(cl)
        try: conn.close()
        except OSError: pass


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
        cfg_ready.set()                      # unblock clients (they'll just get silence)
        return
    cfg["rate"] = int(lb["defaultSampleRate"]); cfg["channels"] = int(lb["maxInputChannels"])
    cfg_ready.set()
    print("capturing system audio: %s  %d Hz  %d ch" % (lb["name"], cfg["rate"], cfg["channels"]))
    stream = p.open(format=pyaudio.paInt16, channels=cfg["channels"], rate=cfg["rate"],
                    frames_per_buffer=CHUNK, input=True, input_device_index=lb["index"])
    while True:
        try:
            data = stream.read(CHUNK, exception_on_overflow=False)
        except Exception:
            time.sleep(0.01); continue
        frame = ws_frame(data, opcode=0x2)
        with clients_lock:
            dead = []
            for cl in clients:
                try:
                    cl["conn"].sendall(frame)
                except OSError:
                    cl["alive"] = False; dead.append(cl)
            for cl in dead:
                if cl in clients:
                    clients.remove(cl)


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
