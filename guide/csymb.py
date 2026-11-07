# -*- coding: utf-8 -*-
"""Fiche 41 bis : les symboles des composants électroniques (lire un schéma).
Symboles dessinés par le code (vectoriels), d'après les conventions IEC 60617, avec les variantes américaines courantes.
Les noms sont dans le dictionnaire NOMS, une entrée par langue : la version de chaque langue prend ses noms."""
from lib import *
from reportlab.platypus import Flowable, CondPageBreak
import math

LG = "fr"
INK = colors.HexColor("#1A1A1A"); ACC = colors.HexColor("#1565C0"); GRY = colors.HexColor("#6B6B7B")
LW = 1.0


# ---------- outils de dessin (unités : mm, origine au centre de la case) ----------
class G:
    K = 0.86 * mm  # échelle : les symboles sont décrits sur ±12 × ±7 unités

    def __init__(self, c, ox, oy):
        self.c, self.ox, self.oy = c, ox, oy

    def P(self, x, y): return self.ox + x * self.K, self.oy + y * self.K

    def ln(self, *pts, col=INK, w=LW, dash=None):
        c = self.c; c.setStrokeColor(col); c.setLineWidth(w); c.setDash(dash) if dash else c.setDash()
        p = c.beginPath(); p.moveTo(*self.P(*pts[0]))
        for q in pts[1:]: p.lineTo(*self.P(*q))
        c.drawPath(p, stroke=1, fill=0); c.setDash()

    def poly(self, pts, fill=True, col=INK, w=LW):
        c = self.c; c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(w)
        p = c.beginPath(); p.moveTo(*self.P(*pts[0]))
        for q in pts[1:]: p.lineTo(*self.P(*q))
        p.close(); c.drawPath(p, stroke=1, fill=1 if fill else 0)

    def rect(self, x, y, w, h, fill=False, col=INK):
        c = self.c; c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(LW)
        c.rect(self.ox + x * self.K, self.oy + y * self.K, w * self.K, h * self.K, stroke=1, fill=1 if fill else 0)

    def circ(self, x, y, r, fill=False, col=INK, w=LW):
        c = self.c; c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(w)
        c.circle(self.ox + x * self.K, self.oy + y * self.K, r * self.K, stroke=1, fill=1 if fill else 0)

    def arc(self, x1, y1, x2, y2, a0, ext, col=INK):
        c = self.c; c.setStrokeColor(col); c.setLineWidth(LW)
        p = c.beginPath(); p.arc(*self.P(x1, y1), *self.P(x2, y2), startAng=a0, extent=ext); c.drawPath(p, stroke=1, fill=0)

    def bez(self, *pts, col=INK, w=LW, start=None):
        """Courbes de Bézier : pts = point de départ puis triplets (c1, c2, fin)."""
        c = self.c; c.setStrokeColor(col); c.setLineWidth(w)
        p = c.beginPath(); p.moveTo(*self.P(*pts[0]))
        for i in range(1, len(pts), 3): p.curveTo(*self.P(*pts[i]), *self.P(*pts[i + 1]), *self.P(*pts[i + 2]))
        c.drawPath(p, stroke=1, fill=0)

    def txt(self, x, y, s, size=7, col=INK, font="DV-B", align="c"):
        c = self.c; c.setFillColor(col); c.setFont(font, size); X, Y = self.P(x, y); Y -= size * 0.35
        (c.drawCentredString if align == "c" else c.drawString)(X, Y, s)

    def arrow(self, x1, y1, x2, y2, col=ACC, head=1.3):
        self.ln((x1, y1), (x2, y2), col=col, w=0.8)
        a = math.atan2(y2 - y1, x2 - x1); h = head
        self.poly([(x2, y2), (x2 - h * math.cos(a - 0.4), y2 - h * math.sin(a - 0.4)), (x2 - h * math.cos(a + 0.4), y2 - h * math.sin(a + 0.4))], col=col, w=0.5)

    def tri_head(self, x, y, ang, h=1.6, col=INK):
        self.poly([(x, y), (x - h * math.cos(ang - 0.45), y - h * math.sin(ang - 0.45)), (x - h * math.cos(ang + 0.45), y - h * math.sin(ang + 0.45))], col=col, w=0.5)

    def leads(self, a=-5, b=5, L=12):
        self.ln((-L, 0), (a, 0)); self.ln((b, 0), (L, 0))


def diode_core(g, x=0, s=1.0):
    g.poly([(x - 2.2 * s, 2.8 * s), (x - 2.2 * s, -2.8 * s), (x + 2.2 * s, 0)])
    return x + 2.2 * s


