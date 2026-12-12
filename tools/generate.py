#!/usr/bin/env python3
"""Generator ColorOS 17 style icon pack: 25 glyph x 20 palet = 500 ikon."""
import os, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
PKG = "com.coloros17.iconpack"
RES = f"{ROOT}/app/src/main/res"
for d in ["drawable-nodpi","xml","values","layout"]: os.makedirs(f"{RES}/{d}", exist_ok=True)
os.makedirs(f"{ROOT}/app/src/main/assets", exist_ok=True)
os.makedirs(f"{ROOT}/app/src/main/java/{PKG.replace('.','/')}", exist_ok=True)
os.makedirs(f"{ROOT}/.github/workflows", exist_ok=True)

GLYPHS = {  # path 24x24, fillType
 "chat":("M4,4h16v12H9l-5,4z","nonZero"),
 "play":("M8,5v14l11,-7z","nonZero"),
 "heart":("M12,21l-1.5,-1.4C5.4,15 2,12 2,8.5 2,5.4 4.4,3 7.5,3c1.7,0 3.4,0.8 4.5,2.1C13.1,3.8 14.8,3 16.5,3 19.6,3 22,5.4 22,8.5c0,3.5 -3.4,6.5 -8.5,11.1z","nonZero"),
 "star":("M12,2l3,7h7l-5.5,4.5 2,7.5L12,17l-6.5,4 2,-7.5L2,9h7z","nonZero"),
 "home":("M12,3L2,12h3v9h6v-6h2v6h6v-9h3z","nonZero"),
 "mail":("M3,5h18v2l-9,6 -9,-6z M3,9.5l9,6 9,-6V19H3z","nonZero"),
 "bolt":("M13,2L4,14h7l-1,8 9,-12h-7z","nonZero"),
 "cloud":("M6.5,19a4.5,4.5 0 0,1 -0.5,-9 6,6 0 0,1 11.5,1.5 3.8,3.8 0 0,1 -0.5,7.5z","nonZero"),
 "pin":("M12,2a7,7 0 0,0 -7,7c0,5 7,13 7,13s7,-8 7,-13a7,7 0 0,0 -7,-7z M12,6.5a2.5,2.5 0 1,1 -0.01,0z","evenOdd"),
 "note":("M9,3v11.5a3.5,3.5 0 1,0 2,3.2V8h6V3z","nonZero"),
 "clock":("M12,2a10,10 0 1,0 0.01,0z M12,4a8,8 0 1,1 -0.01,0z M11,6h2v6l4,2 -1,1.6 -5,-3z","evenOdd"),
 "camera":("M9,3L7.2,5H4a2,2 0 0,0 -2,2v12a2,2 0 0,0 2,2h16a2,2 0 0,0 2,-2V7a2,2 0 0,0 -2,-2h-3.2L15,3z M12,8a5,5 0 1,1 -0.01,0z","evenOdd"),
 "cart":("M3,3h3l1,3h14l-2,8H8.5L8,16h11v2H6l1.4,-4L5,5H3z M9,19.5a1.5,1.5 0 1,0 0.01,0z M17,19.5a1.5,1.5 0 1,0 0.01,0z","nonZero"),
 "game":("M7,8h10a5,5 0 0,1 5,5v1a3,3 0 0,1 -5.3,1.9L15,14H9l-1.7,1.9A3,3 0 0,1 2,14v-1a5,5 0 0,1 5,-5z","nonZero"),
 "phone":("M6.6,10.8c1.4,2.8 3.8,5.1 6.6,6.6l2.2,-2.2c0.3,-0.3 0.7,-0.4 1,-0.2 1.1,0.4 2.3,0.6 3.6,0.6 0.6,0 1,0.4 1,1V20c0,0.6 -0.4,1 -1,1C10.6,21 3,13.4 3,4c0,-0.6 0.4,-1 1,-1h3.5c0.6,0 1,0.4 1,1 0,1.3 0.2,2.5 0.6,3.6 0.1,0.3 0,0.7 -0.2,1z","nonZero"),
 "folder":("M2,5a2,2 0 0,1 2,-2h5l2,2h9a2,2 0 0,1 2,2v11a2,2 0 0,1 -2,2H4a2,2 0 0,1 -2,-2z","nonZero"),
 "book":("M4,3h13a3,3 0 0,1 3,3v15H7a3,3 0 0,1 -3,-3z","nonZero"),
 "wallet":("M3,6a2,2 0 0,1 2,-2h14v3h-1V6H5v1h16v13H5a2,2 0 0,1 -2,-2z","nonZero"),
 "bell":("M12,22a2,2 0 0,0 2,-2h-4a2,2 0 0,0 2,2z M18,16v-5a6,6 0 0,0 -4.5,-5.8V4.5a1.5,1.5 0 0,0 -3,0v0.7A6,6 0 0,0 6,11v5l-2,2v1h16v-1z","nonZero"),
 "globe":("M12,2a10,10 0 1,0 0.01,0z M12,4a8,8 0 1,1 -0.01,0z M11,6h2v5h5v2h-5v5h-2v-5H6v-2h5z","evenOdd"),
 "lock":("M6,10V8a6,6 0 0,1 12,0v2h1a1,1 0 0,1 1,1v10a1,1 0 0,1 -1,1H5a1,1 0 0,1 -1,-1V11a1,1 0 0,1 1,-1z M8.5,10h7V8a3.5,3.5 0 0,0 -7,0z","evenOdd"),
 "search":("M10,3a7,7 0 1,0 0.01,0z M10,5a5,5 0 1,1 -0.01,0z M15.5,17l1.5,-1.5 5,5 -1.5,1.5z","evenOdd"),
 "person":("M12,3a4.5,4.5 0 1,0 0.01,0z M4,21a8,8 0 0,1 16,0z","nonZero"),
 "calendar":("M5,4h1V2h2v2h8V2h2v2h1a2,2 0 0,1 2,2v14a2,2 0 0,1 -2,2H5a2,2 0 0,1 -2,-2V6a2,2 0 0,1 2,-2z M5,9v11h14V9z","evenOdd"),
 "image":("M4,4h16a1,1 0 0,1 1,1v14a1,1 0 0,1 -1,1H4a1,1 0 0,1 -1,-1V5a1,1 0 0,1 1,-1z M5,18h14l-4.5,-5.5 -3,3.5 -2,-2.5z M8,7.5a1.7,1.7 0 1,0 0.01,0z","evenOdd"),
}
PALETTES = {  # nama: (atas, bawah) gradasi lembut ala ColorOS
 "blue":("5BA8FF","2F6BFF"),"sky":("6EDCFF","2FA8F0"),"teal":("4FE3C1","14A98F"),"green":("7BE08A","2DB45A"),
 "lime":("B8E655","6FB52B"),"yellow":("FFD95A","F5A623"),"orange":("FFAE5A","FF6B2C"),"red":("FF7A7A","E5383B"),
 "pink":("FF8FB8","E83E8C"),"magenta":("F26BE0","B63CE0"),"purple":("A58BFF","6A4BFF"),"indigo":("7A8BFF","3A44D8"),
 "navy":("4A6FA5","1F3A6E"),"slate":("8E9BAE","4B5668"),"graphite":("6B7280","2B2F38"),"brown":("C8946B","7A4E2D"),
 "mint":("9FF0D6","3DBE9A"),"coral":("FF9A8B","FF5E62"),"gold":("FFE08A","D9A21B"),"cyan":("5AE0F0","1AA5C8"),
}
SQ = "M54,0C90,0 108,18 108,54C108,90 90,108 54,108C18,108 0,90 0,54C0,18 18,0 54,0z"
GLOSS = "M0,54C0,18 18,0 54,0C90,0 108,18 108,54C80,64 28,64 0,54z"
HDR = '<?xml version="1.0" encoding="utf-8"?>\n<vector xmlns:android="http://schemas.android.com/apk/res/android" xmlns:aapt="http://schemas.android.com/aapt" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">\n'
def grad(path, c1, c2, y2=108):
    return f'<path android:pathData="{path}"><aapt:attr name="android:fillColor"><gradient android:type="linear" android:startX="54" android:startY="0" android:endX="54" android:endY="{y2}" android:startColor="{c1}" android:endColor="{c2}"/></aapt:attr></path>\n'
