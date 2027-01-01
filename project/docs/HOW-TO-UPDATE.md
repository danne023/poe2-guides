# How to send an update

1. Change the build in `guides/<build>/text/`, or a screen in `overlay/screens/`.
2. Open `overlay/versions.json`. Raise `v` of each part you changed by 1. Write 1 to 4 short news lines in `note`. For the app, also change `n`, for example 0.5.1.
3. Run `python3 make.py parts`, then the tests.
4. Copy everything in `build/site/` to GitHub. This updates the website **and** the exe.
5. Each exe finds it at the next start, or within 6 hours.

Did you change something in `overlay/program/`? That part never updates itself:

1. Raise `CORE` in `overlay/program/main.js`, `version` in `overlay/program/package.json` and `core` in `overlay/versions.json`.
2. Run `python3 make.py windows` and put the zip in a GitHub release.
