# -*- coding: utf-8 -*-
"""Ajoute au dossier Kit/ du ZIP les firmwares, applications overlay, modules CHIRP et outils Python libres,
pour flasher l'UV-K1 et l'UV-K5 V3 sans Internet (fiche 9).
Usage : python3 tools/kit_firmwares.py DOSSIER_SORTIE [fr|en]   (après tools/kit_build.py, même DOSSIER_SORTIE)

Règles (à garder) :
  - seulement des projets sous licence libre qui permet de redistribuer (Apache 2.0, ou GPLv3 avec les sources jointes), avec leurs LICENSE et NOTICE ;
  - jamais les firmwares ni le logo d'usine de Quansheng (protégés), jamais de firmware pour l'UV-K5 V1 / K6 (hors du livre) ;
  - pas de version « development » ; pas les jeux du catalogue (choix du livre) ;
  - SEULEMENT la dernière version publiée au jour de la génération, celle que décrit le livre (pas les anciennes versions) ;
  - les fichiers sont copiés tels que publiés ; SHA256SUMS.txt les liste avec leur empreinte.
Les firmwares publiés seulement en « Releases » GitHub (GOGUFW, Brass NR7Y, Karina) ne sont pas récupérables par git :
  leurs modules CHIRP sont copiés quand ils sont dans le dépôt, et le LISEZMOI dit où prendre le .bin."""
import os, sys, shutil, subprocess, tempfile, hashlib, fnmatch

OUT = sys.argv[1]; LG = sys.argv[2] if len(sys.argv) > 2 else "fr"
KIT = os.path.join(OUT, "Kit"); os.makedirs(KIT, exist_ok=True)
JEUX = ["BadApple", "Breakout", "HellMaze", "Minesweeper", "RapidRoll", "Snake", "Sokoban", "SpaceImpact", "Tetris", "FSnake"]


def fetch(repo, pats):
    tmp = tempfile.mkdtemp()
    subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse",
                    "https://github.com/" + repo, tmp], check=True)
    subprocess.run(["git", "-C", tmp, "sparse-checkout", "set", "--no-cone"] + pats, check=True)
    rev = subprocess.run(["git", "-C", tmp, "log", "-1", "--format=%h %cs"], capture_output=True, text=True).stdout.strip()
    return tmp, rev


def copy(src, dst, keep=lambda p: True):
    n = 0
    for root, _, files in os.walk(src):
        for f in files:
            p = os.path.join(root, f); rel = os.path.relpath(p, src)
            if ".git" in rel.split(os.sep) or not keep(rel):
                continue
            os.makedirs(os.path.join(dst, os.path.dirname(rel)), exist_ok=True); shutil.copy2(p, os.path.join(dst, rel)); n += 1
    return n


def lic(tmp, dst):
    for f in ("LICENSE", "NOTICE", "LICENSE.txt"):
        if os.path.exists(os.path.join(tmp, f)):
            os.makedirs(dst, exist_ok=True); shutil.copy2(os.path.join(tmp, f), os.path.join(dst, f))


import re
def vkey(s):
    return tuple(int(x) for x in re.findall(r"\d+", s))


def latest_only(names, pattern):
    """Garde, parmi les noms qui suivent pattern (groupe 'fam' = famille, groupe 'v' = version), la plus haute version de chaque famille."""
    best = {}
    for n in names:
        m = re.match(pattern, os.path.basename(n))
        if not m: continue
        k = m.group("fam")
        if k not in best or vkey(m.group("v")) > vkey(best[k][1]): best[k] = (n, m.group("v"))
    return {v[0] for v in best.values()}


def no_game(rel):
    return not any(os.path.basename(rel).startswith(j + ".") or os.path.basename(rel).startswith(j + "-") for j in JEUX)


SRC = []   # (dossier du kit, dépôt, révision, nombre de fichiers)
# fichiers publiés seulement dans les « Releases » GitHub, déposés à la main : $OBR_KIT_RELEASES (par défaut kit_releases/ à côté du dépôt)
REL = os.environ.get("OBR_KIT_RELEASES", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "..", "kit_releases"))
FW = os.path.join(KIT, "Firmwares"); AP = os.path.join(KIT, "Apps"); CH = os.path.join(KIT, "CHIRP"); OU = os.path.join(KIT, "Outils")

