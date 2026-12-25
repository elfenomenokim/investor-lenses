# Changelog

Notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.2.1] - 2026-12-26

### Fixed

- Asked a short question, an agent often answered from memory and did not run the SEC helper, because it was
  unsure whether it may send your contact. Both skills now say to run the helper first when a company's
  figures matter, that a set `SEC_USER_AGENT` is your agreement, and to mark recalled figures as recalled.

### Changed

- Rewrote the English and Korean READMEs around one question and a four-step first use that installs both skills.
- Moved the diagram, lens descriptions, valuation commands, sample answers, test method, file list and
  limits to `docs/details.md` and `docs/ko/details.md`.
- New repository, marketplace and social preview descriptions.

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
