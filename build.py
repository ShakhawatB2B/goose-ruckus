#!/usr/bin/env python3
"""Build the site from src/game.html and notes.json.

Writes:
  index.html    the game as one file, with three.js inlined so a downloaded copy plays offline
  updates.json  what every copy of the game reads at start to learn about new versions
"""
import json, re, pathlib, sys

root = pathlib.Path(__file__).parent
rel = json.loads((root / 'notes.json').read_text(encoding='utf-8'))
version, notes, message = str(rel['version']), rel['notes'], rel.get('message', '')

if not re.fullmatch(r'\d+(\.\d+){0,2}', version):
    sys.exit(f'notes.json: version "{version}" should look like 1.2 or 1.2.3')
if not notes or notes[0]['v'] != version:
    sys.exit('notes.json: the first entry in "notes" should be the notes for version ' + version)
if not isinstance(message, str) or len(message) > 200:
    sys.exit('notes.json: "message" should be text of at most 200 characters')

game = (root / 'src' / 'game.html').read_text(encoding='utf-8')

def swap(pattern, new):
    global game
    game, n = re.subn(pattern, lambda m: new, game, flags=re.M)
    if n != 1:
        sys.exit(f'src/game.html: expected exactly one match for {pattern!r}, found {n}')

# version number and release notes carried inside every copy
swap(r"^const VERSION='[^']*'", "const VERSION=" + json.dumps(version).replace('"', "'"))
swap(r"^const NOTES=.*;$", "const NOTES=" + json.dumps(notes, ensure_ascii=False) + ";")
# three.js, inlined
three = (root / 'vendor' / 'three.min.js').read_text(encoding='utf-8')
if '</script' in three:
    sys.exit('vendor/three.min.js contains </script and cannot be inlined')
swap(r'^<script src="https://cdnjs\.cloudflare\.com/ajax/libs/three\.js/r128/three\.min\.js"></script>$',
     '<script>/* three.js r128, MIT licence (vendor/three-LICENSE), inlined so the game plays offline */\n' + three + '\n</script>')

(root / 'index.html').write_text(game, encoding='utf-8')
(root / 'updates.json').write_text(json.dumps({'version': version, 'message': message, 'notes': notes[:20]}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'Built version {version}: index.html ({len(game) // 1024} KB) and updates.json')
