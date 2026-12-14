#!/bin/bash
# Build the LinkedIn Content Kit Cowork plugin.
#   ./build.sh  -> dist/linkedin-content-kit/ and ~/Desktop/LinkedIn Content Kit for clients/
# Edit skills in ./skills and the shared rule files in ./shared, never in dist/.
set -euo pipefail
KIT="$(cd "$(dirname "$0")" && pwd)"
VERSION="$(cat "$KIT/VERSION")"
AUTHOR="${KIT_AUTHOR:-Thane & Co}"
OUT="$KIT/dist/linkedin-content-kit"
VOICE_SRC="$HOME/.claude/skills/voice-fingerprint"

rm -rf "$KIT/dist" && mkdir -p "$OUT/.claude-plugin" "$OUT/skills"

cat > "$OUT/.claude-plugin/plugin.json" <<EOF
{
  "name": "linkedin-content-kit",
  "version": "$VERSION",
  "description": "Write LinkedIn posts in your own voice across the funnel: guided brand setup, 8 reach post types, trust and relate posts on the Story Spine, lead magnets and offers on the Result Spine, branded infographics, hooks, an anti-AI pass and grading on every draft, plus LinkedIn profile and company Page rewrites.",
  "author": { "name": "$AUTHOR" }
}
EOF
cp "$KIT/PLUGIN-README.md" "$OUT/README.md"
# Cowork rejects a plugin description over 500 characters.
DESC_LEN=$(python3 -c "import json;print(len(json.load(open('$OUT/.claude-plugin/plugin.json'))['description']))")
[[ $DESC_LEN -le 500 ]] || { echo "Plugin description is $DESC_LEN chars (max 500)"; exit 1; }

# Skills: the kit's own, plus voice-fingerprint (canonical copy lives in ~/.claude/skills).
cp -R "$KIT/skills/"* "$OUT/skills/"
cp -R "$VOICE_SRC" "$OUT/skills/voice-fingerprint"

# Shared files (rules, finish line, check.py) go into every skill that writes, checks or
# grades posts. Setup, research, profile and templatizing skills don't use them.
NO_SHARED="linkedin-setup voice-fingerprint icp-profile buyer-language-miner linkedin-profile-audit linkedin-profile-optimizer linkedin-company-page-optimizer templatizing-content-patterns"
for s in "$OUT/skills/"*/; do
  name="$(basename "$s")"
  [[ " $NO_SHARED " == *" $name "* ]] && continue
  mkdir -p "$s/references"
  cp "$KIT/shared/"* "$s/references/"
  chmod +x "$s/references/check.py" 2>/dev/null || true
done
find "$OUT" \( -name ".DS_Store" -o -name "__pycache__" \) -prune -exec rm -rf {} +

# Checks: every skill has SKILL.md with name + description, and nothing personal leaks.
fail=0
for s in "$OUT/skills/"*/; do
  f="$s/SKILL.md"
  [[ -f "$f" ]] || { echo "MISSING SKILL.md: $s"; fail=1; continue; }
  grep -q "^name: $(basename "$s")$" "$f" || { echo "name mismatch: $f"; fail=1; }
  grep -q "^description:" "$f" || { echo "no description: $f"; fail=1; }
done
# The leak list names private people, clients and stories, so it lives in .leak-patterns
# (gitignored, one extended regex on one line). No file, no build.
[[ -f "$KIT/.leak-patterns" ]] || { echo "Missing .leak-patterns (private leak list). Build stopped."; exit 1; }
LEAKS="$(tr -d '\n' < "$KIT/.leak-patterns")"
if grep -rniE "$LEAKS" "$OUT/skills" "$OUT/README.md" "$KIT/START-HERE.md"; then echo "LEAK CHECK FAILED"; fail=1; fi
if grep -rn $'—\|–' "$OUT/skills" "$OUT/README.md" "$KIT/START-HERE.md" --include='*.md'; then echo "DASH CHECK FAILED"; fail=1; fi
# Every kit skill referenced must exist.
for ref in $(grep -rhoE "\b(linkedin-[a-z-]+|voice-fingerprint|icp-profile|buyer-language-miner|templatizing-content-patterns)\b" "$OUT/skills" | sort -u); do
  [[ -d "$OUT/skills/$ref" || "$ref" =~ ^(icp-profile|linkedin-brand|linkedin-writing-rules)$ ]] || echo "WARN check this reference: $ref"
done
[[ $fail == 0 ]] || { echo "BUILD FAILED"; exit 1; }

PKG="linkedin-content-kit-$VERSION.plugin"
TMP="$(mktemp -d)"
(cd "$OUT" && zip -qr "$TMP/$PKG" . -x "*.DS_Store")
DELIVER="$HOME/Desktop/LinkedIn Content Kit for clients"
# Send the client these two files. They create Desktop/LinkedIn themselves (START-HERE step 1).
rm -rf "$DELIVER" && mkdir -p "$DELIVER"
cp "$TMP/$PKG" "$DELIVER/linkedin-content-kit.plugin"
cp "$KIT/START-HERE.md" "$DELIVER/START-HERE.md"
echo "OK: v$VERSION, $(ls "$OUT/skills" | wc -l | tr -d ' ') skills -> $DELIVER"