def glyph(g, color, dy=0):
    p, ft = GLYPHS[g]
    return f'<group android:translateX="25.2" android:translateY="{25.2+dy}" android:scaleX="2.4" android:scaleY="2.4"><path android:fillColor="{color}" android:fillType="{ft}" android:pathData="{p}"/></group>\n'
names = []
for g in GLYPHS:
    for pn,(a,b) in PALETTES.items():
        n = f"icon_{g}_{pn}"; names.append(n)
        x = HDR + grad(SQ,"#"+a,"#"+b) + grad(GLOSS,"#4DFFFFFF","#00FFFFFF",64) + glyph(g,"#33000000",1.2) + glyph(g,"#FFFFFFFF") + "</vector>\n"
        open(f"{RES}/drawable-nodpi/{n}.xml","w").write(x)
# helper untuk ikon yang belum ada di pack (iconback/mask/upon)
open(f"{RES}/drawable-nodpi/iconback.xml","w").write(HDR+grad(SQ,"#FFF4F6FA","#FFD9DEE8")+"</vector>\n")
open(f"{RES}/drawable-nodpi/iconmask.xml","w").write(HDR+f'<path android:fillColor="#FFFFFFFF" android:pathData="{SQ}"/>\n</vector>\n')
open(f"{RES}/drawable-nodpi/iconupon.xml","w").write(HDR+grad(GLOSS,"#33FFFFFF","#00FFFFFF",64)+"</vector>\n")

