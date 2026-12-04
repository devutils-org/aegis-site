#!/usr/bin/env python3
"""Regenerate deploy/csp.conf from the inline <script> blocks of site/index.html.
Run after every change to site/index.html, then commit both files."""
import base64, hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "site/index.html").read_text()
hashes = ["'sha256-%s'" % base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
          for body in re.findall(r"<script>(.*?)</script>", html, re.S)]
policy = ("default-src 'none'; script-src 'self' " + " ".join(hashes) +
          "; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self';"
          " base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
(root / "deploy/csp.conf").write_text('set $csp "%s";\n' % policy)
print(f"{len(hashes)} inline scripts hashed")
