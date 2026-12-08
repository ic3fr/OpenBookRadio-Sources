# -*- coding: utf-8 -*-
"""EssentialPrint : page de garde + les pages tirées du livre Lite (fiche 1 page 1, fiche 6 entière avec ses 100 signaux, fiches 11, 12 région 1, 27, 28, 48).
Usage : python3 essential_print.py LIVRE_LITE.pdf SORTIE.pdf VERSION [fr|en]"""
import sys, io, pypdf
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
SRC, OUT, VER = sys.argv[1:4]
LG = sys.argv[4] if len(sys.argv) > 4 else "fr"   # fr, en ou pt
EN = LG == "en"; PT = LG == "pt"; DE = LG == "de"; NL = LG == "nl"; CS = LG == "cs"; ES = LG == "es"; UK = LG == "uk"; RU = LG == "ru"
W_ = "Sheet " if EN else "Ficha " if PT else "Blatt " if DE else "Blad " if NL else "List " if CS else "Ficha " if ES else "Аркуш " if UK else "Лист " if RU else "Fiche "


NLT = {"Das Wichtigste zum Ausdrucken": "Het belangrijkste om te printen", "Hörfunk-Leitfaden · OpenBookRadio": "Radioluistergids · OpenBookRadio",
       "Was drin ist und woher es kommt": "Wat erin zit, en waar het vandaan komt", "Version": "Versie", "November 2026": "november 2026",
       "Kostenlos, nicht kommerziell, nicht verkaufen": "Gratis, niet-commercieel, niet verkopen"}

CST = {"Das Wichtigste zum Ausdrucken": "To nejdůležitější k vytištění", "Hörfunk-Leitfaden · OpenBookRadio": "Průvodce poslechem rádia · OpenBookRadio",
       "Was drin ist und woher es kommt": "Co obsahuje a odkud to pochází", "Version": "Verze", "November 2026": "listopad 2026",
       "Kostenlos, nicht kommerziell, nicht verkaufen": "Zdarma, nekomerční, neprodávat"}


EST = {"Das Wichtigste zum Ausdrucken": "Lo esencial para imprimir", "Hörfunk-Leitfaden · OpenBookRadio": "Guía de escucha de radio · OpenBookRadio",
       "Was drin ist und woher es kommt": "Qué contiene y de dónde viene", "Version": "Versión", "November 2026": "noviembre de 2026",
       "Kostenlos, nicht kommerziell, nicht verkaufen": "Gratuito, no comercial, no vender", "Seite": "página"}


UKT = {"Das Wichtigste zum Ausdrucken": "Найважливіше для друку", "Hörfunk-Leitfaden · OpenBookRadio": "Посібник із прослуховування радіо · OpenBookRadio",
       "Was drin ist und woher es kommt": "Що всередині і звідки це", "Version": "Версія", "November 2026": "листопад 2026",
       "Kostenlos, nicht kommerziell, nicht verkaufen": "Безкоштовно, некомерційно, не продавати"}


RUT = {"Das Wichtigste zum Ausdrucken": "Самое важное для печати", "Hörfunk-Leitfaden · OpenBookRadio": "Руководство по прослушиванию радио · OpenBookRadio",
       "Was drin ist und woher es kommt": "Что внутри и откуда это", "Version": "Версия", "November 2026": "ноябрь 2026",
       "Kostenlos, nicht kommerziell, nicht verkaufen": "Бесплатно, некоммерчески, не продавать"}


