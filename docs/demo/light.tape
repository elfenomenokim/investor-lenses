Output docs/demo/light.gif
Set Shell bash
Set FontSize 18
Set Width 1200
Set Height 620
Set Padding 28
Set Theme "Catppuccin Latte"
Set TypingSpeed 45ms
Set WindowBar Colorful
Set BorderRadius 10
Set Framerate 15
Hide
Set TypingSpeed 0
Sleep 500ms
Type 'source docs/demo/record.sh --session'
Enter
Sleep 700ms
Type 'clear; printf "%s\n\n" "buffett-lens | Codex quick start"'
Enter
Sleep 550ms
Show
Set TypingSpeed 45ms
Type "npx skills list --agent codex"
Enter
Sleep 4.5s
Ctrl+L
Type "python3 .agents/skills/buffett-lens/scripts/sec_facts.py KO --years 3 | revenue"
Enter
Sleep 5.5s
Ctrl+L
Type "cat answer.txt"
Enter
Sleep 7.2s
