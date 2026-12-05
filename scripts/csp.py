#!/usr/bin/env python3
"""Regenerate deploy/csp.conf from site/index.html.
Run after every change to site/index.html, then commit both files.

Hashes two kinds of inline script:
- the <script> blocks of the page;
- the chart scripts that AegisApp.boot() inserts at load time (one per chart block, per language).
  They are passed to boot() as JavaScript template literals; the browser hashes the decoded text."""
import base64, hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "site/index.html").read_text()

def literals(src):
    """Decoded template literals of the AegisApp.boot({...}) argument (escapes: backslash + char)."""
    out, i = [], src.index("AegisApp.boot(") + len("AegisApp.boot(")
    end = src.index("</script>", i)
    while i < end:
        if src[i] == "`":
            i += 1; buf = []
            while src[i] != "`":
                if src[i] == "\\":
                    i += 1
                buf.append(src[i]); i += 1
            out.append("".join(buf))
        i += 1
    return out

bodies = re.findall(r"<script>(.*?)</script>", html, re.S)
dynamic = literals(html)
hashes = []
for body in bodies + dynamic:
    h = "'sha256-%s'" % base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
    if h not in hashes:
        hashes.append(h)
policy = ("default-src 'none'; script-src 'self' " + " ".join(hashes) +
          "; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self';"
          " base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
(root / "deploy/csp.conf").write_text('set $csp "%s";\n' % policy)
print(f"{len(bodies)} inline scripts and {len(dynamic)} chart scripts hashed ({len(hashes)} distinct)")