def T(fr, en, pt, de=None):
    if RU: return RUT.get(de, de) if de and not de.endswith("Bildschirme mehr gibt.") else de.replace("Seiten zum Aufhängen über dem Schreibtisch, für den Tag, an dem es keine Bildschirme mehr gibt.", "страниц, чтобы повесить над столом, на тот день, когда экранов больше не будет.") if de else RUT.get(pt, pt)
    if UK: return UKT.get(de, de) if de and not de.endswith("Bildschirme mehr gibt.") else de.replace("Seiten zum Aufhängen über dem Schreibtisch, für den Tag, an dem es keine Bildschirme mehr gibt.", "сторінки, щоб повісити над столом, на той день, коли екранів більше не буде.") if de else UKT.get(pt, pt)
    if ES: return EST.get(de, de) if de and not de.endswith("Bildschirme mehr gibt.") else de.replace("Seiten zum Aufhängen über dem Schreibtisch, für den Tag, an dem es keine Bildschirme mehr gibt.", "páginas para colgar encima del escritorio, para el día en que ya no haya pantallas.") if de else EST.get(pt, pt)
    if CS: return CST.get(de, de) if de and not de.endswith("Bildschirme mehr gibt.") else de.replace("Seiten zum Aufhängen über dem Schreibtisch, für den Tag, an dem es keine Bildschirme mehr gibt.", "stran k pověšení nad stůl, pro den, kdy už nebudou obrazovky.")
    if NL: return NLT.get(de, de) if de and not de.endswith("Bildschirme mehr gibt.") else de.replace("Seiten zum Aufhängen über dem Schreibtisch, für den Tag, an dem es keine Bildschirme mehr gibt.", "pagina's om boven het bureau op te hangen, voor de dag dat er geen schermen meer zijn.")
    return en if EN else pt if PT else de if DE else fr
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
r = pypdf.PdfReader(SRC); o = {}


def walk(x):
    for y in x:
        if isinstance(y, list): walk(y)
        else: o[y.title] = r.get_destination_page_number(y)
walk(r.outline)
ks = sorted(o, key=o.get)


def span(prefix, first_only=False):
    for i, k in enumerate(ks):
        if k.startswith(prefix):
            a = o[k]; b = o[ks[i + 1]] - 1
            n = 1 if first_only is True else (first_only or 0)
            return (k, list(range(a, min(b + 1, a + n) if n else b + 1)))
    raise SystemExit("introuvable : " + prefix)


SEL = [("Fiche 1 ", True, "Ondes, propagation et antennes (première page : le spectre et la carte)"),
       ("Fiche 6 ", False, "Visualiser un signal : la méthode et les 100 signaux"),
       ("Fiche 11 ", False, "Bandes radioamateur"),
       ("Fiche 12 · Bandes broadcast", False, "Bandes broadcast, région 1 (Europe, Afrique)"),
       ("Fiche 28 ", False, "Fréquences d'urgence"),
       ("Fiche 29 ", False, "Balises de détresse"),
       ("Fiche 51 ", False, "Morse, alphabet, codes Q et CB, préfixes")]
if EN:
    SEL = [("Sheet 1 ", True, "Waves, propagation and antennas (first page: the spectrum and the map)"),
           ("Sheet 6 ", False, "Visualizing a signal: the method and the 100 signals"),
           ("Sheet 11 ", False, "Amateur radio bands"),
           ("Sheet 12 · Broadcast bands", False, "Broadcast bands, Region 1 (Europe, Africa)"),
           ("Sheet 28 ", False, "Emergency frequencies"),
           ("Sheet 29 ", False, "Distress beacons"),
           ("Sheet 51 ", False, "Morse, alphabet, Q and CB codes, prefixes")]
if PT:
    SEL = [("Ficha 1 ", True, "Ondas, propagação e antenas (primeira página: o espectro e o mapa)"),
           ("Ficha 6 ", False, "Visualizar um sinal: o método e os 100 sinais"),
           ("Ficha 11 ", False, "Bandas de radioamador"),
           ("Ficha 12 · Bandas de radiodifusão", False, "Bandas de radiodifusão, região 1 (Europa, África)"),
           ("Ficha 28 ", False, "Frequências de emergência"),
           ("Ficha 29 ", False, "Balizas de socorro"),
           ("Ficha 51 ", False, "Morse, alfabeto, códigos Q e CB, prefixos")]