def coil_h(g, x0, n=4, w=3.0, y=0):
    for i in range(n):
        g.arc(x0 + i * w, y - w / 2, x0 + (i + 1) * w, y + w / 2, 180, -180)


def coil_v(g, x, y0, n=4, w=3.0, right=True):
    for i in range(n):
        g.arc(x - w / 2, y0 + i * w, x + w / 2, y0 + (i + 1) * w, 270, 180 if right else -180)


def gate_and(g, x0=-5, bubble=False):
    g.ln((x0 + 5, 4), (x0, 4), (x0, -4), (x0 + 5, -4))
    g.arc(x0 + 1, -4, x0 + 9, 4, 270, 180)
    out = x0 + 9
    if bubble: g.circ(out + 0.9, 0, 0.9); out += 1.8
    g.ln((-12, 2), (x0, 2)); g.ln((-12, -2), (x0, -2)); g.ln((out, 0), (12, 0))


def gate_or(g, x0=-5, bubble=False, xor=False):
    g.bez((x0, 4), (x0 + 2, 2), (x0 + 2, -2), (x0, -4))
    g.bez((x0, 4), (x0 + 5, 4), (x0 + 8, 3), (x0 + 10, 0))
    g.bez((x0, -4), (x0 + 5, -4), (x0 + 8, -3), (x0 + 10, 0))
    if xor: g.bez((x0 - 1.4, 4), (x0 + 0.6, 2), (x0 + 0.6, -2), (x0 - 1.4, -4))
    out = x0 + 10
    if bubble: g.circ(out + 0.9, 0, 0.9); out += 1.8
    xin = x0 + 1.3
    g.ln((-12, 2), (xin, 2)); g.ln((-12, -2), (xin, -2)); g.ln((out, 0), (12, 0))


def npn(g, pnp=False):
    g.circ(1.2, 0, 5.6)
    g.ln((-12, 0), (-1.6, 0)); g.ln((-1.6, 3.2), (-1.6, -3.2), w=1.6)
    g.ln((-1.6, 1.4), (3, 4.2), (3, 7)); g.ln((-1.6, -1.4), (3, -4.2), (3, -7))
    a = math.atan2(-4.2 + 1.4, 3 + 1.6)
    if pnp:
        g.tri_head(-0.9, -1.85, a + math.pi)
    else:
        g.tri_head(2.4, -3.85, a)


def mosfet(g, p=False):
    g.circ(1.0, 0, 5.8)
    g.ln((-12, -2.8), (-2.6, -2.8), (-2.6, 2.8))
    for ya, yb in ((2.0, 3.6), (-0.8, 0.8), (-3.6, -2.0)): g.ln((-1.2, ya), (-1.2, yb), w=1.4)
    g.ln((-1.2, 2.8), (2.8, 2.8), (2.8, 7)); g.ln((-1.2, -2.8), (2.8, -2.8), (2.8, -7)); g.ln((-1.2, 0), (2.8, 0), (2.8, -2.8))
    if p: g.tri_head(2.2, 0, 0)
    else: g.tri_head(-0.9, 0, math.pi)


def jfet(g, p=False):
    g.circ(0.8, 0, 5.6)
    g.ln((-0.4, 3.6), (-0.4, -3.6), w=1.6)
    g.ln((-0.4, 2.4), (3, 2.4), (3, 7)); g.ln((-0.4, -2.4), (3, -2.4), (3, -7))
    g.ln((-12, -2.4), (-0.4, -2.4))
    if p: g.tri_head(-3.6, -2.4, math.pi)
    else: g.tri_head(-0.6, -2.4, 0)


# ---------- les symboles ----------
def s_r_iec(g): g.leads(); g.rect(-5, -1.7, 10, 3.4)
def s_r_us(g):
    g.ln((-12, 0), (-6, 0), (-5, 1.8), (-3, -1.8), (-1, 1.8), (1, -1.8), (3, 1.8), (5, -1.8), (6, 0), (12, 0))
