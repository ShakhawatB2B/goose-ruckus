# Goose Ruckus

A 3D brawl between angry geese on a frozen pond. Belly-slide into rivals, honk to shove them, and knock everyone into the water before the ice gives out.

**Play:** https://shakhawatb2b.github.io/goose-ruckus/

The game is one HTML file. Use **Download to play offline** on the game's menu, or send `index.html` to a friend: it runs in any desktop browser with no internet. Each copy checks this site when it opens and shows a **Version x is out** button when there is a newer one.

## Files

| File | What it is |
| --- | --- |
| `src/game.html` | The game source. Edit this one. |
| `notes.json` | Current version, release notes, and an optional message for every player. |
| `build.py` | Builds `index.html` and `updates.json` from the two files above. |
| `index.html` | The built game, with three.js inlined. Served as the site. |
| `updates.json` | What every copy reads at start to learn about new versions. |
| `vendor/` | three.js r128 and its MIT licence. |

## Releasing a new version

1. Change the game in `src/game.html`.
2. In `notes.json`, raise `version` (for example `1.2`) and add its notes as the **first** entry of `notes`.
3. Run `python3 build.py` and commit `index.html` and `updates.json` with your changes.
4. Push to `main`. GitHub Pages updates the site within a few minutes.

Every copy anyone has, old or new, then shows the update button the next time it is opened online. The button shows the new notes and links to the site.

## Sending a message to all players

Set `message` in `notes.json` (up to 200 characters, for example `"Tournament on Friday!"`), run `python3 build.py`, and push. Every copy shows it on its menu, with or without a new version. Set it back to `""` to remove it.

## How the update check works

When the game opens, it fetches `updates.json` from the address in `UPDATES` in `src/game.html`. If `version` there is newer than the copy's own, the copy shows the newer notes and a link to the site. Offline, or if the site is down, nothing happens. Copies made before version 1.1 have no address set and never check.