if DE:
    SEL = [("Blatt 1 ", True, "Wellen, Ausbreitung, Antennen (Seite 1: Spektrum und Karte)"),
           ("Blatt 6 ", False, "Ein Signal sichtbar machen: die Methode und die 100 Signale"),
           ("Blatt 11 ", False, "Amateurfunkbänder"),
           ("Blatt 12 · Rundfunkbänder", False, "Rundfunkbänder, Region 1 (Europa, Afrika)"),
           ("Blatt 28 ", False, "Notfrequenzen"),
           ("Blatt 29 ", False, "Notfunkbaken"),
           ("Blatt 51 ", False, "Morse, Alphabet, Q- und CB-Codes, Präfixe")]
if NL:
    SEL = [("Blad 1 ", True, "Golven, propagatie, antennes (pagina 1: spectrum en kaart)"),
           ("Blad 6 ", False, "Een signaal zichtbaar maken: de methode en de 100 signalen"),
           ("Blad 11 ", False, "Amateurbanden"),
           ("Blad 12 · Omroepbanden", False, "Omroepbanden, regio 1 (Europa, Afrika)"),
           ("Blad 28 ", False, "Noodfrequenties"),
           ("Blad 29 ", False, "Noodbakens"),
           ("Blad 51 ", False, "Morse, alfabet, Q- en CB-codes, prefixen")]
if CS:
    SEL = [("List 1 ", True, "Vlny, šíření, antény (strana 1: spektrum a mapa)"),
           ("List 6 ", False, "Zviditelnit signál: postup a 100 signálů"),
           ("List 11 ", False, "Radioamatérská pásma"),
           ("List 12 · Vysílací pásma", False, "Vysílací pásma, region 1 (Evropa, Afrika)"),
           ("List 28 ", False, "Nouzové kmitočty"),
           ("List 29 ", False, "Tísňové majáky"),
           ("List 51 ", False, "Morseovka, hláskovací abeceda, Q-kódy a kódy CB, prefixy")]
if ES:
    SEL = [("Ficha 1 ", True, "Ondas, propagación y antenas (primera página: el espectro y el mapa)"),
           ("Ficha 6 ", False, "Visualizar una señal: el método y las 100 señales"),
           ("Ficha 11 ", False, "Bandas de radioaficionado"),
           ("Ficha 12 · Bandas de radiodifusión", False, "Bandas de radiodifusión, región 1 (Europa, África)"),
           ("Ficha 28 ", False, "Frecuencias de emergencia"),
           ("Ficha 29 ", False, "Balizas de socorro"),
           ("Ficha 51 ", False, "Morse, alfabeto, códigos Q y CB, prefijos")]
if UK:
    SEL = [("Аркуш 1 ", True, "Хвилі, поширення і антени (перша сторінка: спектр і карта)"),
           ("Аркуш 6 ", False, "Візуалізувати сигнал: метод і 100 сигналів"),
           ("Аркуш 11 ", False, "Аматорські діапазони"),
           ("Аркуш 12 · Діапазони мовлення", False, "Діапазони мовлення, регіон 1 (Європа, Африка)"),
           ("Аркуш 28 ", False, "Аварійні частоти"),
           ("Аркуш 29 ", False, "Маяки лиха"),
           ("Аркуш 51 ", False, "Морзянка, абетка, Q-коди і коди CB, префікси")]
if RU:
    SEL = [("Лист 1 ", True, "Волны, распространение и антенны (первая страница: спектр и карта)"),
           ("Лист 6 ", False, "Визуализировать сигнал: метод и 100 сигналов"),
           ("Лист 11 ", False, "Любительские диапазоны"),
           ("Лист 12 · Диапазоны вещания", False, "Диапазоны вещания, регион 1 (Европа, Африка)"),
           ("Лист 28 ", False, "Аварийные частоты"),
           ("Лист 29 ", False, "Маяки бедствия"),
           ("Лист 51 ", False, "Морзянка, алфавит, Q-коды и коды CB, префиксы")]
pages, rows = [], []
for pre, fo, lab in SEL:
    k, pp = span(pre, fo); n = pre[len(W_):].split(" ·")[0].strip()
    rows.append((n, lab, len(pp))); pages += pp
