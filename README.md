# KYNG / CREATIVE — E-Sam Energy concept case study

Static site. No framework, no build step, no runtime dependencies, no third-party requests.

    python3 -m http.server 8000     # then open http://localhost:8000

Deploy by uploading this folder to any static host. The host should support byte-range
requests (all common ones do) so the video can seek.

Live at https://e-sam-case-study.vercel.app/ (Vercel, deploys from `main`). If the domain changes, update `og:image`, `og:url` and `rel="canonical"` in `index.html` and `tools/build-html.py`.

See `docs/` for the design system, technical notes, and QA record.
