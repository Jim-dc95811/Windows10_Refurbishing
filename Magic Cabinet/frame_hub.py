#!/usr/bin/env python3
"""
Magic Cabinet - FRAME probe (road-A, done right). STANDALONE: own port (8821),
own process, touches nothing in brick6.

The sandbox A/B proved it: a PUSH stream (SSE or naive multipart MJPEG) compounds
latency to seconds once the client can't keep up - the backlog lives in TCP
buffers and is read oldest-first, so no buffer/format tweak saves it. The only
thing that stayed bounded (18 ms even under a 2x-too-slow client) was
ONE-FRAME-IN-FLIGHT request/ack: the client asks for a frame, the server returns
the NEWEST capture, the client doesn't ask again until it has shown that one.
That is the documented idiom (Vercel agent-browser's ack-pacing; the openmv
shared-latest-slot server; "newest over complete" beats latency drift).

This probe implements it with NATIVE browser decode (plain <img>, no canvas / no
createImageBitmap / no base64) and DOUBLE-BUFFERING (two stacked <img>s, opacity
swap on load) so frame swaps don't flicker.

The ONE question it answers on the Win10: does native <img> decode hold a good
fps? The on-screen readout IS the verdict:
  * fps stays ~24-30, smooth      -> native decode keeps up -> road A works.
  * fps low but STEADY (no lag)   -> client decode-limited but graceful (one-in-
                                     flight guarantees it never lags behind live);
                                     then lower resolution/fps, or go WebRTC/H.264.

Run ON the VM, beside brick6:   python frame_hub.py
Then on the Win10 browser open: http://<VM-LAN-IP>:8821/
Deps already on the VM: dxcam, opencv-python (cv2).
"""
import http.server, threading, time, sys
try:
    import dxcam, cv2
except ImportError as e:
    print("frame_hub needs dxcam + opencv-python:", e); sys.exit(1)

PORT = 8821
JPEG_Q = 70
FPS = 30

cam = dxcam.create(output_color="BGR")
_first = None
for _ in range(200):
    _first = cam.grab()
    if _first is not None:
        break
    time.sleep(0.02)
if _first is None:
    print("capture returned no frame - is the VM display active?"); sys.exit(1)
H, W = _first.shape[:2]
print("frame probe: capturing %dx%d full frames -> :%d" % (W, H, PORT))


def _enc(bgr):
    ok, buf = cv2.imencode(".jpg", bgr, [int(cv2.IMWRITE_JPEG_QUALITY), JPEG_Q])
    return buf.tobytes() if ok else None


# One capture loop -> a single (seq, jpeg) "latest" slot (the openmv shared-slot
# pattern). Every /frame request reads the slot; no per-client capture.
latest = [(0, _enc(_first))]


def _producer():
    seq = 1
    while True:
        try:
            f = cam.grab()                 # None when nothing changed on the desktop
            if f is not None:
                j = _enc(f)
                if j:
                    latest[0] = (seq, j); seq += 1
            time.sleep(1.0 / FPS)
        except Exception:
            time.sleep(0.01)


# Double-buffered <img> viewer: load the next frame into the hidden <img>, and
# only when it has decoded (onload) show it + hide the other + request the next.
# One frame in flight, native decode, no flicker.
_PAGE = (
    b"<!doctype html><meta charset=utf-8><title>Magic Cabinet - frame probe</title>"
    b"<style>html,body{margin:0;height:100%;background:#000;overflow:hidden}"
    b"#stage{position:fixed;inset:0}#stage img{position:absolute;inset:0;width:100%;height:100%;"
    b"object-fit:contain;opacity:0;transition:none}"
    b"#hud{position:fixed;left:8px;top:6px;font:13px system-ui,sans-serif;color:#7CFC9A;"
    b"background:rgba(0,0,0,.45);padding:3px 8px;border-radius:6px;z-index:9}</style>"
    b"<div id=stage><img id=a><img id=b></div><div id=hud>starting...</div>"
    b"<script>"
    b"var im=[document.getElementById('a'),document.getElementById('b')],cur=0,n=0,shown=0,"
    b"t0=performance.now();"
    b"function load(){var nx=im[1-cur];"
    b"nx.onload=function(){nx.style.opacity=1;im[cur].style.opacity=0;cur=1-cur;shown++;load();};"
    b"nx.onerror=function(){setTimeout(load,200);};"
    b"nx.src='/frame?x='+(n++);}"          # server returns the NEWEST frame
    b"load();"
    b"setInterval(function(){var now=performance.now(),fps=shown/((now-t0)/1000);"
    b"document.getElementById('hud').textContent='live \\u00b7 '+fps.toFixed(1)+' fps \\u00b7 '"
    b"+shown+' frames/s';shown=0;t0=now;},1000);"
    b"</script>")


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(_PAGE)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(_PAGE)
            return
        if self.path.startswith("/frame"):
            # long-poll: wait until a frame NEWER than the one present when the
            # request arrived exists, then return it. So a GET never returns an
            # identical frame (no busy-spin on a static screen), and a slow client
            # that asks again later gets the newest (intermediates skipped).
            start_seq = latest[0][0]
            deadline = time.time() + 5.0
            while latest[0][0] <= start_seq and time.time() < deadline:
                time.sleep(0.003)
            seq, j = latest[0]
            try:
                self.send_response(200)
                self.send_header("Content-Type", "image/jpeg")
                self.send_header("Content-Length", str(len(j)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(j)
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            return
        self.send_error(404)


def main():
    threading.Thread(target=_producer, daemon=True).start()
    print("open  http://<this VM's LAN IP>:%d/  on the Win10 (or http://localhost:%d/ here)  Ctrl+C to stop"
          % (PORT, PORT))
    try:
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