# mapping aplikasi. Format apps.csv: "package/activity" (otomatis) ATAU "package/activity,glyph,palet" (manual)
import hashlib
KW = [
 ("wallet","bank bca bri bni mandiri livin cimb octo permata danamon btn jago jenius seabank dana ovo gopay linkaja pay wallet finance invest saham ajaib bibit"),
 ("cart","shop tokopedia lazada bukalapak blibli mart store market"),
 ("pin","map gojek grab maxim taxi ride traveloka tiket travel"),
 ("chat","chat messag sms mms whatsapp telegram signal"),
 ("camera","camera"),("image","gallery photo image"),
 ("note","music audio spotify player sound radio"),
 ("play","video youtube netflix vidio movie film"),
 ("game","game"),("mail","mail"),("phone","dialer phone"),("person","contact"),
 ("clock","clock alarm timer"),("calendar","calendar"),("book","book reader news"),
 ("bolt","setting battery security clean boost"),("lock","vpn lock safe secure"),
 ("globe","browser chrome firefox opera web"),("folder","file document drive docs"),
 ("heart","health fit care"),("cloud","weather cloud"),("search","search"),
]
GL = list(GLYPHS); PL = list(PALETTES)
def auto(comp):
    c = comp.lower(); h = int(hashlib.md5(comp.encode()).hexdigest(), 16)
    g = None
    for gl, kws in KW:
        if any(k in c for k in kws.split()): g = gl; break
    if g is None: g = GL[h % len(GL)]
    return g, PL[(h >> 8) % len(PL)]
APPS = [l.strip() for l in open(f"{os.path.dirname(os.path.abspath(__file__))}/apps.csv") if l.strip() and not l.startswith("#")]
af = ['<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <iconback img1="iconback"/>\n    <iconmask img1="iconmask"/>\n    <iconupon img1="iconupon"/>\n    <scale factor="0.8"/>\n']
seen = set()
for l in APPS:
    parts = [s.strip() for s in l.split(",")]
    comp = parts[0]
    if comp in seen: continue
    seen.add(comp)
    g, p = (parts[1], parts[2]) if len(parts) >= 3 else auto(comp)
    assert f"icon_{g}_{p}" in names, l
    af.append(f'    <item component="ComponentInfo{{{comp}}}" drawable="icon_{g}_{p}"/>\n')
af.append("</resources>\n"); af="".join(af)
open(f"{RES}/xml/appfilter.xml","w").write(af); open(f"{ROOT}/app/src/main/assets/appfilter.xml","w").write(af)
dr = ['<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <version>1</version>\n    <category title="All"/>\n']+[f'    <item drawable="{n}"/>\n' for n in names]+["</resources>\n"]
dr = "".join(dr); open(f"{RES}/xml/drawable.xml","w").write(dr); open(f"{ROOT}/app/src/main/assets/drawable.xml","w").write(dr)
open(f"{RES}/values/icon_names.xml","w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string-array name="icon_names">\n'+"".join(f"        <item>{n}</item>\n" for n in names)+"    </string-array>\n</resources>\n")
open(f"{RES}/values/strings.xml","w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string name="app_name">ColorOS 17 Icon Pack</string>\n</resources>\n')
print(len(names),"ikon,",len(seen),"app termapping")