def s_rvar(g): s_r_iec(g); g.arrow(-5, -4, 5.5, 4.2)
def s_pot(g): s_r_iec(g); g.ln((0, -6.5), (0, -4.6)); g.tri_head(0, -1.9, math.pi / 2, col=ACC); g.ln((0, -4.6), (0, -2.6), col=ACC, w=0.8)
def s_ctn(g): s_r_iec(g); g.ln((-6.5, -4.2), (-4.5, -4.2), (5.5, 4.2), col=ACC, w=0.8); g.txt(9.0, -3.6, "-t°", 6.2, ACC)
def s_ldr(g): s_r_iec(g); g.arrow(-6, 7, -2.2, 2.6); g.arrow(-2.5, 7, 1.3, 2.6)
def s_c(g): g.leads(-0.9, 0.9); g.ln((-0.9, 4), (-0.9, -4), w=1.5); g.ln((0.9, 4), (0.9, -4), w=1.5)
def s_cpol(g): g.leads(-0.9, 0.9); g.ln((-0.9, 4), (-0.9, -4), w=1.5); g.rect(0.9, -4, 1.0, 8, fill=True); g.txt(-3.2, 3.8, "+", 8, ACC)
def s_cvar(g): s_c(g); g.arrow(-4.5, -4.5, 4.5, 4.8)
def s_l(g): g.ln((-12, 0), (-6, 0)); coil_h(g, -6); g.ln((6, 0), (12, 0))
def s_lfer(g): s_l(g); g.ln((-6, 2.6), (6, 2.6), col=ACC, w=0.9); g.ln((-6, 3.5), (6, 3.5), col=ACC, w=0.9)
def s_lvar(g): s_l(g); g.arrow(-5, -3.5, 5.5, 4.5)
def s_transfo(g):
    coil_v(g, -3.4, -6, right=True); coil_v(g, 3.4, -6, right=False)
    g.ln((-0.6, -6), (-0.6, 6), col=ACC, w=0.9); g.ln((0.6, -6), (0.6, 6), col=ACC, w=0.9)
    g.ln((-3.4, 6), (-10, 6)); g.ln((-3.4, -6), (-10, -6)); g.ln((3.4, 6), (10, 6)); g.ln((3.4, -6), (10, -6))
def s_quartz(g): g.leads(-2.8, 2.8); g.ln((-2.8, 3.6), (-2.8, -3.6), w=1.3); g.ln((2.8, 3.6), (2.8, -3.6), w=1.3); g.rect(-1.6, -2.6, 3.2, 5.2)
def s_fuse(g): g.leads(); g.rect(-5, -1.7, 10, 3.4); g.ln((-5, 0), (5, 0))
def s_d(g): g.leads(-2.2, 2.2); x = diode_core(g); g.ln((x, 2.8), (x, -2.8), w=1.3)
def s_zener(g): g.leads(-2.2, 2.2); x = diode_core(g); g.ln((x - 0.9, -3.4), (x, -2.8), (x, 2.8), (x + 0.9, 3.4), w=1.3)
def s_schottky(g): g.leads(-2.2, 2.2); x = diode_core(g); g.ln((x - 0.9, -1.9), (x - 0.9, -2.8), (x, -2.8), (x, 2.8), (x + 0.9, 2.8), (x + 0.9, 1.9), w=1.1)
def s_led(g): s_d(g); g.arrow(0.5, 3.2, 3.6, 6.4); g.arrow(2.8, 2.4, 5.9, 5.6)
def s_photod(g): s_d(g); g.arrow(3.6, 6.6, 0.6, 3.4); g.arrow(5.9, 5.8, 2.9, 2.6)
def s_varicap(g): g.leads(-2.2, 3.4); x = diode_core(g); g.ln((x, 2.8), (x, -2.8), w=1.3); g.ln((x + 1.2, 2.8), (x + 1.2, -2.8), w=1.3)
def s_thyr(g): s_d(g); g.ln((2.2, -1.2), (4.6, -4.0), (4.6, -5.6))
def s_triac(g):
    g.leads(-2.2, 2.2)
    g.poly([(-2.2, 3.2), (-2.2, 0.1), (2.2, 1.65)]); g.poly([(2.2, -0.1), (2.2, -3.2), (-2.2, -1.65)])
    g.ln((-2.2, 3.4), (-2.2, -3.4), w=1.3); g.ln((2.2, 3.4), (2.2, -3.4), w=1.3); g.ln((2.2, -2.4), (4.6, -4.6), (4.6, -5.8))
