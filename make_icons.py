import os, shutil
from PIL import Image
sizes = {'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}
res = 'android/app/src/main/res'
shutil.rmtree(res + '/mipmap-anydpi-v26', ignore_errors=True)
src = Image.open('icon.png').convert('RGB')
for k, v in sizes.items():
    d = f'{res}/mipmap-{k}'
    os.makedirs(d, exist_ok=True)
    for n in ('ic_launcher.png', 'ic_launcher_round.png', 'ic_launcher_foreground.png'):
        src.resize((v, v), Image.LANCZOS).save(f'{d}/{n}')
