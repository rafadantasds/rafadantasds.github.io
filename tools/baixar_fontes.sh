#!/bin/bash
# Recria assets/fonts a partir dos pacotes @fontsource (npm). Rode na pasta do site.
set -e
T=$(mktemp -d); cd "$T"; npm init -y >/dev/null
npm i -s @fontsource-variable/bricolage-grotesque @fontsource-variable/manrope @fontsource/caveat @fontsource/grandstander @fontsource/cause @fontsource/montserrat @fontsource/literata @fontsource/neuton
cd - >/dev/null; D=assets/fonts; mkdir -p $D; N=$T/node_modules
cp $N/@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-wght-normal.woff2 $D/bricolage.woff2
cp $N/@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2 $D/manrope.woff2
cp $N/@fontsource/caveat/files/caveat-latin-700-normal.woff2 $D/caveat-700.woff2
cp $N/@fontsource/grandstander/files/grandstander-latin-700-normal.woff2 $D/grandstander-700.woff2
cp $N/@fontsource/cause/files/cause-latin-400-normal.woff2 $D/cause-400.woff2
cp $N/@fontsource/montserrat/files/montserrat-latin-{400,500,600,700,800}-normal.woff2 $D/
cp $N/@fontsource/literata/files/literata-latin-{400,700}-normal.woff2 $N/@fontsource/literata/files/literata-latin-600-italic.woff2 $D/
cp $N/@fontsource/neuton/files/neuton-latin-400-normal.woff2 $D/
echo "fontes ok"
