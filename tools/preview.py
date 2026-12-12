#!/usr/bin/env python3
"""Preview the built site locally: python3 tools/preview.py  then open the printed address."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from _server import serve  # noqa: E402
httpd, base = serve(os.path.join(ROOT, '_site'), int(sys.argv[1]) if len(sys.argv) > 1 else 8000)
print('Serving _site at', base, '(Ctrl+C to stop)')
try:
    while True:
        time.sleep(3600)
except KeyboardInterrupt:
    httpd.shutdown()
