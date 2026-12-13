# Production Technical SEO

Five English Agent Skills for technical SEO. Which address should a person find, how can the engine discover it and what does a direct visit actually return?

| Decision | Example request |
| --- | --- |
| [seo-design](skills/seo-design/SKILL.md) | “Plan our new multilingual catalog. Which filters deserve their own URLs? Make every product reachable.” |
| [seo-audit](skills/seo-audit/SKILL.md) | “Review these template responses for Google and Yandex. Which issues reproduce, and what works?” |
| [seo-diagnosis](skills/seo-diagnosis/SKILL.md) | “Clicks fell after Tuesday's rollout. Did the categories leave the index? Here are the logs and exports.” |
| [seo-release](skills/seo-release/SKILL.md) | “Can we move these routes today? Check the mapping and identify the first reason to stop.” |
| [seo-fix](skills/seo-fix/SKILL.md) | “Fix the category header locally. Show the failing requests before and after and preserve preview exclusions.” |

For one URL, supply that URL or a capture, its intended purpose, target market and engine. For a family, include an inventory or route rules and a working example if available. State the environment, version and permitted actions. Useful partial answers are possible without webmaster access.

## Follow the evidence

- Designing the catalog? Start with [reachability](skills/seo-design/references/navigation.md), [products](skills/seo-design/references/products.md), [sitemaps](skills/seo-design/references/sitemaps.md) or [markets](skills/seo-design/references/markets.md).
- A correct screen can hide a broken first visit. Compare [rendering](skills/seo-audit/references/render.md), [cache validators](skills/seo-audit/references/cache.md), [entity data](skills/seo-audit/references/structured.md) and [field performance](skills/seo-audit/references/vitals.md) as needed.
- Missing results? Check [crawler logs](skills/seo-diagnosis/references/crawl.md) and [processed records](skills/seo-diagnosis/references/records.md). For specialized reports use [media and PDFs](skills/seo-audit/references/media.md), [News and Discover](skills/seo-audit/references/publishing.md), [provider APIs](skills/seo-diagnosis/references/providers.md) or [generative search](skills/seo-diagnosis/references/generative.md).
- Releasing changes? Decide what must pass [before rollout](skills/seo-release/references/monitor.md) and what needs evidence after recrawl.

Provider support changes. Check the linked primary documentation for the target engine and date. The instructions contain no API credentials or automatic submissions.

## Use locally

```sh
git clone https://github.com/Dankosik/production-technical-seo.git
cd production-technical-seo
```

Open a fresh Codex session in this checkout. [The discovery directory](.agents/skills) links to [skills](skills). Check that the five names appear, then ask in ordinary language or invoke one directly.

> Use $seo-audit on the supplied responses. Check only whether the public pages expose conflicting indexing instructions. Leave the project unchanged.

For another checkout, give the agent the readable absolute path to the relevant SKILL.md and retain all five sibling folders. Alternatively, copy the five folders together into that project's `.agents/skills/` without overwriting existing names. A direct path also works if a checkout lacks symlink support. No profile change, service or Python environment is needed to read the skills.

The skills cover technical discovery, delivery, index evidence and changes to their producers. Keyword research, copywriting, promotional campaigns and link acquisition are outside scope. An audit leaves the project unchanged. Request implementation explicitly for a local fix. Authorize live actions, large crawls and webmaster submissions separately.

## Try a real response

From the repository root with Python 3.11 or later, start the loopback store.

```sh
python3 lab/server.py
```

Open `http://127.0.0.1:8765/` in a browser. Visit Art and Books. Compare the document response headers in Network with the robots meta in Elements. Stop with Ctrl+C. Restart with `--patched` to replay the release or `--display-only` to change what Black means. Use `--port 0` for a free port and follow the printed address.

Then try `/client/`. Select Trail and reload. The same product seen through an in-app transition can fail on a fresh GET. Other intentionally mixed examples include `/slow/` and `/broken/`, `/legacy/books/`, `/conflict/`, `/sitemap.xml` and the English and French variants of `/locale/`. The language fixture accepts one explicit `fr` value and otherwise uses English.

[Teaching exports](lab/records/README.md) represent an imaginary search history. Local visits demonstrate page behavior only. Never submit the examples to an engine.

## Reproduce the checks

Use a disposable environment. These commands use uv, Python 3.13, PyYAML 6.0.4 and Playwright 1.66.0. Only dependency and browser setup require downloads. Keep the browser binary in a temporary directory if desired.

```sh
uv run --python 3.13 --with pyyaml==6.0.4 python evals/check.py
python3 lab/check_routes.py lab/routes/map.csv lab/routes/pass.csv
export PLAYWRIGHT_BROWSERS_PATH="$(mktemp -d)"
uv run --python 3.13 --with playwright==1.66.0 python -m playwright install chromium --only-shell
uv run --python 3.13 --with playwright==1.66.0 python -m unittest discover -s lab -v
uv run --python 3.13 --with playwright==1.66.0 python lab/capture.py all
```

The [offline route check](lab/routes/README.md) compares captured redirects and page identities to an approved map. It distinguishes observed failures from missing evidence. The [package checker](evals/check.py) reads metadata, local inline links, reachable references and paired cases. HTTPS targets receive syntax checks only.

[CI](.github/workflows/check.yml) runs the package, route and loopback tests on pull requests and on main. Linux hosts missing browser libraries can use the install command in the workflow. No site or search account is required. The [evaluation guide](evals/README.md) covers 40 cases, including ten pairs and a local implementation exercise. Model trials are separate from CI.

## License

Copyright © 2026 Dankosik. You may use this project under either the [MIT License](LICENSE-MIT) or the [Apache License 2.0](LICENSE-APACHE).
