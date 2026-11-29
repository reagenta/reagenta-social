#!/bin/sh
# foto prodotto da reagenta.it per i motion graphic (photo item di motion.py)
mkdir -p /home/claude/work/photos && cd /home/claude/work/photos
g(){ curl -sS -o "$1.webp" "https://reagenta.it/assets/uploads/$2"; python3 -c "from PIL import Image;Image.open('$1.webp').convert('RGBA').save('$1.png')"; }
g ave562 products/p17975-1788930261-2ca74f.webp
g strep products/12358/7334.webp
g hpylori products/12362/7338.webp
g fob products/12363/7339.webp
g calpro products/12265/7241.webp
g cli1000 products/p12367-1786021983-3d74cc.webp
g pro products/p12370-1788930261-f6e6eb.webp
g buonarroti_real media/2026/10/img-8210-a23b04.webp
