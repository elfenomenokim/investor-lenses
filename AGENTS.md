# Investor Lenses

## Set up for a user

1. From the project that should receive the skill, run `node --version` and
   `npx --version`. Both should print a version. Use a supported Node.js LTS
   release; install Node.js from [nodejs.org](https://nodejs.org/) if needed.
   Run `python3 --version` for the SEC helper. It should print Python 3.10
   or newer; on Windows try `py -3 --version` and use `py -3` in place of
   `python3`.
2. For Claude Code or Codex, run the skills installer for the user's agent.
   This is a project install, not an install into the user's global config.
   Run the command matching the agent they use:

   ```sh
   npx --yes skills add elfenomenokim/investor-lenses --skill buffett-lens --agent claude-code --yes
   npx --yes skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
   ```

   For the valuation skill, swap `--skill buffett-lens` for `--skill damodaran-lens`.

   If `npx` is unavailable, copy the whole `skills/buffett-lens` or
   `skills/damodaran-lens` directory from a release into the project's
   `.claude/skills/` or `.agents/skills/`.
3. There is no sign-in step in the skill. If the agent asks before running
   commands or reaching the SEC, tell the user: “Allow the Python command to
   fetch public SEC filings if you want current fundamentals.” The helper
   needs `SEC_USER_AGENT`, an SEC request contact documented in
   [README.md](README.md). Do not provide or assume a contact for the user.
4. Run `python3 .agents/skills/buffett-lens/scripts/sec_facts.py --help`
   (use `.claude/skills/` if installed there manually). Success prints
   `usage:`. Load the installed skill and confirm it opens both
   `references/persona.md` and `references/work.md` before answering a
   substantive prompt.
5. If the installer cannot find the skill, check the repo and skill names
   against the install command. If the script is missing, recopy the entire
   folder and verify that it contains `scripts/sec_facts.py`. If a data call
   fails, check network access, SEC request contact, and issuer coverage
   before interpreting missing data.

## Working in the repo

- `skills/buffett-lens/SKILL.md` and `skills/damodaran-lens/SKILL.md` route
  analysis. Keep the reasoning sources under `references/` and the helpers under
  `scripts/`. Both skills are generated from the private source by
  `export_public_skill.py`; edit the source, not the generated folder.
- Run `python3 skills/buffett-lens/scripts/sec_facts.py --help` and
  `python3 skills/damodaran-lens/scripts/dcf.py --help` from the repo root. Both
  need no network. GitHub Actions runs the SEC check on Linux, macOS, and Windows.
- If you edit the manifests, run `claude plugin validate --strict .` from
  the repository root. Test install changes in a separate scratch project.
- Test substantive prompts with public companies, and state the filing
  period. Do not send user holdings, login details, or local data to the SEC.
- Never treat a period-end figure as a current stock price. Ask for a dated
  price when the conclusion depends on one.
- Match the source and user-facing examples in both READMEs when updating a
  command. Do not claim a platform or result you did not observe.

## Code Review Rules

- Flag any change that adds a non-standard-library import to `scripts/sec_facts.py`, `scripts/damodaran_data.py` or `scripts/dcf.py`, hardcodes a contact or credential, or drops value provenance.
- Flag README or SKILL.md claims that no file in `evals/` or the SEC source supports.
- Flag quotations attributed to Warren Buffett, Charlie Munger or Aswath Damodaran that lack a dated source or link, or exceed two sentences.
- Keep `SKILL.md` frontmatter to Agent Skills fields; the name must match the folder.
