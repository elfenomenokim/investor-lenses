# Demo recording

From the repository root, use Python 3, Node.js, ffmpeg with VideoToolbox, and
`vhs-safe` on PATH. The maintainer's patched VHS launcher uses a dedicated
Playwright headless shell. Stock VHS v0.12.1 can ignore the browser override
and open Google Chrome, so do not substitute it or a signed-in browser.

```sh
HEADLESS_SHELL=/path/to/dedicated/headless_shell bash docs/demo/record.sh
```

If the dedicated shell exits with `SIGTRAP` while VHS opens its loopback
terminal, repeat the command with `VHS_NO_SANDBOX=1` in that command's
environment. Use it only for this local recording, not for browsing.

The script installs the public skill in an isolated project under `.tmp/`.
The tapes start at the real `npx skills list` output to skip installer spinners.
They run the installed SEC script using a generic demo contact and a warmed
cache of actual SEC responses. The `revenue` filter hides other metrics and
keeps the source concept, form, accession and filed date for each revenue
value. The last command displays [answer.txt](answer.txt), an excerpt from a
real Claude Sonnet answer with the skill on 2026-12-03. The valuation figures
are the agent's illustrative assumptions, not a live share price.

The tapes use Catppuccin Latte/Mocha, 1200×620, 18-point text, and 45 ms
typing. The script also creates `.tmp/buffett-lens-demo.mp4`, an H.264 1280×720
light cut. Inspect the first, filing and final frames of both GIFs, plus the
MP4. The work directory printed by the script can be removed after inspection.

`frame.png` is the final light frame. Inspect it before composing the
1280×640 social card. From the repository root, with the same dedicated shell:

```sh
mkdir -p .tmp
profile="$(mktemp -d "$PWD/.tmp/demo-social.XXXXXXXX")"
"$HEADLESS_SHELL" --user-data-dir="$profile" --window-size=1280,640 \
  --force-device-scale-factor=1 --screenshot="$PWD/docs/social.png" \
  "file://$PWD/docs/demo/social.html"
```

The README's remote image URLs become live after the maintainer publishes
the updated package.
