# AGET home

The public AGET landing page at **https://www.aget.dev/**.

This is a dependency-free static site. GitHub Pages publishes the repository root from `main`; `CNAME` assigns the custom domain to this project site.

To preview locally, run `python3 -m http.server 8000` and open `http://localhost:8000`.

Framework source and documentation: https://github.com/aget-framework/aget.

Licensed under Apache 2.0; see [LICENSE](LICENSE).

## First-session trial

The homepage walks through a macOS trial of the supervisor template at v3.41.1. It checks the Git revision before installation and runs the wake-up script in a disposable copy. The script reports template identity. The separate two-session example documents a worker running with Codex CLI.
