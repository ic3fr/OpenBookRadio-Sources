# -*- coding: utf-8 -*-
"""Prépare le dossier Kit/ du ZIP de distribution : programmes du livre et UV Studio hors ligne.
Usage : python3 tools/kit_build.py DOSSIER_SORTIE [fr|en] [TAG_UVSTUDIO]
  - Kit/VSISA/     : l'identificateur de modes radio VSISA (kit/VSISA/)
  - Kit/DIY13Pgm/  : le programme de la radio DIY13 (kit/DIY13Pgm/, ou kit/DIY13Pgm_<lg>/ pour une autre langue)
  - Kit/UVStudio/   : dossier uvstudio du dépôt github.com/armel/armel.github.io au tag demandé (par défaut uvstudio-v4.0.0),
                      copié avec ses fichiers LICENSE (Apache 2.0) et NOTICE, SANS le dossier assets/factory (firmwares d'usine et logo de Quansheng, protégés).
  - Kit/LISEZMOI.txt (ou README.txt en anglais)."""
import os, sys, shutil, subprocess, tempfile

OUT = sys.argv[1]; LG = sys.argv[2] if len(sys.argv) > 2 else "fr"; TAG = sys.argv[3] if len(sys.argv) > 3 else "uvstudio-v4.0.0"   # à relever à chaque génération : même version que la fiche 8
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(OUT, "Kit"); shutil.rmtree(KIT, ignore_errors=True); os.makedirs(KIT)

# un dossier par programme du livre (décision de l'auteur, 13/11/2026) : Kit/VSISA et Kit/DIY13Pgm
for name in ("VSISA", "DIY13Pgm"):
    src = os.path.join(SRC, "kit", name + "_" + LG)
    if not os.path.isdir(src):
        src = os.path.join(SRC, "kit", name)
    shutil.copytree(src, os.path.join(KIT, name))
