# -*- coding: utf-8 -*-
"""Prépare le dossier Kit/ du ZIP de distribution : programmes du livre et UV Studio hors ligne.
Usage : python3 tools/kit_build.py DOSSIER_SORTIE [fr|en] [TAG_UVSTUDIO]
  - Kit/Programmes/ : copie de kit/programmes/ (la version de la langue si elle existe : kit/programmes_<lg>/)
  - Kit/UVStudio/   : dossier uvstudio du dépôt github.com/armel/armel.github.io au tag demandé (par défaut uvstudio-v2.6.0),
                      copié avec ses fichiers LICENSE (Apache 2.0) et NOTICE, SANS le dossier assets/factory (firmwares d'usine et logo de Quansheng, protégés).
  - Kit/LISEZMOI.txt (ou README.txt en anglais)."""
import os, sys, shutil, subprocess, tempfile

OUT = sys.argv[1]; LG = sys.argv[2] if len(sys.argv) > 2 else "fr"; TAG = sys.argv[3] if len(sys.argv) > 3 else "uvstudio-v2.6.0"
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(OUT, "Kit"); shutil.rmtree(KIT, ignore_errors=True); os.makedirs(KIT)

prog = os.path.join(SRC, "kit", "programmes_" + LG)
if not os.path.isdir(prog):
    prog = os.path.join(SRC, "kit", "programmes")
shutil.copytree(prog, os.path.join(KIT, "Programmes"))

tmp = tempfile.mkdtemp()
subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "-q", "--depth", "1", "--branch", TAG, "--filter=blob:none", "--sparse",
                "https://github.com/armel/armel.github.io", tmp], check=True)
subprocess.run(["git", "-C", tmp, "sparse-checkout", "set", "uvstudio"], check=True)
uvs = os.path.join(KIT, "UVStudio")
shutil.copytree(os.path.join(tmp, "uvstudio"), uvs, ignore=shutil.ignore_patterns(".git*"))
# assets/factory : firmwares d'usine et logo de Quansheng (protégés, pas sous la licence d'UV Studio) : jamais dans le kit
shutil.rmtree(os.path.join(uvs, "assets", "factory"), ignore_errors=True)
shutil.rmtree(tmp, ignore_errors=True)
ver = TAG.replace("uvstudio-v", "")
assert os.path.exists(os.path.join(uvs, "LICENSE")) and os.path.exists(os.path.join(uvs, "NOTICE")), "LICENSE ou NOTICE manquant"

TXT = {"fr": ("LISEZMOI.txt",
              "Kit hors ligne du Guide d'écoute radio (OpenBookRadio) - fiche 7 bis du livre\n\n"
              f"UVStudio/ : UV Studio {ver} de F4HWN (Armel Fauveau), copie du dossier uvstudio\n"
              "  du dépôt github.com/armel/armel.github.io, sous licence Apache 2.0 (fichiers LICENSE et NOTICE).\n"
              "  Retiré du kit : le dossier assets/factory (firmwares d'usine et logo de Quansheng, qui ne sont pas libres) ;\n"
              "  la fonction Factory reset demande donc la version en ligne, armel.github.io/uvstudio.\n"
              "  Pour l'ouvrir sans Internet : double-clic sur UVStudio/index.html, dans Chrome, Edge, Brave, Opera ou Chromium.\n"
              "  Sans réseau : écran en direct, clavier, journal RF, flashage d'un fichier .bin, emplacements multiboot,\n"
              "  applications .app, calibration, logo. Les catalogues en ligne et Factory reset demandent Internet.\n"
              "  Dernière version en ligne : armel.github.io/uvstudio\n\n"
              "Programmes/ : programmes écrits pour le livre (licence CC BY-NC-SA 4.0), avec leur LISEZMOI.\n"),
       "en": ("README.txt",
              "Offline kit of the Radio Listening Guide (OpenBookRadio) - sheet 7 bis of the book\n\n"
              f"UVStudio/: UV Studio {ver} by F4HWN (Armel Fauveau), copy of the uvstudio folder\n"
              "  of the github.com/armel/armel.github.io repository, under the Apache 2.0 license (LICENSE and NOTICE files).\n"
              "  Left out of the kit: the assets/factory folder (Quansheng factory firmwares and logo, which are not free);\n"
              "  Factory reset therefore needs the online version, armel.github.io/uvstudio.\n"
              "  To open it without Internet: double-click UVStudio/index.html in Chrome, Edge, Brave, Opera or Chromium.\n"
              "  Offline: live screen, keypad, RF log, flashing a .bin file, multiboot slots, .app applications,\n"
              "  calibration, boot logo. The online catalogs and Factory reset need Internet.\n"
              "  Latest version online: armel.github.io/uvstudio\n\n"
              "Programmes/: programs written for the book (CC BY-NC-SA 4.0 license), with their README.\n")}[LG]
open(os.path.join(KIT, TXT[0]), "w", encoding="utf-8").write(TXT[1])
n = sum(len(f) for _, _, f in os.walk(KIT)); print("ok", KIT, n, "fichiers")