def s_bridge(g):
    T, R, B, L = (0, 6.2), (6.2, 0), (0, -6.2), (-6.2, 0)
    for a, b in ((L, T), (B, L), (R, T), (B, R)):
        g.ln(a, b)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; ang = math.atan2(b[1] - a[1], b[0] - a[0]); s = 1.35
        tip = (mx + s * math.cos(ang), my + s * math.sin(ang)); base = (mx - s * math.cos(ang), my - s * math.sin(ang))
        px, py = -math.sin(ang) * s * 1.1, math.cos(ang) * s * 1.1
        g.poly([tip, (base[0] + px, base[1] + py), (base[0] - px, base[1] - py)])
        g.ln((tip[0] + px, tip[1] + py), (tip[0] - px, tip[1] - py), w=1.2)
    g.txt(3.0, 6.9, "+", 7, ACC); g.txt(3.0, -6.6, "−", 7, ACC); g.txt(-8.4, 0.2, "~", 7.5, ACC); g.txt(8.4, 0.2, "~", 7.5, ACC)
def s_npn(g): npn(g)
def s_pnp(g): npn(g, pnp=True)
def s_nmos(g): mosfet(g)
def s_pmos(g): mosfet(g, p=True)
def s_njfet(g): jfet(g)
def s_pjfet(g): jfet(g, p=True)
def s_aop(g):
    g.poly([(-5, 5.6), (-5, -5.6), (6, 0)], fill=False)
    g.ln((-12, 2.6), (-5, 2.6)); g.ln((-12, -2.6), (-5, -2.6)); g.ln((6, 0), (12, 0))
    g.txt(-3.4, 2.6, "−", 7, ACC); g.txt(-3.4, -2.5, "+", 7, ACC)
def s_ci(g):
    g.rect(-5, -6, 10, 12); g.arc(-1.4, 4.6, 1.4, 7.4, 180, 180, col=INK)
    for y in (4, 1.4, -1.4, -4): g.ln((-8, y), (-5, y)); g.ln((5, y), (8, y))
def s_regul(g):
    g.rect(-5, -2.5, 10, 6); g.ln((-12, 0.5), (-5, 0.5)); g.ln((5, 0.5), (12, 0.5)); g.ln((0, -2.5), (0, -6.5))
    g.txt(-3, 0.5, "E", 5.5, ACC); g.txt(3, 0.5, "S", 5.5, ACC); g.txt(0, -1.3, "M", 5.5, ACC)
def s_opto(g):
    g.rect(-8, -6.2, 16, 12.4)
    g.ln((-4.5, 6.2), (-4.5, 2.2)); g.poly([(-6.6, 2.2), (-2.4, 2.2), (-4.5, -1.4)]); g.ln((-6.6, -1.4), (-2.4, -1.4), w=1.3); g.ln((-4.5, -1.4), (-4.5, -6.2))
    g.arrow(-1.8, 1.4, 1.2, 1.4); g.arrow(-1.8, -0.4, 1.2, -0.4)
    g.ln((2.4, 3), (2.4, -3), w=1.6); g.ln((2.4, 1.2), (5.2, 3.6), (5.2, 6.2)); g.ln((2.4, -1.2), (5.2, -3.6), (5.2, -6.2))
    g.tri_head(4.7, -3.2, math.atan2(-2.4, 2.8))
def s_pile(g): g.leads(-1, 1); g.ln((-1, 4.2), (-1, -4.2), w=1.1); g.ln((1, 2.2), (1, -2.2), w=2.4); g.txt(-3.4, 4, "+", 8, ACC)
def s_batt(g):
    g.ln((-12, 0), (-4, 0)); g.ln((4, 0), (12, 0))
    g.ln((-4, 4.2), (-4, -4.2), w=1.1); g.ln((-2.2, 2.2), (-2.2, -2.2), w=2.4)
    g.ln((-2.2, 0), (2.2, 0), dash=[1.5, 1.2]); g.ln((2.2, 4.2), (2.2, -4.2), w=1.1); g.ln((4, 2.2), (4, -2.2), w=2.4)
    g.txt(-6.2, 4, "+", 8, ACC)
def s_vdc(g): g.leads(-4.5, 4.5); g.circ(0, 0, 4.5); g.txt(-2, 0.2, "+", 7, ACC); g.txt(2, 0.2, "−", 7, ACC)
def s_vac(g):
    g.leads(-4.5, 4.5); g.circ(0, 0, 4.5)
    g.bez((-2.8, 0), (-2, 2.4), (-0.8, 2.4), (0, 0), (0.8, -2.4), (2, -2.4), (2.8, 0), col=ACC, w=0.9)
def s_masse(g):
    g.ln((0, 6), (0, -0.5)); g.ln((-4.5, -0.5), (4.5, -0.5)); g.ln((-3, -2.2), (3, -2.2)); g.ln((-1.4, -3.9), (1.4, -3.9))
