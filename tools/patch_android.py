# Capacitor 가 만든 android 프로젝트에 아이콘과 이름을 덮어씁니다.
import os, shutil, sys, glob
app = sys.argv[1]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(app, "android", "app", "src", "main", "res")
src = os.path.join(root, "icons", "android")
n = 0
for dens in os.listdir(src):
    d = os.path.join(res, dens)
    os.makedirs(d, exist_ok=True)
    for f in os.listdir(os.path.join(src, dens)):
        shutil.copy(os.path.join(src, dens, f), os.path.join(d, f)); n += 1
bg = os.path.join(res, "values", "ic_launcher_background.xml")
os.makedirs(os.path.dirname(bg), exist_ok=True)
with open(bg, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#7A5238</color>\n</resources>\n')
print("icons copied:", n)
