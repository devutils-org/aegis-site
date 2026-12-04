# Aegis Scheduler (site)

Static site about Aegis, an experimental Linux CPU scheduler (sched_ext, eBPF, Rust), and its measurements. Exported from the Claude artifact "Aegis Scheduler" (version `1796402280-ee1d`).

Changes from the artifact:
- React 18.3.1, react-dom 18.3.1 and htm 3.1.1 are served from `site/vendor/` instead of public CDNs (npm tarballs, integrity checked);
- Geist and Geist Mono (SIL OFL 1.1) are served from `site/fonts/` instead of Google Fonts, so visitors' browsers contact no third party.

The page stores three display preferences in the browser's `localStorage` (`aegis-heat-mode`, `aegis-heat-scheds`, `aegis-radar`). No server state.

## Update

1. Replace `site/index.html`.
2. `scripts/csp.py`: recomputes the hashes of the inline scripts allowed by the Content-Security-Policy.
3. Commit and push, then redeploy.

## Run locally

`docker build -t aegis-site . && docker run --rm -p 127.0.0.1:8089:8080 aegis-site`, or without Docker: `python3 -m http.server 8089 --bind 127.0.0.1 --directory site`.
