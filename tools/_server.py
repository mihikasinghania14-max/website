"""Serve a folder on a free local port in a background thread (used by prerender/verify/preview)."""
import functools, http.server, os, socket, threading


class _Quiet(http.server.SimpleHTTPRequestHandler):
    """Like GitHub Pages: /Name serves Name.html when there is no such file or folder."""
    def log_message(self, *a):
        pass

    def translate_path(self, path):
        p = super().translate_path(path)
        if not os.path.exists(p) and os.path.exists(p + '.html'):
            return p + '.html'
        return p


def serve(folder, port=0):
    handler = functools.partial(_Quiet, directory=folder)
    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, 'http://127.0.0.1:%d/' % httpd.server_address[1]