# 1. F4HWN : éditions de la dernière version (v8 : Fusion seule ; v7 : Fusion et Service ; v6 : Fusion, Labs, FieldOps, Transfer) ; applications de cette version
tmp, rev = fetch("armel/uv-k1-k5v3-firmware-custom", ["/LICENSE", "/NOTICE", "/archive/*.bin", "/archive/*.png", "/archive/apps/"])
d = os.path.join(FW, "F4HWN"); lic(tmp, d)
arch = [f for f in os.listdir(os.path.join(tmp, "archive")) if f.endswith(".bin") and "quansheng" not in f and "development" not in f]
vmax = max((re.search(r"v(\d+\.\d+\.\d+)\.bin$", f).group(1) for f in arch if re.search(r"v\d+\.\d+\.\d+\.bin$", f)), key=vkey)
keep_f = {f for f in arch if f.endswith("v" + vmax + ".bin")}   # toutes les éditions de la dernière version (v7.0.0 : Fusion et Service)
n = copy(os.path.join(tmp, "archive"), d, lambda r: r in keep_f)
SRC.append(("Firmwares/F4HWN", "armel/uv-k1-k5v3-firmware-custom (archive, v" + vmax + ")", rev, n))
d = os.path.join(AP, "F4HWN"); lic(tmp, d)
n = copy(os.path.join(tmp, "archive", "apps", "v" + vmax), d, lambda r: r.endswith(".app") and no_game(r))
SRC.append(("Apps/F4HWN", "armel/uv-k1-k5v3-firmware-custom (archive/apps/v" + vmax + ", sans les jeux)", rev, n)); shutil.rmtree(tmp)

# 1 bis. pilote CHIRP de F4HWN (GPLv2 ou plus, publié seulement en Release) : kit_releases/f4hwn/f4hwn.chirp.v<version>.py (19/11/2026)
rf = os.path.join(REL, "f4hwn"); pf = "f4hwn.chirp.k1-k5v3.v" + vmax + ".py"   # nom depuis la v8 ; avant : f4hwn.chirp.v<version>.py
if not os.path.exists(os.path.join(rf, pf)): pf = "f4hwn.chirp.v" + vmax + ".py"
if os.path.exists(os.path.join(rf, pf)):
    d = os.path.join(CH, "F4HWN"); os.makedirs(d, exist_ok=True)
    for f in (pf, "COPYING-GPL3.txt"):
        if os.path.exists(os.path.join(rf, f)): shutil.copy2(os.path.join(rf, f), os.path.join(d, f))
    SRC.append(("CHIRP/F4HWN", "armel/uv-k1-k5v3-firmware-custom (release v" + vmax + ", " + pf + ", GPLv2 ou plus)", "release", 1))
else:
    print("pilote CHIRP F4HWN v" + vmax + " absent de " + rf)

# 2. Sonic (Robby69400) : version actuelle, modules CHIRP, versions précédentes
tmp, rev = fetch("Robby69400/Sonic", ["/LICENSE", "/NOTICE", "/.DOWNLOAD_HERE/", "/flash.py"])
d = os.path.join(FW, "Sonic"); lic(tmp, d)
n = copy(os.path.join(tmp, ".DOWNLOAD_HERE"), d, lambda r: r.endswith(".bin") and os.sep not in r)   # pas le dossier Previous
SRC.append(("Firmwares/Sonic", "Robby69400/Sonic (.DOWNLOAD_HERE, version actuelle)", rev, n))
d = os.path.join(CH, "Sonic"); lic(tmp, d); n = copy(os.path.join(tmp, ".DOWNLOAD_HERE"), d, lambda r: r.endswith(".py") and os.sep not in r)
SRC.append(("CHIRP/Sonic", "Robby69400/Sonic", rev, n))
d = os.path.join(OU, "Sonic-flash"); lic(tmp, d); n = copy(tmp, d, lambda r: r == "flash.py"); SRC.append(("Outils/Sonic-flash", "Robby69400/Sonic (flash.py)", rev, n)); shutil.rmtree(tmp)

# 3. Falcon (P-E-lab) : firmwares, modules CHIRP, applications Falcon et traductions
tmp, rev = fetch("P-E-lab/Falcon-firmware-UV-K1-K5v3", ["/LICENSE", "/NOTICE", "/firmware/", "/chirp/", "/Apps/Falcon apps/"])
d = os.path.join(FW, "Falcon"); lic(tmp, d)
# deux noms selon la version : Falcon4K_v3.2.0-OA.bin, puis f4hwn.falcon-4k.v4.0.0.bin (depuis la 4.0.0) : une seule famille par taille (1K, 4K)
_fb = {}
for f in os.listdir(os.path.join(tmp, "firmware")):
    m = re.match(r"(?i)(?:Falcon(\d)K_v([\d.]+)-.*|f4hwn\.falcon-(\d)k\.v([\d.]+))\.bin$", f)
    if m:
        fam, v = (m.group(1) or m.group(3)), (m.group(2) or m.group(4))
        if fam not in _fb or vkey(v) > vkey(_fb[fam][1]): _fb[fam] = (f, v)
