export WINEPREFIX=/tmp/wp12 WINEDEBUG=-all DISPLAY=:77 XDG_RUNTIME_DIR=/run/user/0 WINEDLLOVERRIDES="mscoree,mshtml="; unset MALLOC_TRIM_THRESHOLD_ MALLOC_MMAP_THRESHOLD_ NODE_OPTIONS
pgrep Xvfb >/dev/null || (Xvfb :77 -screen 0 1600x900x24 >/dev/null 2>&1 &); pgrep openbox >/dev/null || (openbox >/dev/null 2>&1 &); sleep 1
