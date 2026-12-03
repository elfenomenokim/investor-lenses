#!/usr/bin/env bash
# Record the real public installer, SEC output, and a saved agent answer.
if [[ ${1:-} == --session ]]; then
  : "${DEMO_WORK:?Run docs/demo/record.sh first}"
  export HOME="$DEMO_WORK/home" TMPDIR="$DEMO_WORK/tmp"
  export npm_config_userconfig=/dev/null npm_config_ignore_scripts=true
  export npm_config_cache="$DEMO_WORK/npm" npm_config_update_notifier=false
  export SEC_USER_AGENT='Demo User demo@example.com' SEC_FACTS_CACHE="$DEMO_WORK/sec-cache"
  export DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
  unset PROMPT_COMMAND HISTFILE
  PS1='$ '
  cd "$DEMO_WORK/project"
  revenue() {
    awk '
      NR == 1 { print; next }
      NR == 2 { sub(/, fetched .*/, ""); print; print ""; next }
      /^FY[0-9]/ { year=$1; next }
      /^  Revenue / {
        printf "%s Revenue %s USD\n", year, $2
        $1=$2=""; sub(/^ +/, "")
        print "       " $0
      }
    '
  }
  return
fi

set -euo pipefail
cd "$(dirname "$0")/../.."
: "${HEADLESS_SHELL:?Set HEADLESS_SHELL to a dedicated headless_shell executable}"
case "$(basename "$HEADLESS_SHELL")" in
  headless_shell|chrome-headless-shell) ;;
  *) echo 'Refusing a browser other than the dedicated headless shell' >&2; exit 2 ;;
esac
[[ -x "$HEADLESS_SHELL" ]] || { echo 'Headless shell is not executable' >&2; exit 2; }
mkdir -p .tmp
export DEMO_WORK
DEMO_WORK="$(mktemp -d "$PWD/.tmp/demo-record.XXXXXXXX")"
mkdir -p "$DEMO_WORK"/{home,tmp,project,sec-cache}
cp docs/demo/answer.txt "$DEMO_WORK/project/"
(
  source docs/demo/record.sh --session
  npx --yes skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes \
    > "$DEMO_WORK/install.log" 2>&1
  # Warm the real SEC cache so the recording does not depend on network speed.
  python3 .agents/skills/buffett-lens/scripts/sec_facts.py KO --years 3 >/dev/null
)

for theme in light dark; do
  VHS_BROWSER="$HEADLESS_SHELL" vhs-safe "docs/demo/$theme.tape"
  ffmpeg -y -v error -sseof -0.25 -i "docs/demo/$theme.gif" \
    -frames:v 1 "$DEMO_WORK/$theme-last.png"
done
cp "$DEMO_WORK/light-last.png" docs/demo/frame.png
ffmpeg -y -v error -ignore_loop 1 -i docs/demo/light.gif \
  -vf 'fps=30,pad=1280:720:(ow-iw)/2:(oh-ih)/2:0xeff1f5' -an \
  -c:v h264_videotoolbox -allow_sw 1 -profile:v high -q:v 60 -pix_fmt yuv420p \
  -movflags +faststart .tmp/buffett-lens-demo.mp4
printf 'Recorded GIFs and MP4. Inspect docs/demo/frame.png and %s/dark-last.png\n' "$DEMO_WORK"
