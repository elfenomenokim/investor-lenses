# Changelog

Notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.2.0]

### Added

- `damodaran-lens`, an analyst-first skill for story-to-numbers valuation, cost of capital and pricing
  versus value, built on Aswath Damodaran's published framework.
- `scripts/damodaran_data.py`: his public NYU datasets (implied equity risk premium, country risk
  premiums, cost of capital and betas and margins by industry, US and global) with the source URL and
  the dataset's as-of date on every value. Standard library only, cached locally, no bundled data.
- `scripts/dcf.py`: a transparent FCFF DCF with a growth path, margin path, sales-to-capital, a cost of
  capital path, stable-growth reinvestment and a failure probability. It prints every intermediate
  line, and `--solve growth` reverses a price into the growth it requires.
- A second marketplace plugin, `damodaran-lens`, alongside `buffett-lens`.

### Changed

- `export_public_skill.py` copies a source skill's whole `scripts/` directory and can declare a shared
  script another source skill owns, so `sec_facts.py` has one source and ships with both skills.
- `damodaran` source skill: internal tool routes moved to `local.md`; `SKILL.md` rebuilt on the public
  skill contract; quoted lines in `persona.md` replaced with paraphrase because the digest does not
  date them.

[0.2.0]: https://github.com/elfenomenokim/investor-lenses/releases/tag/v0.2.0

## [0.1.0]

### Added

- `buffett-lens`, an analyst-first skill for business quality, valuation, and capital allocation.
- A Python standard-library CLI for SEC fundamentals from U.S. company filings.
- Skills CLI, Claude Code marketplace, and manual install routes.

[0.1.0]: https://github.com/elfenomenokim/investor-lenses/releases/tag/v0.1.0