keep_f = {x[0] for x in _fb.values()}
n = copy(os.path.join(tmp, "firmware"), d, lambda r: r in keep_f); SRC.append(("Firmwares/Falcon", "P-E-lab/Falcon-firmware-UV-K1-K5v3 (firmware)", rev, n))
d = os.path.join(CH, "Falcon"); lic(tmp, d)
keep_c = latest_only(os.listdir(os.path.join(tmp, "chirp")), r"(?P<fam>falcon\d+k)\.chirp\.v(?P<v>[\d.]+)\.py$")
n = copy(os.path.join(tmp, "chirp"), d, lambda r: r in keep_c); SRC.append(("CHIRP/Falcon", "P-E-lab/Falcon-firmware-UV-K1-K5v3 (chirp)", rev, n))
d = os.path.join(AP, "Falcon"); lic(tmp, d); n = copy(os.path.join(tmp, "Apps", "Falcon apps"), d, lambda r: r.endswith(".app") and no_game(r)); SRC.append(("Apps/Falcon", "P-E-lab/Falcon-firmware-UV-K1-K5v3 (Apps/Falcon apps, sans FSnake)", rev, n)); shutil.rmtree(tmp)

# 4. GOGUFW (Gogu-Qs) : modules CHIRP du dépôt (le .bin est dans les Releases)
tmp, rev = fetch("Gogu-Qs/GOGUFW-UV-K1-Messenger", ["/LICENSE", "/NOTICE", "/Gogufw_*_chirp_module.py", "/GOGUFW_*_chirp_module.py"])
d = os.path.join(CH, "GOGUFW"); lic(tmp, d)
keep_c = latest_only([f for f in os.listdir(tmp) if f.endswith(".py")], r"(?i)(?P<fam>Gogufw)_(?P<v>[\d.]+)_chirp_module\.py$")
n = copy(tmp, d, lambda r: r in keep_c); SRC.append(("CHIRP/GOGUFW", "Gogu-Qs/GOGUFW-UV-K1-Messenger", rev, n)); shutil.rmtree(tmp)

# 5. Brass / NR7Y (briand) : module CHIRP du dépôt (le .bin est dans les Releases)
tmp, rev = fetch("briand/uv-k1-k5v3-firmware-custom", ["/LICENSE", "/NOTICE", "/chirp/brass.k1-k5v3.chirp.py"])
d = os.path.join(CH, "Brass-NR7Y"); lic(tmp, d); n = copy(os.path.join(tmp, "chirp"), d, lambda r: r.endswith(".py")); SRC.append(("CHIRP/Brass-NR7Y", "briand/uv-k1-k5v3-firmware-custom (chirp)", rev, n)); shutil.rmtree(tmp)

# 5 bis. N7SIX ApeXLabs (N7SIX) : firmware et module CHIRP rangés dans le dossier archive/ du dépôt (Apache 2.0, LICENSE et NOTICE)
#    Ajouté le 14/11/2026 (demande de l'auteur) : édition ApeXLabs = Labs (applications overlay) + waterfall ApeX de N7SIX.
#    Le .bin est dans archive/, le module CHIRP dans Chirp/ (ou un sous-dossier de version).
tmp, rev = fetch("N7SIX/UV-K1Series_ApeX-Edition_v7.6.0", ["/LICENSE", "/NOTICE", "/archive/n7six.ApeXLabs-k1.*", "/Chirp/n7six.ApeXLabs-k1.*", "/Chirp/*/n7six.ApeXLabs-k1.*"])
names = os.listdir(os.path.join(tmp, "archive"))
pys = [os.path.relpath(os.path.join(r, f), os.path.join(tmp, "Chirp")) for r, _, fs in os.walk(os.path.join(tmp, "Chirp")) for f in fs]
keep_b = latest_only(names, r"(?P<fam>n7six\.ApeXLabs-k1)\.v(?P<v>[\d.]+)\.bin$")
keep_p = {os.path.basename(x) for x in latest_only(pys, r"(?P<fam>n7six\.ApeXLabs-k1)\.v(?P<v>[\d.]+)\.py$")}
d = os.path.join(FW, "N7SIX-ApeXLabs"); lic(tmp, d); n = copy(os.path.join(tmp, "archive"), d, lambda r: r in keep_b)
SRC.append(("Firmwares/N7SIX-ApeXLabs", "N7SIX/UV-K1Series_ApeX-Edition_v7.6.0 (archive)", rev, n))
d = os.path.join(CH, "N7SIX-ApeXLabs"); lic(tmp, d); n = 0
# le pilote doit être celui de la version du .bin : sinon, prendre kit_releases/n7six/ (repris du pack de Dim0s, 25/12/2026)
for b in keep_b:
    want = b[:-4] + ".py"; alt = os.path.join(REL, "n7six", want)
    if want not in keep_p and os.path.exists(alt):
        shutil.copy2(alt, os.path.join(d, want)); n += 1; keep_p = set()
    elif want not in keep_p: print("N7SIX : pas de pilote CHIRP pour " + b)
