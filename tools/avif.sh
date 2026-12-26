#!/bin/bash
# avif.sh <frames dir> <out.avif> <fps> <loops>   PNG frames -> animated AVIF with alpha
ffmpeg -v error -y -framerate $3 -pattern_type glob -i "$1/*.png" -filter_complex "[0:v]split[a][b];[a]format=gbrap,premultiply=inplace=1,scale=out_color_matrix=bt709:out_range=pc,format=yuv420p[c];[b]alphaextract,format=gray[d]" -map "[c]" -map "[d]" -c:v libaom-av1 -crf ${CRF:-24} -b:v 0 -cpu-used ${CPU:-6} -row-mt 1 -tiles 2x1 -g 240 -color_range pc -colorspace bt709 -color_primaries bt709 -color_trc iec61966-2-1 -loop $4 "$2"
