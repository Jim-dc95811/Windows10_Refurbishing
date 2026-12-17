#!/usr/bin/env python3
"""
Cabinet transport A/B - SENDER. Sandbox-only known-input harness.

One simulated 30 fps producer feeds a KNOWN frame sequence (each frame tagged
with its seq number + monotonic produce-time in its first 16 bytes, padded to a
realistic ~60 KB 720p-JPEG size). Serves the SAME bytes two ways so a receiver
can A/B them:

  GET /mjpeg  -> multipart/x-mixed-replace, always ships the LATEST frame
                 (the mjpeg_test_hub behaviour)
  GET /sse    -> brick6-style SSE: per-client deque, and if the client falls
                 >= CAP_FRAMES behind, drop-to-live by clearing its queue and
                 sending one keyframe (the brick6 flow-control)

No browser, no dxcam - the payload bytes are opaque; this tests the transport +
backpressure mechanics only. Sender and receiver share this host's monotonic
clock, so (recv - produced) is a REAL latency.
"""
import http.server, threading, time, struct, json, base64, socket

PORT = 9900
FPS = 30
SIZE = 60000          # bytes/frame ~ a 720p q70 full-frame JPEG
CAP_FRAMES = 3        # brick6's per-client backlog cap

_pad = b"\x00" * (SIZE - 16)


def _frame(seq):
    return struct.pack("<QQ", seq, time.monotonic_ns()) + _pad


latest = [(0, _frame(0))]
# SSE pre-rendered payload for the current frame (brick6 base64's the JPEG)
latest_sse = [b""]


def _sse_delta(seq, fbytes):
    d = base64.b64encode(fbytes).decode()
    return (("event: rect\ndata: " + json.dumps({"seq": seq, "d": d}) + "\n\n")
            + ("event: frameEnd\ndata: " + json.dumps({"seq": seq}) + "\n\n")).encode()


class _SseClient:
    __slots__ = ("q", "ev")
    def __init__(self):
        self.q = []; self.ev = threading.Event()


sse_clients = []
sse_lock = threading.Lock()


def _producer():
    seq = 1
    while True:
        fb = _frame(seq)
        latest[0] = (seq, fb)
        delta = _sse_delta(seq, fb)
        latest_sse[0] = delta
        with sse_lock:
            for cl in sse_clients:
                if len(cl.q) >= CAP_FRAMES:
                    cl.q.clear(); cl.q.append(delta)      # drop-to-live (brick6)
                else:
                    cl.q.append(delta)
                cl.ev.set()
        seq += 1
        time.sleep(1.0 / FPS)


class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass

    def do_GET(self):
        if self.path.startswith("/mjpeg"):
            self.send_response(200)
            self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            try:
                while True:
                    seq, fb = latest[0]
                    self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: "
                                     + str(len(fb)).encode() + b"\r\n\r\n" + fb + b"\r\n")
                    self.wfile.flush()
                    time.sleep(1.0 / FPS)
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            return
        if self.path.startswith("/frame"):
            seq, fb = latest[0]
            self.send_response(200)
            self.send_header("Content-Type", "image/jpeg")
            self.send_header("Content-Length", str(len(fb)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(fb)
            return
        if self.path.startswith("/mjpeg_drop"):
            # TRUE drop-to-live: small send buffer so flush() blocks fast when the
            # client is behind; while blocked the producer advances `latest`, so the
            # next loop grabs the NEWEST frame and the stale ones are never sent.
            try:
                self.connection.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 96000)
            except OSError:
                pass
            self.send_response(200)
            self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            last_sent = -1
            try:
                while True:
                    seq, fb = latest[0]
                    if seq == last_sent:
                        time.sleep(0.002); continue      # nothing new; don't resend
                    last_sent = seq
                    self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: "
                                     + str(len(fb)).encode() + b"\r\n\r\n" + fb + b"\r\n")
                    self.wfile.flush()                   # blocks when client behind -> paces + skips
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            return
        if self.path.startswith("/sse"):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            cl = _SseClient()
            with sse_lock: sse_clients.append(cl)
            try:
                while True:
                    cl.ev.wait(1.0); cl.ev.clear()
                    while cl.q:
                        self.wfile.write(cl.q.pop(0))
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            finally:
                with sse_lock:
                    if cl in sse_clients: sse_clients.remove(cl)
            return
        self.send_error(404)


def main():
    threading.Thread(target=_producer, daemon=True).start()
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()


if __name__ == "__main__":
    main()