for x in pys:
    if os.path.basename(x) in keep_p:
        shutil.copy2(os.path.join(tmp, "Chirp", x), os.path.join(d, os.path.basename(x))); n += 1
SRC.append(("CHIRP/N7SIX-ApeXLabs", "N7SIX/UV-K1Series_ApeX-Edition_v7.6.0 (Chirp)", rev, n)); shutil.rmtree(tmp)

# 5 ter. deltafw (qshosfw, organisation OpenTaiko), GPLv3 : ajouté le 15/11/2026 (demande de l'auteur).
#    Les .bin ne sont publiés qu'en « Releases » GitHub (pas dans le dépôt) : les déposer à la main dans
#    $OBR_KIT_RELEASES/deltafw/ (par défaut kit_releases/deltafw/ à côté du dépôt), tels que téléchargés.
#    GPLv3 : on joint le texte de la licence et les sources exactes du tag publié (git archive), comme la licence le demande.
tags = subprocess.run(["git", "ls-remote", "--tags", "https://github.com/qshosfw/deltafw-k1-k5v3"], capture_output=True, text=True).stdout
vers = sorted({m for m in re.findall(r"refs/tags/v([\d.]+)$", tags, re.M)}, key=vkey)
if vers:
    vd = vers[-1]; d = os.path.join(FW, "deltafw")
    rd = os.path.join(REL, "deltafw")
    bins = [f for f in (os.listdir(rd) if os.path.isdir(rd) else []) if re.match(r"deltafw\.[a-z]+\.v" + re.escape(vd) + r"(\..*)?\.bin$", f)]
    if bins:
        os.makedirs(d, exist_ok=True)
        for f in bins: shutil.copy2(os.path.join(rd, f), os.path.join(d, f))
        tmp = tempfile.mkdtemp()
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--branch", "v" + vd, "https://github.com/qshosfw/deltafw-k1-k5v3", tmp], check=True)
        lic(tmp, d)
        subprocess.run(["git", "-C", tmp, "archive", "--format=tar.gz", "--prefix=deltafw-k1-k5v3-" + vd + "/",
                        "-o", os.path.join(d, "deltafw-k1-k5v3-" + vd + "-sources.tar.gz"), "HEAD"], check=True)
        rev = subprocess.run(["git", "-C", tmp, "log", "-1", "--format=%h %cs"], capture_output=True, text=True).stdout.strip()
        SRC.append(("Firmwares/deltafw", "qshosfw/deltafw-k1-k5v3 (v" + vd + ", fichier .bin repris du pack de Dim0s, GPLv3, sources du tag jointes)", rev, len(bins) + 1)); shutil.rmtree(tmp)
    else:
        print("deltafw v" + vd + " : aucun .bin dans " + rd + " (à télécharger depuis la page Releases) ; dossier non créé")

# 5 quater. Firmwares publiés seulement en Releases, déposés à la main (08/12/2026) : $OBR_KIT_RELEASES/<dossier>/
#    tels que téléchargés (.bin, .app, module CHIRP) ; LICENSE et NOTICE repris du dépôt. Dernière version publiée seulement,
#    jamais de bêta (TechnikWeber reste hors du kit).
for dn, repo, what in [("GOGUFW", "Gogu-Qs/GOGUFW-UV-K1-Messenger", "release, .bin repris du pack de Dim0s"),
                       ("CECHWN", "fastenaught-byte/UVK5-K1V3-FIRMWARE-CUSTOM-CEC-F4HWN", "fichiers fournis par l'auteur du livre"),
                       ("Look4Sat-L4S", "Iu-yang1/uv-k1-k5v3-firmware-custom-look4sat", "release"),
                       ("Brass-NR7Y", "briand/uv-k1-k5v3-firmware-custom", "release, .bin repris du pack de Dim0s"),
                       ("Karina", "autumn1rain/karina-v3-k1", "release")]:
    rd = os.path.join(REL, dn.lower())
    fs = [f for f in (os.listdir(rd) if os.path.isdir(rd) else []) if f.endswith((".bin", ".app"))]
    if not fs:
        print(dn + " : aucun fichier dans " + rd + " ; dossier non créé"); continue
    tmp, rev = fetch(repo, ["/LICENSE", "/NOTICE"])
    d = os.path.join(FW, dn); lic(tmp, d); shutil.rmtree(tmp)
    for f in fs:
        sd = os.path.join(d, "Apps") if f.endswith(".app") else d
        os.makedirs(sd, exist_ok=True); shutil.copy2(os.path.join(rd, f), os.path.join(sd, f))
    SRC.append(("Firmwares/" + dn, repo + " (" + what + ")", rev, len(fs)))

