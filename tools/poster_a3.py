# -*- coding: utf-8 -*-
"""Affiche A3 paysage : frise des ondes, frise des bandes HF (fréquences reconnues) et carte des stations.
Usage : python3 tools/poster_a3.py SORTIE.pdf fr|en VERSION"""
import sys, subprocess, os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
OUT, LG, VER = sys.argv[1:4]
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
IM = S + ("imgs/" if LG == "fr" else "imgs_en_all/")
os.makedirs(S + "test/chk", exist_ok=True)
hf = S + "test/chk/_frise_hf_%s.png" % LG
subprocess.run([sys.executable, S + "gen/gen_frise_hf.py", hf, LG], check=True, stdout=subprocess.DEVNULL)
oc = S + "test/chk/_frise_oc_%s.png" % LG
subprocess.run([sys.executable, S + "gen/gen_frise_oc.py", oc, LG], check=True, stdout=subprocess.DEVNULL)
T = {"fr": dict(t="Les ondes, les fréquences et les stations du monde", s="Guide d'écoute radio · OpenBookRadio · à afficher près du poste",
                a="Du son à la lumière (fiche 1)", b="Bandes radioamateur HF : les fréquences reconnues (fiches 11, 30 et 31)", c="Stations de référence dans le monde (fiche 1)", d="Bandes de radiodiffusion et radioamateur, début et fin (fiches 11 et 12)",
                src="Fréquences : centres d'activité du plan de bandes HF de l'IARU région 1 (2020) pour la CW QRP, la BLU QRP, la SSTV et l'urgence (14 300 et 21 360 kHz : centres mondiaux) ; "
                    "fréquences par défaut de WSJT-X, les mêmes dans le monde entier, pour FT8, FT4 et WSPR ; balises du projet IBP (ncdxf.org). Fréquences du dial en USB : des centres d'activité, pas des canaux réservés. "
                    "Bandes : radiodiffusion selon le Règlement des radiocommunications de l'UIT, radioamateur selon l'IARU région 1 ; elles changent selon la région, vérifiez le plan de votre pays.",
                lic="Gratuit, non commercial, ne pas vendre · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "en": dict(t="Waves, frequencies and stations of the world", s="Radio Listening Guide · OpenBookRadio · to pin up next to the radio",
                a="From sound to light (sheet 1)", b="HF amateur bands: recognized frequencies (sheets 11, 30 and 31)", c="Reference stations around the world (sheet 1)", d="Broadcast and amateur bands, start and end (sheets 11 and 12)",
                src="Frequencies: IARU Region 1 HF band plan (2020) centres of activity for QRP CW, QRP SSB, SSTV and emergency (14,300 and 21,360 kHz: global centres); "
                    "WSJT-X default frequencies, the same worldwide, for FT8, FT4 and WSPR; IBP beacons (ncdxf.org). USB dial frequencies: centres of activity, not reserved channels. "
                    "Bands: broadcasting from the ITU Radio Regulations, amateur radio from IARU Region 1; they vary by region, check your country's plan.",
                lic="Free, non-commercial, not for sale · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "pt": dict(t="As ondas, as frequências e as estações do mundo", s="Guia de escuta de rádio · OpenBookRadio · para afixar perto do rádio",
                a="Do som à luz (ficha 1)", b="Bandas de radioamador HF: as frequências reconhecidas (fichas 11, 30 e 31)", c="Estações de referência no mundo (ficha 1)", d="Bandas de radiodifusão e de radioamador, início e fim (fichas 11 e 12)",
                src="Frequências: centros de atividade do plano de bandas HF da IARU região 1 (2020) para CW QRP, BLU QRP, SSTV e emergência (14 300 e 21 360 kHz: centros mundiais); "
                    "frequências por defeito do WSJT-X, as mesmas no mundo inteiro, para FT8, FT4 e WSPR; balizas do projeto IBP (ncdxf.org). Frequências do dial em USB: centros de atividade, não canais reservados. "
                    "Bandas: radiodifusão segundo o Regulamento das Radiocomunicações da UIT, radioamador segundo a IARU região 1; mudam conforme a região, verifica o plano do teu país.",
                lic="Gratuito, não comercial, não vender · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "de": dict(t="Die Wellen, Frequenzen und Sender der Welt", s="Hörfunk-Leitfaden · OpenBookRadio · zum Aufhängen neben dem Funkgerät",
                a="Vom Schall zum Licht (Blatt 1)", b="KW-Amateurfunkbänder: die anerkannten Frequenzen (Blätter 11, 30 und 31)", c="Referenzsender in der Welt (Blatt 1)", d="Rundfunk- und Amateurfunkbänder, Anfang und Ende (Blätter 11 und 12)",
                src="Frequenzen: Aktivitätszentren des KW-Bandplans der IARU Region 1 (2020) für CW QRP, SSB QRP, SSTV und Notfunk (14 300 und 21 360 kHz: weltweite Zentren); "
                    "Standardfrequenzen von WSJT-X, weltweit gleich, für FT8, FT4 und WSPR; Baken des IBP-Projekts (ncdxf.org). Skalenfrequenzen in USB: Aktivitätszentren, keine reservierten Kanäle. "
                    "Bänder: Rundfunk nach der Vollzugsordnung für den Funkdienst der ITU, Amateurfunk nach IARU Region 1; sie ändern sich je nach Region, prüfe den Plan deines Landes.",
                lic="Kostenlos, nicht kommerziell, nicht verkaufen · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "nl": dict(t="De golven, frequenties en stations van de wereld", s="Radioluistergids · OpenBookRadio · om naast de radio op te hangen",
                a="Van geluid tot licht (blad 1)", b="HF-amateurbanden: de erkende frequenties (bladen 11, 30 en 31)", c="Referentiestations in de wereld (blad 1)", d="Omroep- en amateurbanden, begin en einde (bladen 11 en 12)",
                src="Frequenties: activiteitscentra van het HF-bandplan van de IARU regio 1 (2020) voor CW QRP, SSB QRP, SSTV en noodverkeer (14 300 en 21 360 kHz: wereldwijde centra); "
                    "standaardfrequenties van WSJT-X, wereldwijd gelijk, voor FT8, FT4 en WSPR; bakens van het IBP-project (ncdxf.org). Dialfrequenties in USB: activiteitscentra, geen voorbehouden kanalen. "
                    "Banden: omroep volgens het Radioreglement van de ITU, zendamateurs volgens IARU regio 1; ze verschillen per regio, controleer het plan van je land.",
                lic="Gratis, niet-commercieel, niet verkopen · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "cs": dict(t="Vlny, kmitočty a stanice světa", s="Průvodce poslechem rádia · OpenBookRadio · k pověšení vedle radiostanice",
                a="Od zvuku ke světlu (list 1)", b="Radioamatérská pásma KV: uznávané kmitočty (listy 11, 30 a 31)", c="Referenční stanice ve světě (list 1)", d="Rozhlasová a radioamatérská pásma, začátek a konec (listy 11 a 12)",
                src="Kmitočty: střediska aktivity kmitočtového plánu KV IARU region 1 (2020) pro CW QRP, SSB QRP, SSTV a nouzový provoz (14 300 a 21 360 kHz: celosvětová střediska); "
                    "standardní kmitočty WSJT-X, celosvětově stejné, pro FT8, FT4 a WSPR; majáky projektu IBP (ncdxf.org). Kmitočty dialu v USB: střediska aktivity, ne vyhrazené kanály. "
                    "Pásma: rozhlas podle Radiokomunikačního řádu ITU, radioamatéři podle IARU region 1; liší se podle regionu, ověř plán své země.",
                lic="Zdarma, nekomerční, neprodávat · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "es": dict(t="Las ondas, frecuencias y estaciones del mundo", s="Guía de escucha de radio · OpenBookRadio · para colgar junto a la radio",
                a="Del sonido a la luz (ficha 1)", b="Bandas de radioaficionado de HF: las frecuencias reconocidas (fichas 11, 30 y 31)", c="Estaciones de referencia en el mundo (ficha 1)", d="Bandas de radiodifusión y de radioaficionado, principio y fin (fichas 11 y 12)",
                src="Frecuencias: centros de actividad del plan de bandas de HF de la IARU región 1 (2020) para CW QRP, BLU QRP, SSTV y emergencias (14 300 y 21 360 kHz: centros mundiales); "
                    "frecuencias estándar de WSJT-X, iguales en todo el mundo, para FT8, FT4 y WSPR; balizas del proyecto IBP (ncdxf.org). Frecuencias de dial en USB: centros de actividad, no canales reservados. "
                    "Bandas: radiodifusión según el Reglamento de Radiocomunicaciones de la UIT, radioaficionados según la IARU región 1; cambian según la región, comprueba el plan de tu país.",
                lic="Gratuito, no comercial, no vender · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "uk": dict(t="Хвилі, частоти і станції світу", s="Посібник із прослуховування радіо · OpenBookRadio · щоб повісити біля радіостанції",
                a="Від звуку до світла (аркуш 1)", b="Аматорські HF-діапазони: визнані частоти (аркуші 11, 30 і 31)", c="Еталонні станції у світі (аркуш 1)", d="Діапазони мовлення і радіоаматорів, початок і кінець (аркуші 11 і 12)",
                src="Частоти: центри активності плану HF-діапазонів IARU регіону 1 (2020) для CW QRP, SSB QRP, SSTV і аварійного зв'язку (14 300 і 21 360 кГц: світові центри); "
                    "стандартні частоти WSJT-X, однакові в усьому світі, для FT8, FT4 і WSPR; маяки проєкту IBP (ncdxf.org). Частоти шкали в USB: центри активності, а не зарезервовані канали. "
                    "Діапазони: мовлення за Регламентом радіозв'язку МСЕ, радіоаматори за IARU регіону 1; вони різняться залежно від регіону, перевір план своєї країни.",
                lic="Безкоштовно, некомерційно, не продавати · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)"),
     "ru": dict(t="Волны, частоты и станции мира", s="Руководство по прослушиванию радио · OpenBookRadio · чтобы повесить рядом с рацией",
                a="От звука к свету (лист 1)", b="Любительские диапазоны HF: признанные частоты (листы 11, 30 и 31)", c="Эталонные станции в мире (лист 1)", d="Диапазоны вещания и радиолюбителей, начало и конец (листы 11 и 12)",
                src="Частоты: центры активности плана HF-диапазонов IARU региона 1 (2020) для CW QRP, SSB QRP, SSTV и аварийной связи (14 300 и 21 360 кГц: мировые центры); "
                    "стандартные частоты WSJT-X, одинаковые во всём мире, для FT8, FT4 и WSPR; маяки проекта IBP (ncdxf.org). Частоты шкалы в USB: центры активности, а не зарезервированные каналы. "
                    "Диапазоны: вещание по Регламенту радиосвязи МСЭ, радиолюбители по IARU региона 1; они различаются в зависимости от региона, проверь план своей страны.",
                lic="Бесплатно, некоммерчески, не продавать · CC BY-NC-SA 4.0 · ic3ric4 (ic3fr)")}[LG]