def s_chassis(g):
    g.ln((0, 6), (0, -0.5)); g.ln((-4.5, -0.5), (4.5, -0.5))
    for x in (-4.5, -1.5, 1.5, 4.5): g.ln((x, -0.5), (x - 2, -3.5))
def s_inter(g):
    g.ln((-12, 0), (-4.5, 0)); g.ln((4.5, 0), (12, 0)); g.circ(-4.5, 0, 0.6, fill=True); g.circ(4.5, 0, 0.6, fill=True)
    g.ln((-4.5, 0), (4, 3.8))
def s_bp(g):
    g.ln((-12, 0), (-4.5, 0)); g.ln((4.5, 0), (12, 0)); g.circ(-4.5, 0, 0.6, fill=True); g.circ(4.5, 0, 0.6, fill=True)
    g.ln((-5, 2.4), (5, 2.4)); g.ln((0, 2.4), (0, 5.8)); g.ln((-1.8, 5.8), (1.8, 5.8))
def s_inv(g):
    g.ln((-12, 0), (-4.5, 0)); g.circ(-4.5, 0, 0.6, fill=True); g.circ(4.5, 3.4, 0.6, fill=True); g.circ(4.5, -3.4, 0.6, fill=True)
    g.ln((4.5, 3.4), (12, 3.4)); g.ln((4.5, -3.4), (12, -3.4)); g.ln((-4.5, 0), (4, 3))
def s_relais(g):
    g.rect(-11, -3, 5, 6); g.ln((-8.5, 3), (-8.5, 6.5)); g.ln((-8.5, -3), (-8.5, -6.5))
    g.ln((-6, 0), (2.4, 0), col=ACC, w=0.8, dash=[1.4, 1.0])
    g.circ(0, -3.4, 0.6, fill=True); g.circ(8, -3.4, 0.6, fill=True); g.ln((0, -3.4), (7.4, 0.6))
    g.ln((0, -3.4), (0, -6.5)); g.ln((8, -3.4), (8, -6.5))
def s_hp(g):
    g.rect(-3.6, -2, 2.4, 4); g.poly([(-1.2, 2), (2.8, 5.5), (2.8, -5.5), (-1.2, -2)], fill=False)
    g.ln((-12, 1), (-3.6, 1)); g.ln((-12, -1), (-3.6, -1))
def s_micro(g): g.circ(0, 0, 4); g.ln((-4, 4), (-4, -4), w=1.4); g.ln((-12, 0), (-4, 0)); g.ln((4, 0), (12, 0))
def s_ecout(g):
    g.arc(-3.5, -4, 4.5, 4, 90, 180); g.ln((0.5, 4), (0.5, -4)); g.ln((-12, 0), (-3.5, 0))
def s_ant(g): g.ln((0, -6.5), (0, 1.5)); g.ln((0, 1.5), (-4, 6.5), (4, 6.5), (0, 1.5))
def s_coax(g):
    g.circ(0, 0, 3.2); g.circ(0, 0, 0.6, fill=True); g.ln((-12, 0), (0, 0))
    g.ln((0, -3.2), (0, -5)); g.ln((-2.2, -5), (2.2, -5)); g.ln((-1.2, -6), (1.2, -6))
def s_lampe(g): g.leads(-4, 4); g.circ(0, 0, 4); d = 4 / math.sqrt(2); g.ln((-d, -d), (d, d)); g.ln((-d, d), (d, -d))
def s_moteur(g): g.leads(-4.5, 4.5); g.circ(0, 0, 4.5); g.txt(0, 0.1, "M", 8, ACC)
def s_volt(g): g.leads(-4.5, 4.5); g.circ(0, 0, 4.5); g.txt(0, 0.1, "V", 8, ACC)
def s_amp(g): g.leads(-4.5, 4.5); g.circ(0, 0, 4.5); g.txt(0, 0.1, "A", 8, ACC)
def s_croise(g): g.ln((-10, 0), (10, 0)); g.ln((0, -6), (0, 6))
def s_relie(g): s_croise(g); g.circ(0, 0, 1.0, fill=True)
def s_and(g): gate_and(g)
def s_nand(g): gate_and(g, bubble=True)
def s_or(g): gate_or(g)
def s_nor(g): gate_or(g, bubble=True)
def s_xor(g): gate_or(g, xor=True)
def s_not(g):
    g.poly([(-4, 4), (-4, -4), (3.5, 0)], fill=False); g.circ(4.4, 0, 0.9)
    g.ln((-12, 0), (-4, 0)); g.ln((5.3, 0), (12, 0))