# 6. quansheng_toolkit (knoinok) : l'outil Python (canaux, calibration, flash DFU), sans son dossier de firmwares
#    (il contient des firmwares Quansheng protégés et des firmwares UV-K5 V1 / K6, hors du livre)
tmp, rev = fetch("knoinok/quansheng_toolkit", ["/*", "!/firmwares/*.bin", "!/tests/", "!/.github/"])
d = os.path.join(OU, "quansheng_toolkit")
n = copy(tmp, d, lambda r: not r.startswith(("firmwares" + os.sep, "tests" + os.sep, ".github" + os.sep)) or r == os.path.join("firmwares", "README.md"))
SRC.append(("Outils/quansheng_toolkit", "knoinok/quansheng_toolkit (sans le dossier firmwares ni les tests)", rev, n)); shutil.rmtree(tmp)

# Rangement des firmwares en deux dossiers (demande de l'auteur, 07/12/2026) : Multiboot/ et Non-multiboot/
#   multiboot vérifié dans les sources : F4HWN, Falcon, N7SIX ApeXLabs, GOGUFW, Brass, CECHWN, Look4Sat L4S, Sonic 1K / 4K / SPOC ;
#   non multiboot : Sonic 10K (retiré du dépôt en décembre 2026), deltafw, Karina (remplace tout le firmware).
NON_MB = {"deltafw", "Karina"}
MBD = os.path.join(FW, "Multiboot"); NMD = os.path.join(FW, "Non-multiboot")
for dn in sorted(os.listdir(FW)) if os.path.isdir(FW) else []:
    src = os.path.join(FW, dn)
    if dn in ("Multiboot", "Non-multiboot") or not os.path.isdir(src): continue
    if dn == "Sonic":
        for f in os.listdir(src):
            if re.search(r"(?i)sonic10k", f):
                os.makedirs(os.path.join(NMD, dn), exist_ok=True); shutil.move(os.path.join(src, f), os.path.join(NMD, dn, f))
                for l in ("LICENSE", "NOTICE"):
                    if os.path.exists(os.path.join(src, l)): shutil.copy2(os.path.join(src, l), os.path.join(NMD, dn, l))
    os.makedirs(NMD if dn in NON_MB else MBD, exist_ok=True)
    shutil.move(src, os.path.join(NMD if dn in NON_MB else MBD, dn))
SRC = [(k.replace("Firmwares/", "Firmwares/" + ("Non-multiboot/" if k.split("/")[-1] in NON_MB else "Multiboot/")) if k.startswith("Firmwares/") else k, r, v, n) for k, r, v, n in SRC]

# empreintes
lines = []
for root, _, files in os.walk(KIT):
    for f in sorted(files):
        p = os.path.join(root, f); rel = os.path.relpath(p, KIT)
        if rel.startswith(("Firmwares", "Apps", "CHIRP", "Outils")):
            lines.append(hashlib.sha256(open(p, "rb").read()).hexdigest() + "  " + rel.replace(os.sep, "/"))
open(os.path.join(KIT, "SHA256SUMS.txt"), "w", encoding="utf-8").write("\n".join(sorted(lines, key=lambda l: l[66:])) + "\n")