# fréquences et bandes du livre, en CSV (format CHIRP pour les canaux)
fq = os.path.join(KIT, {"fr": "Frequences", "pt": "Frequencias", "de": "Frequenzen", "nl": "Frequenties", "cs": "Frekvence", "es": "Frecuencias"}.get(LG, "Frequencies"))
subprocess.run([sys.executable, os.path.join(SRC, "gen", "gen_freq_csv.py"), fq, LG], check=True, stdout=subprocess.DEVNULL)
open(os.path.join(fq, {"fr": "LISEZMOI.txt", "pt": "LEIA-ME.txt", "de": "LIESMICH.txt", "nl": "LEESMIJ.txt", "cs": "PRECTI-ME.txt", "es": "LEEME.txt"}.get(LG, "README.txt")), "w", encoding="utf-8").write({
    "es": "Frecuencias y bandas de la Guía de escucha de radio, en CSV (fichas 7, 9 y siguientes).\n\n"
          "OBR_Frecuencias_VHF-UHF_CHIRP.csv: canales de 18 a 1300 MHz, el rango de la UV-K1 y de la UV-K5 V3.\n"
          "OBR_Frecuencias_HF_CHIRP.csv: canales por debajo de 18 MHz, para un receptor de HF (UV-K1 con Si4732, ATS Mini, SDR).\n"
          "OBR_Bandas.csv: bandas con principio y fin (MHz), modulación, paso, uso y ficha del libro.\n\n"
          "En CHIRP: File > Open el archivo CSV, selecciona las líneas que quieras, cópialas y pégalas en la imagen de tu radio\n"
          "(leída antes con Radio > Download from radio). O File > Import, directamente en la imagen abierta.\n"
          "Nombre: 10 caracteres como máximo. Todos los canales están en Duplex «off»: la emisión está bloqueada (Guía de escucha de radio).\n"
          "Una línea en USB, LSB o CW solo funciona si la radio o su firmware conoce ese modo.\n"
          "Comprueba las normas de tu país: las bandas y los canales cambian según la región.\n",
    "uk": "Частоти і діапазони Посібника із прослуховування радіо у форматі CSV (аркуші 7, 9 і наступні).\n\n"
          "OBR_Frequencies_VHF-UHF_CHIRP.csv: канали від 18 до 1300 МГц, діапазон UV-K1 і UV-K5 V3.\n"
          "OBR_Frequencies_HF_CHIRP.csv: канали нижче 18 МГц, для HF-приймача (UV-K1 із Si4732, ATS Mini, SDR).\n"
          "OBR_Bands.csv: діапазони з початком і кінцем (МГц), модуляцією, кроком, використанням і аркушем книги.\n\n"
          "У CHIRP: File > Open файл CSV, виділи потрібні рядки, скопіюй їх і встав в образ своєї радіостанції\n"
          "(спершу прочитаний через Radio > Download from radio). Або File > Import, прямо у відкритий образ.\n"
          "Назва: щонайбільше 10 символів. Усі канали мають Duplex «off»: передавання заблоковано (посібник із прослуховування).\n"
          "Рядок в USB, LSB або CW працює, лише якщо радіостанція або її прошивка підтримує цей режим.\n"
          "Перевір правила своєї країни: діапазони і канали різняться залежно від регіону.\n",
    "ru": "Частоты и диапазоны Руководства по прослушиванию радио в формате CSV (листы 7, 9 и следующие).\n\n"
          "OBR_Frequencies_VHF-UHF_CHIRP.csv: каналы от 18 до 1300 МГц, диапазон UV-K1 и UV-K5 V3.\n"
          "OBR_Frequencies_HF_CHIRP.csv: каналы ниже 18 МГц, для HF-приёмника (UV-K1 с Si4732, ATS Mini, SDR).\n"
          "OBR_Bands.csv: диапазоны с началом и концом (МГц), модуляцией, шагом, использованием и листом книги.\n\n"
          "В CHIRP: File > Open файл CSV, выдели нужные строки, скопируй их и вставь в образ своей рации\n"
          "(сначала прочитанный через Radio > Download from radio). Или File > Import, прямо в открытый образ.\n"
          "Название: не более 10 символов. Все каналы имеют Duplex «off»: передача заблокирована (руководство по прослушиванию).\n"
          "Строка в USB, LSB или CW работает, только если рация или её прошивка поддерживает этот режим.\n"
          "Проверь правила своей страны: диапазоны и каналы различаются в зависимости от региона.\n",
    "cs": "Kmitočty a pásma z Průvodce poslechem rádia, ve formátu CSV (listy 7, 9 a další).\n\n"
          "OBR_Frekvence_VHF-UHF_CHIRP.csv: kanály od 18 do 1300 MHz, rozsah UV-K1 a UV-K5 V3.\n"
          "OBR_Frekvence_HF_CHIRP.csv: kanály pod 18 MHz, pro KV přijímač (UV-K1 se Si4732, ATS Mini, SDR).\n"
          "OBR_Pasma.csv: pásma se začátkem a koncem (MHz), modulací, krokem, použitím a listem knihy.\n\n"
          "V CHIRPu: File > Open soubor CSV, vyber požadované řádky, zkopíruj je a vlož do obrazu své radiostanice\n"
          "(předtím načteného přes Radio > Download from radio). Nebo File > Import, přímo do otevřeného obrazu.\n"
          "Název: nejvýš 10 znaků. Všechny kanály mají Duplex „off“: vysílání je zablokované (Průvodce poslechem rádia).\n"
          "Řádek v USB, LSB nebo CW funguje, jen pokud radiostanice nebo její firmware tento režim zná.\n"
          "Ověř pravidla své země: pásma a kanály se liší podle regionu.\n",
    "nl": "Frequenties en banden van de Radioluistergids, als CSV (bladen 7, 9 en volgende).\n\n"
          "OBR_Frequenties_VHF-UHF_CHIRP.csv: kanalen van 18 tot 1300 MHz, het bereik van de UV-K1 en de UV-K5 V3.\n"
          "OBR_Frequenties_HF_CHIRP.csv: kanalen onder 18 MHz, voor een HF-ontvanger (UV-K1 met Si4732, ATS Mini, SDR).\n"
          "OBR_Banden.csv: banden met begin en einde (MHz), modulatie, stap, gebruik en blad van het boek.\n\n"
          "In CHIRP: File > Open het CSV-bestand, kies de gewenste regels, kopieer ze en plak ze in het image van je radio\n"
          "(eerst uitgelezen met Radio > Download from radio). Of File > Import, rechtstreeks in het geopende image.\n"
          "Naam: hoogstens 10 tekens. Alle kanalen staan op Duplex „off”: zenden is geblokkeerd (Radioluistergids).\n"
          "Een regel in USB, LSB of CW werkt alleen als de radio of zijn firmware die modus kent.\n"
          "Controleer de regels van je land: banden en kanalen verschillen per regio.\n",
    "de": "Frequenzen und Bänder des Hörfunk-Leitfadens, als CSV (Blätter 7, 9 und folgende).\n\n"
          "OBR_Frequenzen_VHF-UHF_CHIRP.csv: Kanäle von 18 bis 1300 MHz, der Bereich von UV-K1 und UV-K5 V3.\n"
          "OBR_Frequenzen_HF_CHIRP.csv: Kanäle unter 18 MHz, für einen KW-Empfänger (UV-K1 mit Si4732, ATS Mini, SDR).\n"
          "OBR_Baender.csv: Bänder mit Anfang und Ende (MHz), Modulation, Raster, Nutzung und Blatt des Buches.\n\n"
          "In CHIRP: File > Open die CSV-Datei, wähle die gewünschten Zeilen, kopiere sie und füge sie in das Image deines Funkgeräts ein\n"
          "(vorher mit Radio > Download from radio gelesen). Oder File > Import, direkt in das geöffnete Image.\n"
          "Name: höchstens 10 Zeichen. Alle Kanäle stehen auf Duplex „off“: Senden ist gesperrt (Hörfunk-Leitfaden).\n"
          "Eine Zeile in USB, LSB oder CW funktioniert nur, wenn das Funkgerät oder seine Firmware diese Betriebsart kann.\n"
          "Prüfe die Regeln deines Landes: Bänder und Kanäle ändern sich je nach Region.\n",
    "pt": "Frequências e bandas do Guia de escuta de rádio, em CSV (fichas 7, 9 e seguintes).\n\n"
          "OBR_Frequencias_VHF-UHF_CHIRP.csv: canais de 18 a 1300 MHz, a gama do UV-K1 e do UV-K5 V3.\n"
          "OBR_Frequencias_HF_CHIRP.csv: canais abaixo de 18 MHz, para um recetor HF (UV-K1 com Si4732, ATS Mini, SDR).\n"
          "OBR_Bandas.csv: bandas com início e fim (MHz), modulação, passo, uso e ficha do livro.\n\n"
          "No CHIRP: File > Open o ficheiro CSV, seleciona as linhas desejadas, copia-as e cola-as na imagem do teu rádio\n"
          "(lida primeiro com Radio > Download from radio). Ou File > Import, diretamente na imagem aberta.\n"
          "Nome: 10 caracteres no máximo. Todos os canais estão em Duplex «off»: a emissão está bloqueada (guia de escuta).\n"
          "Uma linha em USB, LSB ou CW só funciona se o rádio ou o seu firmware souber fazer esse modo.\n"
          "Verifica as regras do teu país: as bandas e os canais mudam conforme a região.\n",
    "fr": "Fréquences et bandes du Guide d'écoute radio, en CSV (fiches 7, 9 et suivantes).\n\n"
          "OBR_Frequences_VHF-UHF_CHIRP.csv : canaux de 18 à 1300 MHz, la plage de l'UV-K1 et de l'UV-K5 V3.\n"
          "OBR_Frequences_HF_CHIRP.csv : canaux sous 18 MHz, pour un récepteur HF (UV-K1 avec Si4732, ATS Mini, SDR).\n"
          "OBR_Bandes.csv : bandes avec début et fin (MHz), modulation, pas, usage et fiche du livre.\n\n"
          "Dans CHIRP : Fichier > Ouvrir le fichier CSV, sélectionne les lignes voulues, copie-les, puis colle-les dans l'image de ta radio\n"
          "(lue d'abord avec Radio > Télécharger depuis la radio). Ou Fichier > Importer, directement dans l'image ouverte.\n"
          "Nom : 10 caractères au plus. Tous les canaux sont en Duplex « off » : l'émission est bloquée (guide d'écoute).\n"
          "frcan.csv : les canaux de l'auteur du livre (2864 canaux, émission bloquée), rangés pour Falcon 4K (4096 mémoires) :\n"
          "au-delà des 200 canaux des firmwares classiques ; avec un autre firmware, ne copie dans CHIRP que les lignes voulues.\n"
          "Les mêmes canaux, en tableaux imprimables : FrOpenBookRadioChannels (PDF à côté du livre).\n"
          "Une ligne en USB, LSB ou CW n'est lue que si la radio ou son firmware sait faire ce mode.\n"
          "Vérifie les règles de ton pays : les bandes et les canaux changent selon la région.\n",
    "en": "Frequencies and bands of the Radio Listening Guide, as CSV (sheets 7, 9 and others).\n\n"
          "OBR_Frequencies_VHF-UHF_CHIRP.csv: channels from 18 to 1300 MHz, the UV-K1 and UV-K5 V3 range.\n"
          "OBR_Frequencies_HF_CHIRP.csv: channels below 18 MHz, for an HF receiver (UV-K1 with Si4732, ATS Mini, SDR).\n"
          "OBR_Bands.csv: bands with start and end (MHz), modulation, step, use and sheet of the book.\n\n"
          "In CHIRP: File > Open the CSV file, select the rows you want, copy them, then paste them into your radio image\n"
          "(first read with Radio > Download from radio). Or File > Import, straight into the open image.\n"
          "Names: 10 characters at most. All channels use Duplex \"off\": transmit is blocked (listening guide).\n"
          "A USB, LSB or CW row only works if the radio or its firmware supports that mode.\n"
          "Check your country's rules: bands and channels vary by region.\n"}[LG])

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