W, H = landscape(A3); c = canvas.Canvas(OUT, pagesize=(W, H)); NAVY = colors.HexColor("#0B2A4A")
c.setFillColor(NAVY); c.rect(0, H - 18 * mm, W, 18 * mm, stroke=0, fill=1)
c.setFillColor(colors.white); c.setFont("DV-B", 20); c.drawString(12 * mm, H - 12 * mm, T["t"])
c.setFillColor(colors.HexColor("#C9D6E4")); c.setFont("DV", 9.5); c.drawRightString(W - 12 * mm, H - 11.5 * mm, T["s"])
c.setFillColor(colors.HexColor("#FF8A3D")); c.rect(0, H - 19.2 * mm, W, 1.2 * mm, stroke=0, fill=1)
def title(x, y, txt):
    c.setFillColor(NAVY); c.setFont("DV-B", 10.5); c.drawString(x, y, txt)
top = H - 27 * mm; gap = 8 * mm; L = 12 * mm
fw = 190 * mm; fh = fw * 1278 / 2160
title(L, top, T["a"]); c.drawImage(IM + "spectre_frise.png", L, top - 3 * mm - fh, fw, fh)
hx = L + fw + gap; hw = W - hx - 12 * mm; hh = hw * 1500 / 2280
title(hx, top, T["b"]); c.drawImage(hf, hx, top - 3 * mm - hh, hw, hh)
y2 = top - 3 * mm - max(fh, hh) - 9 * mm
mh = y2 - 3 * mm - 16 * mm; mw = mh * 2250 / 1150
title(L, y2, T["c"]); c.drawImage(IM + "antennes_monde_v2.png", L, y2 - 3 * mm - mh, mw, mh)
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
tx = L + mw + gap; tw = W - tx - 12 * mm
oh = tw * 2.75 / 7.3
title(tx, y2, T["d"]); c.drawImage(oc, tx, y2 - 3 * mm - oh, tw, oh)
st = ParagraphStyle("s", fontName="DV", fontSize=8.2, leading=11, textColor=colors.HexColor("#2A213F"))
p = Paragraph(T["src"], st); w_, h_ = p.wrap(tw, 200 * mm); p.drawOn(c, tx, y2 - 3 * mm - oh - 4 * mm - h_)
c.setStrokeColor(colors.HexColor("#C9D6E4")); c.line(12 * mm, 11 * mm, W - 12 * mm, 11 * mm)
c.setFillColor(colors.HexColor("#6B6B7B")); c.setFont("DV", 7.5)
c.drawString(12 * mm, 6.5 * mm, {"pt": "Versão ", "nl": "Versie ", "cs": "Verze ", "es": "Versión ", "uk": "Версія ", "ru": "Версия "}.get(LG, "Version ") + VER + {"fr": " · décembre 2026", "pt": " · dezembro de 2026", "de": " · Dezember 2026", "nl": " · december 2026", "cs": " · prosinec 2026", "es": " · diciembre de 2026", "uk": " · грудень 2026", "ru": " · декабрь 2026"}.get(LG, " · December 2026"))
c.drawRightString(W - 12 * mm, 6.5 * mm, T["lic"])
c.showPage(); c.save(); print("ok", OUT)