def s_and_iec(g):
    g.rect(-4, -5, 8, 10); g.txt(0, 2.4, "&", 7.5, ACC)
    g.ln((-12, 2), (-4, 2)); g.ln((-12, -2), (-4, -2)); g.ln((4, 0), (12, 0))


# (fonction, repère, {langue: (nom, détail)})
NOMS = {
    "Résistances, condensateurs, bobines": [
        (s_r_iec, "R", {"fr": ("Résistance", "norme européenne IEC"), "en": ("Resistor", "IEC (European) symbol")}),
        (s_r_us, "R", {"fr": ("Résistance", "norme américaine"), "en": ("Resistor", "US (ANSI) symbol")}),
        (s_rvar, "R", {"fr": ("Résistance variable", "ajustable par réglage"), "en": ("Variable resistor", "adjustable")}),
        (s_pot, "RV", {"fr": ("Potentiomètre", "trois pattes, curseur"), "en": ("Potentiometer", "three pins, wiper")}),
        (s_ctn, "TH", {"fr": ("Thermistance (CTN)", "varie avec la température"), "en": ("Thermistor (NTC)", "changes with temperature")}),
        (s_ldr, "LDR", {"fr": ("Photorésistance", "varie avec la lumière"), "en": ("Light-dependent resistor", "changes with light")}),
        (s_fuse, "F", {"fr": ("Fusible", "coupe en cas de surintensité"), "en": ("Fuse", "opens on overcurrent")}),
        (s_c, "C", {"fr": ("Condensateur", "non polarisé"), "en": ("Capacitor", "non-polarized")}),
        (s_cpol, "C", {"fr": ("Condensateur polarisé", "chimique : respecter le +"), "en": ("Polarized capacitor", "electrolytic: mind the +")}),
        (s_cvar, "C", {"fr": ("Condensateur variable", "accord d'un récepteur"), "en": ("Variable capacitor", "receiver tuning")}),
        (s_l, "L", {"fr": ("Bobine (self)", "inductance"), "en": ("Inductor (coil)", "inductance")}),
        (s_lfer, "L", {"fr": ("Bobine à noyau", "ferrite ou fer"), "en": ("Cored inductor", "ferrite or iron core")}),
        (s_lvar, "L", {"fr": ("Bobine variable", "noyau réglable"), "en": ("Variable inductor", "adjustable core")}),
        (s_transfo, "T", {"fr": ("Transformateur", "deux enroulements, noyau"), "en": ("Transformer", "two windings, core")}),
        (s_quartz, "Y", {"fr": ("Quartz", "fixe une fréquence"), "en": ("Crystal", "sets a frequency")}),
    ],
    "Diodes": [
        (s_d, "D", {"fr": ("Diode", "passe dans le sens de la flèche"), "en": ("Diode", "conducts along the arrow")}),
        (s_zener, "D", {"fr": ("Diode Zener", "fixe une tension"), "en": ("Zener diode", "sets a voltage")}),
        (s_schottky, "D", {"fr": ("Diode Schottky", "faible chute de tension"), "en": ("Schottky diode", "low voltage drop")}),
        (s_led, "D", {"fr": ("LED", "diode électroluminescente"), "en": ("LED", "light-emitting diode")}),
        (s_photod, "D", {"fr": ("Photodiode", "sensible à la lumière"), "en": ("Photodiode", "light-sensitive")}),
        (s_varicap, "D", {"fr": ("Diode varicap", "capacité réglée par tension"), "en": ("Varactor diode", "voltage-tuned capacitance")}),
        (s_bridge, "BR", {"fr": ("Pont de diodes", "alternatif vers continu"), "en": ("Bridge rectifier", "AC to DC")}),
        (s_thyr, "SCR", {"fr": ("Thyristor", "diode commandée"), "en": ("Thyristor (SCR)", "controlled diode")}),
        (s_triac, "TR", {"fr": ("Triac", "thyristor dans les deux sens"), "en": ("Triac", "bidirectional thyristor")}),
    ],
    "Transistors et circuits intégrés": [
        (s_npn, "Q", {"fr": ("Transistor NPN", "bipolaire, flèche sortante"), "en": ("NPN transistor", "bipolar, arrow out")}),
        (s_pnp, "Q", {"fr": ("Transistor PNP", "bipolaire, flèche entrante"), "en": ("PNP transistor", "bipolar, arrow in")}),
        (s_nmos, "Q", {"fr": ("MOSFET canal N", "à enrichissement"), "en": ("N-channel MOSFET", "enhancement mode")}),
        (s_pmos, "Q", {"fr": ("MOSFET canal P", "à enrichissement"), "en": ("P-channel MOSFET", "enhancement mode")}),
        (s_njfet, "Q", {"fr": ("JFET canal N", "ex. J310 (fiche DIY12)"), "en": ("N-channel JFET", "e.g. J310 (sheet DIY12)")}),
        (s_pjfet, "Q", {"fr": ("JFET canal P", "flèche vers l'extérieur"), "en": ("P-channel JFET", "arrow pointing out")}),
        (s_aop, "U", {"fr": ("Ampli opérationnel", "entrées − et +"), "en": ("Operational amplifier", "− and + inputs")}),
        (s_regul, "U", {"fr": ("Régulateur de tension", "E entrée, M masse, S sortie"), "en": ("Voltage regulator", "I in, G ground, O out")}),
        (s_ci, "U", {"fr": ("Circuit intégré", "encoche : repère de la patte 1"), "en": ("Integrated circuit", "notch marks pin 1")}),
        (s_opto, "U", {"fr": ("Optocoupleur", "LED et phototransistor isolés"), "en": ("Optocoupler", "isolated LED and phototransistor")}),
    ],
    "Sources, masses, interrupteurs, fils": [
        (s_pile, "BT", {"fr": ("Pile (un élément)", "trait long : le +"), "en": ("Cell", "long plate is +")}),
        (s_batt, "BT", {"fr": ("Batterie", "plusieurs éléments en série"), "en": ("Battery", "several cells in series")}),
        (s_vdc, "V", {"fr": ("Source continue", "tension fixe"), "en": ("DC source", "fixed voltage")}),
        (s_vac, "V", {"fr": ("Source alternative", "générateur, secteur"), "en": ("AC source", "generator, mains")}),
        (s_masse, "GND", {"fr": ("Masse, terre", "le 0 V commun"), "en": ("Ground, earth", "common 0 V")}),
        (s_chassis, "GND", {"fr": ("Masse châssis", "reliée au boîtier"), "en": ("Chassis ground", "tied to the case")}),
        (s_inter, "S", {"fr": ("Interrupteur", "ouvert sur le dessin"), "en": ("Switch", "drawn open")}),
        (s_bp, "S", {"fr": ("Bouton-poussoir", "ferme tant qu'on appuie"), "en": ("Push button", "closed while pressed")}),
        (s_inv, "S", {"fr": ("Inverseur", "un commun, deux contacts"), "en": ("Changeover switch", "one common, two contacts")}),
        (s_relais, "K", {"fr": ("Relais", "bobine et contact"), "en": ("Relay", "coil and contact")}),
        (s_croise, "", {"fr": ("Fils croisés", "sans contact"), "en": ("Crossing wires", "not connected")}),
        (s_relie, "", {"fr": ("Fils reliés", "le point marque la soudure"), "en": ("Joined wires", "the dot marks the joint")}),
    ],
    "Son, antenne, mesure": [
        (s_hp, "LS", {"fr": ("Haut-parleur", ""), "en": ("Loudspeaker", "")}),
        (s_micro, "MK", {"fr": ("Microphone", ""), "en": ("Microphone", "")}),
        (s_ecout, "", {"fr": ("Écouteur", "casque, oreillette"), "en": ("Earphone", "headphone, earpiece")}),
        (s_ant, "ANT", {"fr": ("Antenne", ""), "en": ("Antenna", "")}),
        (s_coax, "J", {"fr": ("Prise coaxiale", "âme et blindage"), "en": ("Coaxial connector", "core and shield")}),
        (s_lampe, "LP", {"fr": ("Lampe", "ampoule, voyant"), "en": ("Lamp", "bulb, indicator")}),
        (s_moteur, "M", {"fr": ("Moteur", ""), "en": ("Motor", "")}),
        (s_volt, "", {"fr": ("Voltmètre", "en parallèle"), "en": ("Voltmeter", "in parallel")}),
        (s_amp, "", {"fr": ("Ampèremètre", "en série"), "en": ("Ammeter", "in series")}),
    ],
    "Portes logiques": [
        (s_and, "U", {"fr": ("Porte ET (AND)", "1 si toutes les entrées à 1"), "en": ("AND gate", "1 if all inputs are 1")}),
        (s_nand, "U", {"fr": ("Porte NON-ET (NAND)", "ET inversé"), "en": ("NAND gate", "inverted AND")}),
        (s_or, "U", {"fr": ("Porte OU (OR)", "1 si une entrée à 1"), "en": ("OR gate", "1 if any input is 1")}),
        (s_nor, "U", {"fr": ("Porte NON-OU (NOR)", "OU inversé"), "en": ("NOR gate", "inverted OR")}),
        (s_xor, "U", {"fr": ("OU exclusif (XOR)", "1 si les entrées diffèrent"), "en": ("XOR gate", "1 if inputs differ")}),
        (s_not, "U", {"fr": ("Inverseur (NOT)", "le rond marque l'inversion"), "en": ("Inverter (NOT)", "the bubble means inverted")}),
        (s_and_iec, "U", {"fr": ("Porte ET, norme IEC", "aussi ≥1 OU, =1 XOR, 1 NON"), "en": ("AND gate, IEC symbol", "also ≥1 OR, =1 XOR, 1 NOT")}),
    ],
}
GROUP_EN = {"Résistances, condensateurs, bobines": "Resistors, capacitors, inductors", "Diodes": "Diodes",
            "Transistors et circuits intégrés": "Transistors and integrated circuits", "Sources, masses, interrupteurs, fils": "Sources, grounds, switches, wires", "Son, antenne, mesure": "Sound, antenna, measuring", "Portes logiques": "Logic gates"}


