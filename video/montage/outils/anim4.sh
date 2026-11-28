# Recompile video/anim.typ (étapes 0 à 6) vers anim/<nom>-e<k>.png
set -e
R=${BDMC_DEPOT:?"définir BDMC_DEPOT (racine du dépôt)"}
TY=$R/rapport/.pixi/envs/default/Library/bin/typst.exe
M=$(pwd)
(cd $R && $TY query --root . video/anim.typ "<nom>" --field value) > animtmp/noms.json
rm -rf animtmp/p; mkdir -p animtmp/p
for k in 0 1 2 3 4 5 6; do
  (cd $R && $TY compile --root . --input etape=$k video/anim.typ "$M/animtmp/p/p{0p}-e$k.png" --ppi 144) &
done
wait
venv/Scripts/python.exe -I -c "
import json, glob, os, shutil
noms = json.load(open('animtmp/noms.json', encoding='utf-8'))
pages = sorted({os.path.basename(f).split('-')[0] for f in glob.glob('animtmp/p/p*-e0.png')})
assert len(pages) == len(noms), (len(pages), len(noms))
for p, n in zip(pages, noms):
    for k in range(7): shutil.copy(f'animtmp/p/{p}-e{k}.png', f'anim/{n}-e{k}.png')
print(len(noms), 'pages')"