FR = ["Firmwares, applications, modules CHIRP et outils pour flasher sans Internet (fiches 8, 9, K03 et K08 à K16 du livre).",
      "Seulement la version décrite par le livre, la dernière publiée à sa date de génération : les anciennes versions restent sur les dépôts des auteurs.",
      "Copiés tels que publiés par leurs auteurs, sous licence Apache 2.0 (fichiers LICENSE et NOTICE dans chaque dossier), ou sous GPL avec le texte de la licence (deltafw avec les sources du tag, pilote CHIRP de F4HWN). Les .bin de deltafw, GOGUFW et Brass viennent du pack de Dim0s (publiés seulement en Releases).",
      "Empreintes SHA-256 : SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt sous Linux).",
      "Firmwares/Multiboot/ : firmwares qui gèrent le multiboot de F4HWN (MENU maintenu à l'allumage, fiche K02) ; ils peuvent aller dans un emplacement.",
      "ATTENTION : ne mélange pas Falcon 4.1.0 et Fusion v8 dans le même multiboot (zones de mémoire en conflit, fiche K11). GOGUFW, Brass et Falcon utilisent les applications de F4HWN v7, pas celles de la v8 (dossier Apps/F4HWN).",
      "Firmwares/Non-multiboot/ : firmwares qui remplacent tout, multiboot compris (deltafw). Après eux, reflashe un firmware à multiboot pour retrouver les emplacements.",
      "Non inclus : firmwares et logo d'usine de Quansheng (protégés), firmwares UV-K5 V1 / K6, versions de développement et bêta (TechnikWeber), jeux.",
      "Publiés seulement dans les Releases GitHub (quand ils ne sont pas dans Firmwares/), à télécharger quand Internet marche et à ranger ici :",
      "  multiboot : GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  CECHWN (github.com/fastenaught-byte/UVK5-K1V3-FIRMWARE-CUSTOM-CEC-F4HWN), Look4Sat L4S (github.com/Iu-yang1/uv-k1-k5v3-firmware-custom-look4sat) ;",
      "  non multiboot : Karina (github.com/autumn1rain/karina-v3-k1), Dondji (github.com/EthanYan6/Dondji). Leurs modules CHIRP présents dans les dépôts sont dans CHIRP/.",
      "Applications des contributeurs (fusion-community) : pas de licence, donc pas redistribuées ; elles s'installent en ligne depuis UV Studio.",
      "Avant de flasher : sauvegarde la calibration (UV Studio, Calibration) et lis la fiche du firmware.", "", "Origine des fichiers :"]
EN = ["Firmwares, applications, CHIRP modules and tools to flash without Internet (sheets 8, 9, K03 and K08 to K16 of the book).",
      "Only the version described by the book, the latest one published on its generation date: older versions stay in the authors' repositories.",
      "Copied as published by their authors, under the Apache 2.0 license (LICENSE and NOTICE files in each folder), or under the GPL with the licence text (deltafw with the sources of the tag, F4HWN CHIRP driver). The deltafw .bin comes from the Dim0s pack.",
      "SHA-256 checksums: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt on Linux).",
      "Not included: Quansheng factory firmwares and logo (protected), UV-K5 V1 / K6 firmwares, development builds, games.",
      "Published only in GitHub Releases, to download while Internet works and to store here:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Their CHIRP modules found in the repositories are in CHIRP/.",
      "Contributor apps (fusion-community): no license, so not redistributed; install them online from UV Studio.",
      "Before flashing: back up the calibration (UV Studio, Calibration) and read the firmware's sheet.", "", "Origin of the files:"]
DE = ["Firmwares, Apps, CHIRP-Module und Werkzeuge zum Flashen ohne Internet (Blätter 8, 9, K03 und K08 bis K16 des Buches).",
      "Nur die vom Buch beschriebene Version, die neueste zum Erstellungsdatum: ältere Versionen bleiben in den Repositories der Autoren.",
      "So kopiert, wie die Autoren sie veröffentlichen, unter Apache-2.0-Lizenz (Dateien LICENSE und NOTICE in jedem Ordner) oder unter der GPL mit dem Lizenztext (deltafw mit den Quellen des Tags, CHIRP-Treiber von F4HWN). Die .bin von deltafw stammt aus dem Pack von Dim0s.",
      "SHA-256-Prüfsummen: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt unter Linux).",
      "Nicht enthalten: Werksfirmwares und Logo von Quansheng (geschützt), Firmwares für UV-K5 V1 / K6, Entwicklungsversionen, Spiele.",
      "Nur in den GitHub-Releases veröffentlicht, herunterzuladen, solange das Internet funktioniert, und hier abzulegen:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Ihre CHIRP-Module aus den Repositories liegen in CHIRP/.",
      "Apps der Mitwirkenden (fusion-community): ohne Lizenz, daher nicht weitergegeben; sie werden online über UV Studio installiert.",
      "Vor dem Flashen: Sichere die Kalibrierung (UV Studio, Calibration) und lies das Blatt der Firmware.", "", "Herkunft der Dateien:"]