TXT = {"ru": ("README.txt",
              "Офлайн-набор Руководства по прослушиванию радио (OpenBookRadio) - лист 9 книги\n\n"
              f"UVStudio/: UV Studio {ver} от F4HWN (Armel Fauveau), копия папки uvstudio\n"
              "  из репозитория github.com/armel/armel.github.io, под лицензией Apache 2.0 (файлы LICENSE и NOTICE).\n"
              "  Убрано из набора: папка assets/factory (заводские прошивки и логотип Quansheng, не свободные);\n"
              "  поэтому функция Factory reset требует онлайн-версии, armel.github.io/uvstudio.\n"
              "  Чтобы открыть без Интернета: двойной щелчок по UVStudio/index.html в Chrome, Edge, Brave, Opera или Chromium.\n"
              "  Без сети: живой экран, клавиатура, журнал RF, прошивка файла .bin, слоты multiboot,\n"
              "  приложения .app, калибровка, логотип. Онлайн-каталоги и Factory reset требуют Интернета.\n"
              "  Последняя онлайн-версия: armel.github.io/uvstudio\n\n"
              "VSISA/: идентификатор режимов из книги (HTML-страница, без Интернета), с его LISEZMOI (на французском).\n"
              "DIY13Pgm/: программа радио Si4732 из листа DIY13 (Arduino IDE), с её LISEZMOI (на французском).\n"
              "Эти две программы написаны для книги (лицензия CC BY-NC-SA 4.0).\n"),
       "uk": ("README.txt",
              "Офлайн-набір Посібника із прослуховування радіо (OpenBookRadio) - аркуш 9 книги\n\n"
              f"UVStudio/: UV Studio {ver} від F4HWN (Armel Fauveau), копія теки uvstudio\n"
              "  з репозиторію github.com/armel/armel.github.io, під ліцензією Apache 2.0 (файли LICENSE і NOTICE).\n"
              "  Прибрано з набору: теку assets/factory (заводські прошивки і логотип Quansheng, не вільні);\n"
              "  тому функція Factory reset потребує онлайн-версії, armel.github.io/uvstudio.\n"
              "  Щоб відкрити без Інтернету: подвійне клацання на UVStudio/index.html у Chrome, Edge, Brave, Opera або Chromium.\n"
              "  Без мережі: живий екран, клавіатура, журнал RF, прошивання файла .bin, слоти multiboot,\n"
              "  застосунки .app, калібрування, логотип. Онлайн-каталоги і Factory reset потребують Інтернету.\n"
              "  Остання онлайн-версія: armel.github.io/uvstudio\n\n"
              "VSISA/: ідентифікатор режимів із книги (HTML-сторінка, без Інтернету), з його LISEZMOI (французькою).\n"
              "DIY13Pgm/: програма радіо Si4732 з аркуша DIY13 (Arduino IDE), з її LISEZMOI (французькою).\n"
              "Ці дві програми написано для книги (ліцензія CC BY-NC-SA 4.0).\n"),
       "es": ("LEEME.txt",
              "Kit sin conexión de la Guía de escucha de radio (OpenBookRadio) - ficha 9 del libro\n\n"
              f"UVStudio/: UV Studio {ver} de F4HWN (Armel Fauveau), copia de la carpeta uvstudio\n"
              "  del repositorio github.com/armel/armel.github.io, con licencia Apache 2.0 (archivos LICENSE y NOTICE).\n"
              "  Quitado del kit: la carpeta assets/factory (firmwares de fábrica y logo de Quansheng, que no son libres);\n"
              "  la función Factory reset necesita por eso la versión en línea, armel.github.io/uvstudio.\n"
              "  Para abrirlo sin Internet: doble clic en UVStudio/index.html, en Chrome, Edge, Brave, Opera o Chromium.\n"
              "  Sin red: pantalla en directo, teclado, registro RF, flasheo de un archivo .bin, posiciones multiboot,\n"
              "  aplicaciones .app, calibración, logo. Los catálogos en línea y Factory reset necesitan Internet.\n"
              "  Última versión en línea: armel.github.io/uvstudio\n\n"
              "VSISA/: el identificador de modos del libro (una página HTML, sin Internet), con su LISEZMOI (en francés).\n"
              "DIY13Pgm/: el programa de la radio Si4732 de la ficha DIY13 (Arduino IDE), con su LISEZMOI (en francés).\n"
              "Estos dos programas se escribieron para el libro (licencia CC BY-NC-SA 4.0).\n"),
       "cs": ("PRECTI-ME.txt",
              "Offline sada Průvodce poslechem rádia (OpenBookRadio) - list 9 knihy\n\n"
              f"UVStudio/: UV Studio {ver} od F4HWN (Armel Fauveau), kopie složky uvstudio\n"
              "  z repozitáře github.com/armel/armel.github.io, pod licencí Apache 2.0 (soubory LICENSE a NOTICE).\n"
              "  Ze sady odstraněno: složka assets/factory (tovární firmwary a logo Quansheng, které nejsou svobodné);\n"
              "  funkce Factory reset proto vyžaduje online verzi, armel.github.io/uvstudio.\n"
              "  Otevření bez internetu: dvojklik na UVStudio/index.html, v Chrome, Edge, Brave, Opeře nebo Chromiu.\n"
              "  Bez sítě: živý displej, klávesnice, RF log, flashování souboru .bin, sloty multiboot,\n"
              "  aplikace .app, kalibrace, logo. Online katalogy a Factory reset vyžadují internet.\n"
              "  Nejnovější online verze: armel.github.io/uvstudio\n\n"
              "VSISA/: nástroj knihy pro identifikaci režimů (jedna stránka HTML, bez internetu), s jeho LISEZMOI (francouzsky).\n"
              "DIY13Pgm/: program radiostanice Si4732 z listu DIY13 (Arduino IDE), s jeho LISEZMOI (francouzsky).\n"
              "Tyto dva programy byly napsány pro knihu (licence CC BY-NC-SA 4.0).\n"),
       "nl": ("LEESMIJ.txt",
              "Offline kit van de Radioluistergids (OpenBookRadio) - blad 9 van het boek\n\n"
              f"UVStudio/: UV Studio {ver} van F4HWN (Armel Fauveau), kopie van de map uvstudio\n"
              "  uit de repository github.com/armel/armel.github.io, onder Apache 2.0-licentie (bestanden LICENSE en NOTICE).\n"
              "  Uit de kit verwijderd: de map assets/factory (fabrieksfirmwares en logo van Quansheng, die niet vrij zijn);\n"
              "  de functie Factory reset vraagt dus de online versie, armel.github.io/uvstudio.\n"
              "  Zonder internet openen: dubbelklik op UVStudio/index.html, in Chrome, Edge, Brave, Opera of Chromium.\n"
              "  Zonder netwerk: live scherm, toetsenbord, RF-log, flashen van een .bin-bestand, multibootslots,\n"
              "  .app-apps, kalibratie, logo. De online catalogi en Factory reset vragen internet.\n"
              "  Nieuwste online versie: armel.github.io/uvstudio\n\n"
              "VSISA/: de modusidentificatietool van het boek (één HTML-pagina, zonder internet), met zijn LISEZMOI (in het Frans).\n"
              "DIY13Pgm/: het programma van de Si4732-radio van blad DIY13 (Arduino IDE), met zijn LISEZMOI (in het Frans).\n"
              "Deze twee programma's zijn voor het boek geschreven (licentie CC BY-NC-SA 4.0).\n"),
       "de": ("LIESMICH.txt",
              "Offline-Kit des Hörfunk-Leitfadens (OpenBookRadio) - Blatt 9 des Buches\n\n"
              f"UVStudio/: UV Studio {ver} von F4HWN (Armel Fauveau), Kopie des Ordners uvstudio\n"
              "  aus dem Repository github.com/armel/armel.github.io, unter Apache-2.0-Lizenz (Dateien LICENSE und NOTICE).\n"
              "  Aus dem Kit entfernt: der Ordner assets/factory (Werksfirmwares und Logo von Quansheng, die nicht frei sind);\n"
              "  die Funktion Factory reset braucht daher die Online-Version, armel.github.io/uvstudio.\n"
              "  Ohne Internet öffnen: Doppelklick auf UVStudio/index.html, in Chrome, Edge, Brave, Opera oder Chromium.\n"
              "  Ohne Netz: Live-Display, Tastatur, RF-Log, Flashen einer .bin-Datei, Multiboot-Slots,\n"
              "  .app-Anwendungen, Kalibrierung, Logo. Die Online-Kataloge und Factory reset brauchen Internet.\n"
              "  Neueste Online-Version: armel.github.io/uvstudio\n\n"
              "VSISA/: der Funkmodus-Identifikator des Buches (eine HTML-Seite, ohne Internet), mit seinem LISEZMOI (auf Französisch).\n"
              "DIY13Pgm/: das Programm des Si4732-Radios aus Blatt DIY13 (Arduino IDE), mit seinem LISEZMOI (auf Französisch).\n"
              "Diese beiden Programme wurden für das Buch geschrieben (Lizenz CC BY-NC-SA 4.0).\n"),
       "pt": ("LEIA-ME.txt",
              "Kit offline do Guia de escuta de rádio (OpenBookRadio) - ficha 9 do livro\n\n"
              f"UVStudio/: UV Studio {ver} do F4HWN (Armel Fauveau), cópia da pasta uvstudio\n"
              "  do repositório github.com/armel/armel.github.io, sob licença Apache 2.0 (ficheiros LICENSE e NOTICE).\n"
              "  Retirado do kit: a pasta assets/factory (firmwares de fábrica e logótipo da Quansheng, que não são livres);\n"
              "  a função Factory reset pede por isso a versão online, armel.github.io/uvstudio.\n"
              "  Para o abrir sem Internet: duplo clique em UVStudio/index.html, no Chrome, Edge, Brave, Opera ou Chromium.\n"
              "  Sem rede: ecrã em direto, teclado, registo RF, gravação de um ficheiro .bin, posições multiboot,\n"
              "  aplicações .app, calibração, logótipo. Os catálogos online e o Factory reset pedem Internet.\n"
              "  Última versão online: armel.github.io/uvstudio\n\n"
              "VSISA/: o identificador de modos de rádio do livro (uma página HTML, sem Internet), com o seu LISEZMOI (em francês).\n"
              "DIY13Pgm/: o programa do rádio Si4732 da ficha DIY13 (Arduino IDE), com o seu LISEZMOI (em francês).\n"
              "Estes dois programas foram escritos para o livro (licença CC BY-NC-SA 4.0).\n"),
       "fr": ("LISEZMOI.txt",
              "Kit hors ligne du Guide d'écoute radio (OpenBookRadio) - fiche 9 du livre\n\n"
              f"UVStudio/ : UV Studio {ver} de F4HWN (Armel Fauveau), copie du dossier uvstudio\n"
              "  du dépôt github.com/armel/armel.github.io, sous licence Apache 2.0 (fichiers LICENSE et NOTICE).\n"
              "  Retiré du kit : le dossier assets/factory (firmwares d'usine et logo de Quansheng, qui ne sont pas libres) ;\n"
              "  la fonction Factory reset demande donc la version en ligne, armel.github.io/uvstudio.\n"
              "  Pour l'ouvrir sans Internet : double-clic sur UVStudio/index.html, dans Chrome, Edge, Brave, Opera ou Chromium.\n"
              "  Sans réseau : écran en direct, clavier, journal RF, flashage d'un fichier .bin, emplacements multiboot,\n"
              "  applications .app, calibration, logo. Les catalogues en ligne et Factory reset demandent Internet.\n"
              "  Dernière version en ligne : armel.github.io/uvstudio\n\n"
              "VSISA/ : l'identificateur de modes radio du livre (une page HTML, sans Internet), avec son LISEZMOI.\n"
              "DIY13Pgm/ : le programme de la radio Si4732 de la fiche DIY13 (Arduino IDE), avec son LISEZMOI.\n"
              "Ces deux programmes sont écrits pour le livre (licence CC BY-NC-SA 4.0).\n"),
       "en": ("README.txt",
              "Offline kit of the Radio Listening Guide (OpenBookRadio) - sheet 9 of the book\n\n"
              f"UVStudio/: UV Studio {ver} by F4HWN (Armel Fauveau), copy of the uvstudio folder\n"
              "  of the github.com/armel/armel.github.io repository, under the Apache 2.0 license (LICENSE and NOTICE files).\n"
              "  Left out of the kit: the assets/factory folder (Quansheng factory firmwares and logo, which are not free);\n"
              "  Factory reset therefore needs the online version, armel.github.io/uvstudio.\n"
              "  To open it without Internet: double-click UVStudio/index.html in Chrome, Edge, Brave, Opera or Chromium.\n"
              "  Offline: live screen, keypad, RF log, flashing a .bin file, multiboot slots, .app applications,\n"
              "  calibration, boot logo. The online catalogs and Factory reset need Internet.\n"
              "  Latest version online: armel.github.io/uvstudio\n\n"
              "VSISA/: the book's radio mode identifier (one HTML page, no Internet needed), with its README.\n"
              "DIY13Pgm/: the program of the Si4732 radio of sheet DIY13 (Arduino IDE), with its README.\n"
              "Both programs are written for the book (CC BY-NC-SA 4.0 license).\n")}[LG]
open(os.path.join(KIT, TXT[0]), "w", encoding="utf-8").write(TXT[1])
n = sum(len(f) for _, _, f in os.walk(KIT)); print("ok", KIT, n, "fichiers")
