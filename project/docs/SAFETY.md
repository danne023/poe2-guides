# How it stays safe

- It never presses keys, never changes game files, never reads the game memory or the screen.
- It opens the log of the game (`Client.txt`) for reading only, and only when you switch that on. Chat is skipped.
- Only `overlay/program/update.js` uses the internet. It can read from one address: `danne023.github.io/poe2-guides/app/`.
- The screens have no internet and no access to Windows. So an update of a screen or build cannot reach them either.
- Every update is checked (size, sha256, structure) and tried in a hidden window first. The version before stays on the PC.
- The updates are not signed. Who controls the GitHub account controls the updates, so the account needs two-step login.
- Nobody can promise that a tool beside the game is 100% safe. The makers of the game do not promise it for any tool.