NL = ["Firmwares, apps, CHIRP-modules en hulpmiddelen om zonder internet te flashen (bladen 8, 9, K03 en K08 tot K16 van het boek).",
      "Alleen de versie die het boek beschrijft, de laatste die bij het genereren was uitgebracht: oude versies blijven op de repositories van de auteurs.",
      "Gekopieerd zoals de auteurs ze uitbrengen, onder Apache 2.0-licentie (bestanden LICENSE en NOTICE in elke map), of onder GPL met de licentietekst (deltafw met de bronnen van de tag, CHIRP-stuurprogramma van F4HWN). De .bin van deltafw komt uit het pakket van Dim0s.",
      "SHA-256-vingerafdrukken: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt onder Linux).",
      "Niet inbegrepen: fabrieksfirmwares en logo van Quansheng (beschermd), firmwares voor UV-K5 V1 / K6, ontwikkelversies, spellen.",
      "Alleen in de GitHub-releases uitgebracht, te downloaden zolang internet werkt, en hier neer te zetten:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Hun CHIRP-modules uit de repositories staan in CHIRP/.",
      "Apps van bijdragers (fusion-community): zonder licentie, dus niet verspreid; je installeert ze online via UV Studio.",
      "Voor het flashen: maak een back-up van de kalibratie (UV Studio, Calibration) en lees het blad van de firmware.", "", "Herkomst van de bestanden:"]
PT = ["Firmwares, aplicações, módulos CHIRP e ferramentas para gravar sem Internet (fichas 8, 9, K03 e K08 a K16 do livro).",
      "Só a versão descrita pelo livro, a última publicada à data da sua geração: as versões antigas ficam nos repositórios dos autores.",
      "Copiados tal como publicados pelos autores, sob licença Apache 2.0 (ficheiros LICENSE e NOTICE em cada pasta), ou sob GPL com o texto da licença (deltafw com as fontes da tag, controlador CHIRP do F4HWN). O .bin do deltafw vem do pack de Dim0s.",
      "Impressões digitais SHA-256: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt em Linux).",
      "Não incluídos: firmwares e logótipo de fábrica da Quansheng (protegidos), firmwares UV-K5 V1 / K6, versões de desenvolvimento, jogos.",
      "Publicados só nas Releases do GitHub, a descarregar enquanto a Internet funciona e a guardar aqui:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Os seus módulos CHIRP presentes nos repositórios estão em CHIRP/.",
      "Aplicações dos colaboradores (fusion-community): sem licença, por isso não redistribuídas; instalam-se online a partir do UV Studio.",
      "Antes de gravar: guarda a calibração (UV Studio, Calibration) e lê a ficha do firmware.", "", "Origem dos ficheiros:"]
CS = ["Firmwary, aplikace, moduly CHIRP a nástroje k flashování bez internetu (listy 8, 9, K03 a K08 až K16 knihy).",
      "Jen verze popsaná knihou, nejnovější vydaná k datu jejího vygenerování: starší verze zůstávají v repozitářích autorů.",
      "Zkopírováno tak, jak je autoři vydávají, pod licencí Apache 2.0 (soubory LICENSE a NOTICE v každé složce), nebo pod GPL s textem licence (deltafw se zdroji tagu, ovladač CHIRP od F4HWN). Soubor .bin deltafw pochází z balíku od Dim0s.",
      "Otisky SHA-256: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt v Linuxu).",
      "Není zahrnuto: tovární firmwary a logo Quansheng (chráněné), firmwary pro UV-K5 V1 / K6, vývojové verze, hry.",
      "Vydáno jen v GitHub Releases, ke stažení, dokud funguje internet, a k uložení sem:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Jejich moduly CHIRP z repozitářů jsou v CHIRP/.",
      "Aplikace přispěvatelů (fusion-community): bez licence, proto se nešíří; instalují se online přes UV Studio.",
      "Před flashováním: zálohuj kalibraci (UV Studio, Calibration) a přečti si list firmwaru.", "", "Původ souborů:"]
ES = ["Firmwares, aplicaciones, módulos CHIRP y herramientas para flashear sin Internet (fichas 8, 9, K03 y K08 a K16 del libro).",
      "Solo la versión que describe el libro, la última publicada en la fecha de su generación: las versiones antiguas siguen en los repositorios de los autores.",
      "Copiados tal como los publican sus autores, con licencia Apache 2.0 (archivos LICENSE y NOTICE en cada carpeta), o con GPL y el texto de la licencia (deltafw con las fuentes de la etiqueta, controlador CHIRP de F4HWN). El .bin de deltafw viene del paquete de Dim0s.",
      "Huellas SHA-256: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt en Linux).",
      "No incluidos: firmwares y logo de fábrica de Quansheng (protegidos), firmwares para UV-K5 V1 / K6, versiones de desarrollo, juegos.",
      "Publicados solo en las Releases de GitHub, para descargar mientras funcione Internet y guardar aquí:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Sus módulos CHIRP presentes en los repositorios están en CHIRP/.",
      "Aplicaciones de los colaboradores (fusion-community): sin licencia, por eso no se redistribuyen; se instalan en línea desde UV Studio.",
      "Antes de flashear: guarda la calibración (UV Studio, Calibration) y lee la ficha del firmware.", "", "Origen de los archivos:"]
