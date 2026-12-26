#!/bin/bash
# render.sh <assets dir>   films each cartoon SVG into a 60 fps animated AVIF beside it
cd "$(dirname "$0")/.."; A=${1:-assets}; F=$(mktemp -d); export RAIN=60
python3 tools/film.py $A/hacker.svg $F/hacker 12.18 60 & (python3 tools/film.py $A/wiretap.svg $F/wiretap 8 60; python3 tools/film.py $A/termstream.svg $F/termstream 9 60; python3 tools/film.py $A/stowaway.svg $F/stowaway 8 60) & wait
for n in wiretap termstream stowaway; do tools/avif.sh $F/$n $A/$n.avif 60 10; done
CRF=32 CPU=4 tools/avif.sh $F/hacker $A/hacker.avif 60 10   # the banner loads first, so it is squeezed harder
echo FRAMES $F; echo RENDERED