class SymGrid(Flowable):
    COLS = 5; CH = 23.5 * mm

    def __init__(self, items):
        super().__init__(); self.items = items
        self.rows = (len(items) + self.COLS - 1) // self.COLS

    def wrap(self, aw, ah):
        self.cw = aw / self.COLS; return aw, self.rows * self.CH

    def draw(self):
        c = self.canv; cw, chh = self.cw, self.CH; col = chap_color(BUILD.get("ch", 11))
        for i, (fn, rep, names) in enumerate(self.items):
            r, k = divmod(i, self.COLS); x = k * cw; y = (self.rows - 1 - r) * chh
            c.setFillColor(colors.HexColor("#F6F8FB")); c.setStrokeColor(colors.HexColor("#D5DEE8")); c.setLineWidth(0.5)
            c.roundRect(x + 0.6 * mm, y + 0.6 * mm, cw - 1.2 * mm, chh - 1.2 * mm, 1.6 * mm, stroke=1, fill=1)
            fn(G(c, x + cw / 2, y + chh - 8.4 * mm))
            if rep:
                c.setFillColor(col); c.setFont("DVM-B", 6.2); c.drawString(x + 2 * mm, y + chh - 4 * mm, rep)
            nm, det = names[LG]
            c.setFillColor(INK); c.setFont("DV-B", 6.9); c.drawCentredString(x + cw / 2, y + 6.0 * mm, nm)
            if det:
                c.setFillColor(GRY); c.setFont("DV", 5.6); c.drawCentredString(x + cw / 2, y + 2.8 * mm, det)


