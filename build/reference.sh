#!/usr/bin/env bash
# Extract the retail binaries -- the engine (Lithtech.exe, server.dll,
# ltmsg.dll, cdaudio.dll), the CD-key check engine32.dll, clientfx.fxd, the
# launcher Nakatomi.exe, and the game DLLs (CShell.dll, Object.lto out of
# Nakatomi3.rez; CRes.dll, SRes.dll out of Nakatomi.rez: build/retail.py)
# -- from the installed retail game (build/retail.sh) into out/reference/,
# with their function and vtable tables (<stem>-functions.csv,
# <stem>-vtables.csv), for the checks that compare our build against them.
# Nothing in the build reads them, and nothing in out/reference/ is ever
# run.
#
#   build/reference.sh            (in the build container, or on a host with
#                                  Python 3; no Wine involved)
set -e
cd "$(dirname "${BASH_SOURCE[0]}")/.."
source build/retail.sh
python3 ext/tools/retailextract.py reference "$(retail_dir)" out/reference

# The function table of each image (ext/tools/enumfuncs.py --csv): addr,
# size, how the start was found, and the name an error-tag literal or export
# gives it. The reconstruction tools read these; like the images, they are
# derived, never committed. ltmsg.dll is resources only.
for pair in lithtech:Lithtech.exe server:server.dll cdaudio:cdaudio.dll \
            engine32:engine32.dll clientfx:clientfx.fxd Nakatomi:Nakatomi.exe \
            CShell:CShell.dll Object:Object.lto CRes:CRes.dll SRes:SRes.dll; do
    python3 ext/tools/enumfuncs.py "out/reference/${pair#*:}" \
        --csv "out/reference/${pair%%:*}-functions.csv" | tail -1
done
# ... and the vtables of the C++ images, one row per slot
# (ext/tools/vtabaudit.py), which ext/tools/vtabcheck.py compares our
# linked images against.
for pair in lithtech:Lithtech.exe server:server.dll clientfx:clientfx.fxd \
            CShell:CShell.dll Object:Object.lto; do
    python3 ext/tools/vtabaudit.py "out/reference/${pair#*:}" \
        --csv="out/reference/${pair%%:*}-vtables.csv" | tail -1
done
