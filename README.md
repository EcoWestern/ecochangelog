# ecochangelog

A tiny changelog generator that turns `git log` into a clean Markdown `CHANGELOG.md` using **Conventional Commits**-style parsing.

It’s intentionally simple: no config files, no SaaS, no magic.

## Install

```bash
pip install .
```

## Usage

Generate from the current repo (prints to stdout):

```bash
ecochangelog
```

Write to a file:

```bash
ecochangelog --out CHANGELOG.md
```

Limit commits:

```bash
ecochangelog --max 200
```

## Conventional commit hints

- `feat:` → Features
- `fix:` → Fixes
- `perf:` → Performance
- `docs:` → Docs
- `refactor:` → Refactors
- `test:` → Tests
- `chore:` → Chores

## License

MIT (see LICENSE).