UK = ["Прошивки, застосунки, модулі CHIRP та інструменти для прошивання без Інтернету (аркуші 8, 9, K03 і K08 - K16 книги).",
      "Лише версія, описана в книзі, остання опублікована на дату її генерації: старі версії залишаються в репозиторіях авторів.",
      "Скопійовано так, як їх публікують автори, під ліцензією Apache 2.0 (файли LICENSE і NOTICE у кожній теці) або GPL з текстом ліцензії (deltafw з вихідним кодом мітки, драйвер CHIRP від F4HWN). Файл .bin deltafw узято з пакета Dim0s.",
      "Відбитки SHA-256: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt у Linux).",
      "Не включено: заводські прошивки і логотип Quansheng (захищені), прошивки для UV-K5 V1 / K6, версії розробки, ігри.",
      "Публікуються лише в Releases на GitHub, завантаж, поки працює Інтернет, і збережи тут:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Їхні модулі CHIRP, наявні в репозиторіях, є в CHIRP/.",
      "Застосунки учасників (fusion-community): без ліцензії, тому не поширюються; встановлюються онлайн через UV Studio.",
      "Перед прошиванням: збережи калібрування (UV Studio, Calibration) і прочитай аркуш прошивки.", "", "Походження файлів:"]
RU = ["Прошивки, приложения, модули CHIRP и инструменты для прошивки без Интернета (листы 8, 9, K03 и K08 - K16 книги).",
      "Только версия, описанная в книге, последняя опубликованная на дату её генерации: старые версии остаются в репозиториях авторов.",
      "Скопировано так, как их публикуют авторы, под лицензией Apache 2.0 (файлы LICENSE и NOTICE в каждой папке) или GPL с текстом лицензии (deltafw с исходным кодом метки, драйвер CHIRP от F4HWN). Файл .bin deltafw взят из пакета Dim0s.",
      "Отпечатки SHA-256: SHA256SUMS.txt (sha256sum -c SHA256SUMS.txt в Linux).",
      "Не включено: заводские прошивки и логотип Quansheng (защищены), прошивки для UV-K5 V1 / K6, версии разработки, игры.",
      "Публикуются только в Releases на GitHub, скачай, пока работает Интернет, и сохрани здесь:",
      "  GOGUFW (github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger), Brass NR7Y (github.com/briand/uv-k1-k5v3-firmware-custom),",
      "  Karina (github.com/autumn1rain/karina-v3-k1). Их модули CHIRP, имеющиеся в репозиториях, есть в CHIRP/.",
      "Приложения участников (fusion-community): без лицензии, поэтому не распространяются; устанавливаются онлайн через UV Studio.",
      "Перед прошивкой: сохрани калибровку (UV Studio, Calibration) и прочитай лист прошивки.", "", "Происхождение файлов:"]
txt = FR if LG == "fr" else PT if LG == "pt" else DE if LG == "de" else NL if LG == "nl" else CS if LG == "cs" else ES if LG == "es" else UK if LG == "uk" else RU if LG == "ru" else EN
for dossier, repo, rv, n in SRC:
    txt.append(f"  {dossier} : github.com/{repo}, révision {rv}, {n} fichiers" if LG == "fr" else f"  {dossier}: github.com/{repo}, revisão {rv}, {n} ficheiros" if LG == "pt" else f"  {dossier}: github.com/{repo}, Revision {rv}, {n} Dateien" if LG == "de" else f"  {dossier}: github.com/{repo}, revisie {rv}, {n} bestanden" if LG == "nl" else f"  {dossier}: github.com/{repo}, revize {rv}, {n} souborů" if LG == "cs" else f"  {dossier}: github.com/{repo}, revisión {rv}, {n} archivos" if LG == "es" else f"  {dossier}: github.com/{repo}, ревізія {rv}, файлів: {n}" if LG == "uk" else f"  {dossier}: github.com/{repo}, ревизия {rv}, файлов: {n}" if LG == "ru" else f"  {dossier}: github.com/{repo}, revision {rv}, {n} files")
name = {"fr": "LISEZMOI-firmwares.txt", "pt": "LEIA-ME-firmwares.txt", "de": "LIESMICH-firmwares.txt", "nl": "LEESMIJ-firmwares.txt", "cs": "PRECTI-ME-firmwares.txt", "es": "LEEME-firmwares.txt"}.get(LG, "README-firmwares.txt")
open(os.path.join(KIT, name), "w", encoding="utf-8").write("\n".join(txt) + "\n")
tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(KIT) for f in fs)
print("ok", KIT, len(lines), "fichiers ajoutés,", round(tot / 1e6, 1), "Mo pour tout le Kit")