def story():
    s = []
    s += Fiche("41bis", 11, "41 bis", "Symboles électroniques : lire un schéma",
               "Les symboles des composants du guide, avec leur repère sur les schémas",
               "symboles IEC 60617, variantes US")
    s += [Note("En bref.",
               "Un schéma dessine les composants par des <b>symboles</b> reliés par des traits (les fils). Chaque composant porte un <b>repère</b> : une ou deux lettres (en couleur en haut à gauche des cases) suivies d'un numéro, par exemple R1, C3, Q2. "
               "Deux normes se croisent : l'<b>IEC</b> (Europe, résistance en rectangle) et l'<b>ANSI</b> (États-Unis, résistance en zigzag, portes logiques arrondies). Les schémas trouvés en ligne mélangent souvent les deux : les deux formes sont données ici quand elles diffèrent.")]
    for grp, items in NOMS.items():
        s += [CondPageBreak(32 * mm), H(grp if LG == "fr" else GROUP_EN[grp]), SymGrid(items), Sp(2)]
    s += [Note("Pour lire un schéma.",
               "Deux fils qui se croisent ne sont reliés que s'il y a un <b>point</b>. Les flèches des diodes et des transistors montrent le sens conventionnel du courant (du + vers le −). "
               "Le <b>+</b> d'une alimentation est souvent en haut du dessin et la masse en bas. Les valeurs s'écrivent à côté du repère, souvent avec la lettre à la place de la virgule : 4k7 = 4,7 kΩ, 2R2 = 2,2 Ω, 100n = 100 nF (fiches 42 et 43). "
               "Les brochages réels (ordre des pattes d'un transistor, d'un régulateur) ne se lisent pas sur le symbole : vérifie la fiche technique du composant (fiche 45).")]
    return s
