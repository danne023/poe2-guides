# PoE2 Guide: website + Windows overlay

Four Path of Exile 2 build guides. The same guides run on a website and in a small Windows program that stays on top of the game.

## Where is what

| Folder | What is inside | Open it when you want to |
|---|---|---|
| `guides/` | The builds: texts, skill trees, gems, gear, bosses | change a build |
| `overlay/` | The Windows program | change a screen, button or feature |
| `website-src/` | The start page of the website and the game files | change the start page |
| `tools/` | Small scripts that put everything together | rarely |
| `tests/` | Checks for every screen, button, update and Windows | test a change |
| `research/` | How the damage numbers and skill trees were made | look up or redo the numbers |
| `docs/` | How to update, how it stays safe | read how it works |
| `build/` | Finished files. Made by `make.py`, never edited by hand | take the finished result |

### guides/

Every build has its own folder with the same file names:

| File | What it is |
|---|---|
| `text/01-steps-and-combos.js` | Steps per level and which buttons to press |
| `text/02-skill-tree-reasons.js` | Why you take each skill tree goal |
| `text/03-endings.js` | The endings from level 66 |
| `text/04-skills-and-gems.js` | What each skill and gem does |
| `text/05-fight-screen.js` | The moving fight picture |
| `text/06` to `08` | Weapon pictures, gear compare, weapon list |
| `text/09-ready-check.js` | The check before maps |
| `text/10`, `11` | Links between steps, how-to texts |
| `skill-tree.json` | The points of the tree and their order |
| `build.py` | Puts this build together |

- `guides/dagger` Nightfall Assassin Shadow
- `guides/shadow` Trap Infiltrator Shadow
- `guides/witch` Minion Army Witch
- `guides/duelist` Explosive Bleed Duelist. It is also the page that the other three start from, so its files have other names (`step1` to `step4`).
- `guides/shared` What all builds use: skill tree screen, farming, gems, bosses
- `guides/data` Game data: point codes, gem levels

### overlay/

| Folder | What it is | How people get a change |
|---|---|---|
| `overlay/program/` | The part that touches Windows: window, keys, save files, log reading, updater | New zip |
| `overlay/screens/` | Everything you see: `home.html`, `window.js`, `window.css` | Update inside the program |
| `overlay/versions.json` | Version number and news of every part | Raise it for each update |

## One command

```
python3 make.py guides     the four pages
python3 make.py parts      + update files for the exe
python3 make.py windows    + the Windows program and its zip
python3 make.py test       the tests that need no Windows
```

It needs Python 3 and Node.js.

Fan-made. Not affiliated with or endorsed by Grinding Gear Games.