NAVY = colors.HexColor("#0B2A4A")
b = io.BytesIO(); c = canvas.Canvas(b, pagesize=A4); W, H = A4
c.setFillColor(NAVY); c.rect(0, H - 60 * mm, W, 60 * mm, stroke=0, fill=1)
c.setFillColor(colors.white); c.setFont("DV-B", 26); c.drawString(20 * mm, H - 30 * mm, T("L'essentiel à imprimer", "The essentials to print", "O essencial para imprimir", "Das Wichtigste zum Ausdrucken"))
c.setFont("DV", 12); c.drawString(20 * mm, H - 40 * mm, T("Guide d'écoute radio · OpenBookRadio", "Radio Listening Guide · OpenBookRadio", "Guia de escuta de rádio · OpenBookRadio", "Hörfunk-Leitfaden · OpenBookRadio"))
c.setFillColor(colors.HexColor("#C9D6E4")); c.setFont("DV", 9.5)
c.drawString(20 * mm, H - 49 * mm, T(f"{len(pages)} pages à afficher au-dessus du bureau, pour le jour où il n'y a plus d'écran.", f"{len(pages)} pages to put up above the desk, for the day there are no more screens.", f"{len(pages)} páginas para afixar por cima da secretária, para o dia em que já não houver ecrãs.", f"{len(pages)} Seiten zum Aufhängen über dem Schreibtisch, für den Tag, an dem es keine Bildschirme mehr gibt."))
c.setFillColor(NAVY); c.setFont("DV-B", 12); y = H - 78 * mm
c.drawString(20 * mm, y, T("Ce qu'il y a dedans, et d'où ça vient", "What is inside, and where it comes from", "O que tem lá dentro, e de onde vem", "Was drin ist und woher es kommt")); y -= 10 * mm
for n, lab, k in rows:
    c.setFillColor(colors.HexColor("#FF8A3D")); c.roundRect(20 * mm, y - 2.2 * mm, 21 * mm, 7 * mm, 1.5 * mm, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont("DV-B", 9.5); c.drawCentredString(30.5 * mm, y, W_ + n)
    c.setFillColor(NAVY); c.setFont("DV", 10.5); c.drawString(45 * mm, y, lab)
    c.setFillColor(colors.HexColor("#6B6B7B")); c.setFont("DV", 9); c.drawRightString(W - 20 * mm, y, f"{k} " + (("Seiten" if k > 1 else "Seite") if DE else ("pagina's" if k > 1 else "pagina") if NL else ("strana" if k == 1 else "strany" if k < 5 else "stran") if CS else ("páginas" if k > 1 else "página") if ES else ("сторінка" if k == 1 else "сторінки" if k < 5 else "сторінок") if UK else ("страница" if k == 1 else "страницы" if k < 5 else "страниц") if RU else T("page", "page", "página") + ("s" if k > 1 else "")))
    y -= 11 * mm
c.setFillColor(colors.HexColor("#2A213F")); c.setFont("DV", 9.5); y -= 4 * mm
for line in (["Each page shows its sheet number at the bottom: find the rest, the explanations and the cross-references",
              "in the full book (EnOpenBookRadioAIO or EnOpenBookRadioLiteT1, same sheet number).",
              "Tip: print in color if possible, otherwise in grayscale; the tables stay readable."] if EN else
             ["Cada página tem em baixo o número da sua ficha: encontra o resto, as explicações e as remissões",
              "no livro completo (PtOpenBookRadioAIO ou PtOpenBookRadioLiteT1, mesmo número de ficha).",
              "Conselho: imprime a cores se possível, senão em tons de cinzento; as tabelas continuam legíveis."] if PT else
             ["Jede Seite trägt unten die Nummer ihres Blattes: Den Rest, die Erklärungen und die Verweise findest du",
              "im vollständigen Buch (DeOpenBookRadioAIO oder DeOpenBookRadioLiteT1, gleiche Blattnummer).",
              "Tipp: Drucke wenn möglich in Farbe, sonst in Graustufen; die Tabellen bleiben lesbar."] if DE else
             ["Elke pagina draagt onderaan het nummer van haar blad: het vervolg, de uitleg en de verwijzingen vind je",
              "in het volledige boek (NlOpenBookRadioAIO of NlOpenBookRadioLiteT1, hetzelfde bladnummer).",
              "Tip: print zo mogelijk in kleur, anders in grijstinten; de tabellen blijven leesbaar."] if NL else
             ["Každá strana nese dole číslo svého listu: pokračování, vysvětlení a odkazy najdeš",
              "v úplné knize (CzOpenBookRadioAIO nebo CzOpenBookRadioLiteT1, stejné číslo listu).",
              "Rada: tiskni pokud možno barevně, jinak v odstínech šedi; tabulky zůstanou čitelné."] if CS else
             ["Cada página lleva abajo el número de su ficha: encontrarás el resto, las explicaciones y las referencias",
              "en el libro completo (EsOpenBookRadioAIO o EsOpenBookRadioLiteT1, mismo número de ficha).",
              "Consejo: imprime en color si puedes, si no en escala de grises; las tablas siguen siendo legibles."] if ES else
             ["Кожна сторінка має внизу номер свого аркуша: продовження, пояснення і посилання знайдеш",
              "у повній книзі (UaOpenBookRadioAIO або UaOpenBookRadioLiteT1, той самий номер аркуша).",
              "Порада: друкуй у кольорі, якщо можеш, інакше у відтінках сірого; таблиці залишаються читабельними."] if UK else
             ["Каждая страница внизу несёт номер своего листа: продолжение, пояснения и ссылки найдёшь",
              "в полной книге (RuOpenBookRadioAIO или RuOpenBookRadioLiteT1, тот же номер листа).",
              "Совет: печатай в цвете, если можешь, иначе в оттенках серого; таблицы остаются читаемыми."] if RU else
             ["Chaque page porte en bas le numéro de sa fiche : retrouve la suite, les explications et les renvois",
              "dans le livre complet (FrOpenBookRadioAIO ou FrOpenBookRadioLiteT1, même numéro de fiche).",
              "Conseil : imprime en couleur si possible, sinon en niveaux de gris ; les tableaux restent lisibles."]):
    c.drawString(20 * mm, y, line); y -= 5.5 * mm
c.setStrokeColor(colors.HexColor("#C9D6E4")); c.line(20 * mm, 18 * mm, W - 20 * mm, 18 * mm)
c.setFillColor(colors.HexColor("#6B6B7B")); c.setFont("DV", 7.5)
c.drawString(20 * mm, 12 * mm, T("Version", "Version", "Versão", "Version") + f" {VER} · " + T("décembre 2026", "December 2026", "dezembro de 2026", "Dezember 2026") + " · ic3ric4 (ic3fr)")
c.drawRightString(W - 20 * mm, 12 * mm, T("Gratuit, non commercial, ne pas vendre", "Free, non-commercial, not for sale", "Gratuito, não comercial, não vender", "Kostenlos, nicht kommerziell, nicht verkaufen") + " · CC BY-NC-SA 4.0")
c.showPage(); c.save()
w = pypdf.PdfWriter(); w.add_page(pypdf.PdfReader(io.BytesIO(b.getvalue())).pages[0])
for p in pages:
    pg = w.add_page(r.pages[p])
    if "/Annots" in pg:  # on garde les liens web ; les renvois vers des fiches absentes de cette sélection sont retirés
        keep = [a for a in pg["/Annots"] if a.get_object().get("/A", {}).get("/S") == "/URI"]
        pg[pypdf.generic.NameObject("/Annots")] = pypdf.generic.ArrayObject(keep)
w.add_metadata({"/Title": "OpenBookRadio - " + T("L'essentiel à imprimer", "The essentials to print", "O essencial para imprimir", "Das Wichtigste zum Ausdrucken"), "/Author": "ic3ric4 (ic3fr)"})
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
w.write(OUT); print("ok", OUT, "pages de fiches :", len(pages), [p + 1 for p in pages])
