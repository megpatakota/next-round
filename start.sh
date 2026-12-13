#!/bin/sh
# Optional offline practice. The coach and this script share the same round table.
set -eu
cd "$(dirname "$0")"
umask 077
usage() {
  echo 'Usage: sh start.sh application round' >&2
  echo 'Rounds: hr manager behavioural coding design ai customer product leadership presentation final' >&2
  exit 2
}
[ "$#" -eq 2 ] || usage
case "$1" in ''|*[!A-Za-z0-9_-]*) usage;; esac
round=$(printf '%s' "$2" | tr '[:upper:]' '[:lower:]')
case "$round" in
  recruiter|screen) round=hr;;
  hiring-manager|hm) round=manager;;
  behavioral) round=behavioural;;
  fde) round=customer;;
  system-design) round=design;;
  executive) round=final;;
  hr|manager|behavioural|coding|design|ai|customer|product|leadership|presentation|final) ;;
  *) usage;;
esac
question=$(awk -F ' *[|] *' -v key="$round" '$2 == key { print $3; exit }' .agents/skills/next-round/SKILL.md)
[ -n "$question" ] || { echo 'Missing round question' >&2; exit 1; }
folder="private/$1"
log="$folder/rounds.md"
for path in private "$folder" "$log"; do
  if [ -L "$path" ]; then echo 'Use a local notes folder without symbolic links.' >&2; exit 1; fi
done
mkdir -p "$folder"
if [ ! -e "$log" ]; then
  printf '# %s\n\n' "$1" > "$log"
fi
last=$(awk '/^Next drill — / { sub(/^Next drill — /,""); if (NF) d=$0 } END { print d }' "$log")
if [ -n "$last" ] && [ "$last" != done ]; then printf 'Carry forward from this application — %s\n' "$last"; fi
printf '\n%s\n\nAnswer aloud. Repeat once, changing one thing.\nNotes — %s\n' "$question" "$log"
previous=$(awk '/^## / { header=$0 } END { print header }' "$log")
if [ "$previous" != "## $round" ]; then
  printf '\n## %s\n\n%s\n' "$round" "$question" >> "$log"
fi
