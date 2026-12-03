# Contributing

## Before you start

For a new lens or a change to a lens's behavior, open an issue first. Describe
the prompt, the expected reasoning, and the public sources that support it.

Small corrections, such as a wrong letter year or a broken link, can go
straight to a pull request. Include the original source so we can check it.

For a suspected vulnerability, do not open a public issue. Follow
[SECURITY.md](SECURITY.md) instead.

## Set up

Clone the repository and follow [AGENTS.md](AGENTS.md) to install the skill
into a scratch project. Run the offline CLI check from the repository root:

```sh
python3 skills/buffett-lens/scripts/sec_facts.py --help
python3 skills/damodaran-lens/scripts/dcf.py --help
python3 skills/damodaran-lens/scripts/damodaran_data.py datasets
```

For a change that affects the reasoning, repeat your example prompt in the
installed skill and include the old and new result. For a change to SEC
retrieval, identify the filing period and check the reported figures against
the underlying filing. Use a public ticker, not personal holdings.

## What makes a good patch

- Cite sources and use the letter year for Buffett attributions. For Damodaran, cite a dated
  post, paper, dataset or lecture; do not present a paraphrase as a quotation.
- Preserve the analyst default. A first-person imitation is opt-in.
- Add a changelog entry for a user-visible change and list the checks you ran.
- State which affected platforms and agent installations you did not test.
