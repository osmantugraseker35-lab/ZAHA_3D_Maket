"""FNSS ZAHA zirhli amfibi hucum araci - 1:72 basilabilir maket.
Olculer (FNSS teknik ozellikler): boy 8.3 m, en 3.3 m, toplam yukseklik 3.8 m.
Ic oranlar (guverte yuksekligi, palet, teker, kule) FNSS fotograflarindan oranlama.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import os, sys
import numpy as np
from manifold3d import Manifold, CrossSection
from ortak import *

L, HW, DECK, TEPE = 115.3, 22.9, 36.8, 52.8
ZU = 15.0                  # ust govde tabani (palet ustu)
TW = 14.4                  # alt tekne yari genisligi
TY0, TY1 = 14.5, HW - 0.5  # palet ic / dis yuzu

# ------------------------------------------------------------ PALET (+Y kurulur, -Y aynalanir)
YOL = [(29.0 + 10.6 * k, 6.0) for k in range(6)]
DISLI, AVARE = (13.5, 8.2), (97.0, 7.8)


def daire(x, z, r, n=64):
    return CrossSection.circle(r, n).translate([x, z])


dis_hat = CrossSection.batch_hull([daire(x, z, 6.0) for x, z in YOL] + [daire(*DISLI, 6.6), daire(*AVARE, 6.2)])
ic_hat = dis_hat.offset(-1.4, JT)
tekerler = CrossSection()
for x, z in YOL:
    tekerler += daire(x, z, 4.7)
tekerler += daire(*DISLI, 4.9) + daire(*AVARE, 4.6)
rulolar = daire(34.3, 11.2, 1.7) + daire(55.5, 11.1, 1.7) + daire(76.7, 10.9, 1.7)
bosluk = ic_hat - tekerler - rulolar

palet = c_xz(dis_hat, TY0, TY1) - c_xz(bosluk, TY1 - 2.5, TY1 + 1)
# teker yuzu halkalari, disli gobegi
halka = CrossSection()
for x, z in YOL + [AVARE]:
    halka += daire(x, z, 2.9) - daire(x, z, 2.1)
for x, z in YOL + [AVARE]:
    for a in np.arange(8) * np.pi / 4:
        halka += daire(x + 1.3 * np.cos(a), z + 1.3 * np.sin(a), 0.35, 24)
for a in np.arange(14) * np.pi / 7:
    halka += daire(DISLI[0] + 4.0 * np.cos(a), DISLI[1] + 4.0 * np.sin(a), 0.45, 24)
for a in np.arange(6) * np.pi / 3:
    halka += daire(DISLI[0] + 2.6 * np.cos(a), DISLI[1] + 2.6 * np.sin(a), 0.6, 16)
palet -= c_xz(halka, TY1 - 0.6, TY1 + 1)
# bakla centikleri
pts = np.array(dis_hat.to_polygons()[0])
kenar = np.roll(pts, -1, axis=0) - pts
boy = np.linalg.norm(kenar, axis=1)
kum = np.concatenate([[0], np.cumsum(boy)])
n = int(kum[-1] // 2.3)
centik = CrossSection()
for s in np.arange(n) * kum[-1] / n:
    i = min(int(np.searchsorted(kum, s, side="right")) - 1, len(pts) - 1)
    p = pts[i] + kenar[i] * ((s - kum[i]) / max(boy[i], 1e-9))
    aci = np.degrees(np.arctan2(kenar[i][1], kenar[i][0]))
    centik += CrossSection.square([0.9, 1.2], True).rotate(aci).translate([float(p[0]), float(p[1])])
palet -= c_xz(centik, TY0 - 1, TY1 + 1)

palet -= c_xz(dis_hat - dis_hat.offset(-0.3, JT), (TY0 + TY1) / 2 - 0.3, (TY0 + TY1) / 2 + 0.3)   # pabuc orta olugu
dis = CrossSection()
for a in np.arange(18) * np.pi / 9:                                        # cer dislisi disleri
    dis += CrossSection.square([1.0, 0.6], True).translate([5.1, 0]).rotate(float(np.degrees(a))).translate(list(DISLI))
palet -= c_xz(dis, TY1 - 0.6, TY1 + 1)
for x, z in YOL[1:]:                                                       # salincak kollari
    palet += c_xz(stroke([(x, z), (x - 6.4, z + 0.8)], 1.2), TY1 - 2.6, TY1 - 1.2)
lastik = CrossSection()
for x, z in YOL:
    lastik += daire(x, z, 4.7) - daire(x, z, 3.6)
jant = tekerler + rulolar - lastik
p_lastik = palet ^ c_xz(lastik, TY1 - 2.5, TY1 + 1)
p_jant = palet ^ c_xz(jant, TY1 - 2.5, TY1 + 1)
p_bant = palet ^ c_xz(dis_hat - ic_hat, TY0 - 1, TY1 + 1) - p_lastik - p_jant
p_koyu = palet - p_lastik - p_jant - p_bant

J = []
D_PAL, K_PAL = d_sect(2.5, 1.7), r_sect(6.0, 4.2)
paletler, palet_renk = {}, {}
for ad, s in (("palet_sol", 1), ("palet_sag", -1)):
    ayna = (lambda m: m) if s > 0 else (lambda m: m.mirror([0, 1, 0]))
    g = [yan_gecme(f"{ad}: arka D pim", ad, "alt_govde", D_PAL, 30.0, 9.5, TW, s),
         yan_gecme(f"{ad}: on kose pim", ad, "alt_govde", K_PAL, 78.0, 9.5, TW, s)]
    J += g
    pim = union(j.pin for j in g)
    paletler[ad] = ayna(palet) + pim
    palet_renk[ad] = {"palet": ayna(p_bant), "lastik": ayna(p_lastik), "yesil": ayna(p_jant), "koyu": ayna(p_koyu) + pim}

# ------------------------------------------------------------ ALT TEKNE
PLAN = [[0, -HW], [103, -HW], [L, -19], [L, 19], [103, HW], [0, HW]]
plan = xy(PLAN, -5, 90)
alt = xz([[10, ZU], [10, 8], [14, 4], [96, 4], [103, ZU]], -TW, TW) ^ plan
aci = float(np.degrees(np.arctan2(7.0, 11.0)))
for y in (-9.0, 9.0):
    h = cylx(-0.3, 0.5, 0, 0, 1.3, 32)                                   # egik yuzde yuva
    alt -= h.rotate([0, aci, 0]).translate([99.5, y, 9.5])
for y in np.arange(-12.0, 13.0, 3.0):
    alt -= cylx(-0.35, 0.3, 0, 0, 0.45, 16).rotate([0, aci, 0]).translate([101.7, float(y), 13.0])
D_GOV, K_GOV = d_sect(3.0, 1.8).rotate(90), r_sect(5.0, 8.0)

# ------------------------------------------------------------ UST GOVDE
# burun: ustte one cikan far bandi, altinda geri cekik panel, onun altinda one katlanan dalga plakasi.
# Yanlarda on alt kose 45 derece kesik; hicbir yuzey 45 dereceden fazla sarkmaz.
BANT_XZ = [[110.2, 28.2], [L, 33.3], [L, 35.8], [114.3, DECK], [0, DECK]]
govde = xz([[0, ZU], [97, ZU]] + BANT_XZ, -HW, HW)
govde += xz([[90, ZU], [103, ZU], [110.2, 22.2], [110.2, 28.3], [90, 28.3]], -19, 19)
dalga = xz([[101, ZU], [103, ZU], [112.6, 24.6], [112.6, 25.8], [110.0, 25.8], [101, 17.0]], -19, 19)
govde += dalga ^ c_yz(cs([(-13, ZU), (13, ZU), (17.5, 25.8), (-17.5, 25.8)]), 90, 120)
govde = govde ^ plan

# guverte: ustten cekilen fotograftan oranlanan yerlesim
detay = []


def kutu(x0, x1, y0, y1, h=0.9):
    return box(x0, x1, y0, y1, DECK - 0.05, DECK + h)


def kapak_y(x, y, r, h=1.2):
    """Yuvarlak kapak: cevre kanali, mentese ve kol."""
    k = cylz(x, y, DECK - 0.05, DECK + h, r, r - 0.3, 72)
    k -= cylz(x, y, DECK + h - 0.4, DECK + h + 1, r - 0.8, seg=72) - cylz(x, y, DECK, DECK + h + 1, r - 1.3, seg=72)
    for dy in (-1.4, 0.8):
        k += kutu(x - r - 0.6, x - r + 0.8, y + dy, y + dy + 0.6, h - 0.1)
    k += kutu(x + r - 2.6, x + r - 2.1, y - 1.0, y + 1.0, h + 0.5)
    return k


# arka dort kapak: mentese takozlari ve kol
for x in (19.8, 34.6):
    for y in (-6.0, 6.0):
        plaka = CrossSection.square([9.0, 9.6], True).offset(-1.2, JT).offset(1.2, JoinType.Round, 2.0, 32)
        detay.append(plaka.extrude(0.95).translate([x, y, DECK - 0.05]))
        for dy in (-2.8, 1.8):
            detay.append(kutu(x + 3.6, x + 5.6, y + dy, y + dy + 1.0, 1.7))
        detay.append(kutu(x - 2.8, x - 1.0, y - 1.8, y + 1.8, 1.5))
        detay.append(kutu(x - 2.2, x - 1.7, y - 0.9, y + 0.9, 2.1))
detay.append(kutu(9.0, 44.0, -0.35, 0.35, 0.6))                            # orta sirt cizgisi
detay.append(kapak_y(102.0, 14.0, 4.6, 1.4))                               # on taraftaki yuvarlak kapaklar
detay.append(kapak_y(91.0, 15.0, 4.6, 1.6))
detay.append(kapak_y(81.7, -15.2, 4.8, 1.5))
for p in ([(84.4, 13.0), (87.5, 9.6)], [(87.5, 9.6), (94.5, 9.6)], [(94.5, 9.6), (97.3, 12.6)]):
    detay.append(stroke(p, 0.55).extrude(1.45).translate([0, 0, DECK - 0.05]))
# on sagdaki egik sandik
detay.append(hull(box(105.0, 106.0, -18.0, -9.0, DECK - 0.05, DECK + 1.0), box(94.0, 98.0, -18.0, -9.0, DECK - 0.05, DECK + 3.0)))
# orta on panel, surucu gorus bloklari
detay.append(kutu(80.5, 105.0, -5.0, 7.0, 0.9) - box(91.5, 92.0, -6, 8, DECK + 0.5, DECK + 3)
             - box(80, 106, 0.8, 1.3, DECK + 0.5, DECK + 3))
for y in (-3.0, 3.6):
    detay.append(hull(box(101.0, 102.6, y - 1.4, y + 1.4, DECK, DECK + 2.0), box(99.4, 101.0, y - 1.4, y + 1.4, DECK, DECK + 1.2)))
izg = kutu(73.5, 80.0, -7.0, 3.5, 3.0)                                     # izgarali kutu
for y in np.arange(-6.2, 2.8, 1.1):
    izg -= box(74.3, 79.2, y, y + 0.5, DECK + 2.6, DECK + 4)
detay.append(izg)
for x0, x1, y0, y1 in ((31.0, 46.5, -20.4, -14.6), (39.0, 55.5, 14.6, 20.4)):   # iki fanli kutular
    f = kutu(x0, x1, y0, y1, 2.4)
    for x in (x0 + (x1 - x0) * 0.27, x0 + (x1 - x0) * 0.73):
        ym = (y0 + y1) / 2
        oluk = cylz(x, ym, DECK + 1.9, DECK + 4, 2.45) - cylz(x, ym, DECK, DECK + 5, 0.9)
        oluk -= box(x - 0.25, x + 0.25, ym - 2.5, ym + 2.5, DECK, DECK + 5) + box(x - 2.7, x + 2.7, ym - 0.25, ym + 0.25, DECK, DECK + 5)
        f -= oluk
    detay.append(f)


def enine(y0, y1, x, z, rr):
    return cylx(y0, y1, 0, 0, rr).rotate([0, 0, 90]).translate([x, 0, z])


# enine susturucu ve borusu
detay.append(enine(10.0, 20.3, 76.0, DECK + 2.6, 3.0) + kutu(73.9, 78.1, 10.0, 20.3, 2.2))
for y in (11.8, 15.3, 18.8):
    detay.append(enine(y, y + 0.5, 76.0, DECK + 2.6, 3.3) + kutu(73.6, 78.4, y, y + 0.5, 2.4))
detay.append(enine(3.0, 10.5, 76.0, DECK + 1.9, 1.3) + kutu(75.0, 77.0, 3.0, 10.5, 1.9))
# boyuna silindir (kulenin gerisinde, solda)
detay.append(cylx(45.0, 57.0, 11.5, DECK + 2.3, 2.45) + kutu(45.5, 56.5, 9.8, 13.2, 1.9))
detay.append(cylx(43.0, 45.2, 11.5, DECK + 2.3, 1.2) + kutu(43.0, 45.2, 10.6, 12.4, 1.9))
for x in (47.5, 54.0):
    detay.append(cylx(x, x + 0.5, 11.5, DECK + 2.3, 2.6) + kutu(x, x + 0.5, 9.6, 13.4, 2.0))
detay.append(kutu(64.8, 65.5, 4.0, 17.0, 0.6) + kutu(63.8, 66.6, 17.0, 20.0, 0.6))     # kurek ve sapi
for x, y in ((28.3, -14.3), (28.3, 13.0), (18.6, 18.5), (63.0, 1.5), (68.9, 18.4)):
    detay.append(cylz(x, y, DECK - 0.05, DECK + 1.3, 1.9, 1.7) + cylz(x, y, DECK + 1.2, DECK + 2.0, 1.0))
for x0, y in ((27.0, 19.2), (17.0, -19.2)):                                 # sis havani tupleri
    for x in x0 + 2.7 * np.arange(4):
        detay.append(cylz(x, y, DECK - 0.05, DECK + 3.2, 0.95) - cylz(x, y, DECK + 2.4, DECK + 4, 0.5, seg=32))
    detay.append(kutu(x0 - 1.0, x0 + 9.1, y - 1.2, y + 1.2, 0.8))
# arka kenar: boru, braketler, sandik
detay.append(kutu(5.8, 6.5, -18.0, 12.0, 0.8))
for y in (-16.0, -11.0, -6.0, 0.0, 6.0):
    detay.append(kutu(5.3, 7.0, y, y + 0.6, 1.3))
detay.append(kutu(1.0, 4.4, -2.5, 2.5, 2.0) - box(2.5, 2.9, -3, 3, DECK + 1.6, DECK + 3))
for y in (-19.0, -12.0, 12.0):
    detay.append(kutu(1.5, 4.5, y - 1.5, y + 1.5, 1.8) - box(2.1, 3.9, y - 3, y + 3, DECK - 0.1, DECK + 1.1))
for y in np.arange(-16.0, 17.0, 2.7):                                      # burun kenari civatalari
    detay.append(cylz(106.8, y, DECK - 0.05, DECK + 0.4, 0.4, seg=24))
for y in (-13.0, 13.0):                                                    # ceki mapalari
    detay.append(box(106.0, 107.6, y - 1.0, y + 1.0, DECK - 0.05, DECK + 1.9) - cylx(100, 112, y, DECK + 0.9, 0.5))
govde += union(detay)

# yan zirh panelleri: guverteden yukari tasan ayri levhalar, arkalarinda yarik
EK = (22.0, 36.0, 50.0, 64.0, 78.0)      # panel ayrimlari
PUST, PK = DECK + 2.6, 1.3               # panel ust kenari ve kalinligi
oyuk = []
for s in (1, -1):
    y = lambda a, b: (s * a, s * b)
    govde += xz([[0, DECK - 0.1], [94.6, DECK - 0.1], [92.0, PUST], [0, PUST]], *y(HW - PK, HW))
    oyuk.append(box(1.2, 95.0, *y(HW - PK - 0.9, HW - PK), DECK - 3.0, PUST + 4))
    for x in EK:
        oyuk.append(box(x, x + 0.9, *y(HW - 0.6, HW + 1), 17.0, DECK - 0.7))
        oyuk.append(box(x, x + 0.9, *y(HW - PK - 0.05, HW + 1), DECK - 0.8, PUST + 1))
    # panel alti geride, ust yuzu 45 derece
    oyuk.append(yz([[s * (HW - 0.9), ZU - 1], [s * (HW + 1), ZU - 1], [s * (HW + 1), 18.2], [s * (HW - 0.9), 16.3]], 28.0, 101.0))
    # arka alt panjur yuvasi
    oyuk.append(yz([[s * (HW - 1.8), 16.0], [s * (HW + 1), 16.0], [s * (HW + 1), 25.0], [s * (HW - 1.8), 22.2]], 4.0, 27.0))
    oyuk.append(c_xz(stroke([(94.0, DECK - 1.0), (94.0, 27.0), (101.0, 20.5)], 0.8), *y(HW - SC, HW + 1)))
govde -= union(oyuk)
dilim = []
for s in (1, -1):
    yuva = yz([[s * (HW - 1.9), 15.9], [s * (HW - 0.5), 15.9], [s * (HW - 0.5), 23.6], [s * (HW - 1.9), 22.2]], 4.0, 27.0)
    dilim += [yuva ^ box(float(x), float(x) + 0.6, -30, 30, 0, 40) for x in np.arange(5.2, 26.0, 1.4)]
govde += union(dilim)


def yan_kabarti(x0, x1, z0, z1, s, h=0.5):
    """Yan duvara basik kabartma, alti 45 derece pahli."""
    return hull(box(x0, x1, s * (HW - 0.1), s * HW, z0 - h, z1), box(x0, x1, s * (HW - 0.1), s * (HW + h), z0, z1))


def nokta(x, y, z, s, rr=0.45, h=0.4):
    return cylx(-0.1, h, 0, 0, rr, 24).rotate([0, 0, s * 90]).translate([x, y, z])


# panel civatalari, on dikey tutamak seridi
ek = []
for s in (1, -1):
    for x in EK:
        for dx in (-1.2, 1.9):
            for zb in (24.6, 29.5, 34.0):
                ek.append(nokta(x + dx, s * HW, zb, s))
    for zb in (24.0, 28.0, 32.0, 35.0):
        ek.append(yan_kabarti(95.5, 98.5, zb, zb + 0.6, s, 0.6))
for s in (1, -1):
    ek.append(yan_kabarti(91.0, 92.4, 19.0, DECK + 1.6, s, 0.7))
govde += union(ek)

kirmizi, beyaz, koyu, cam = [], [], [], []


def oy(liste, hacim, ic):
    """Gomme renk bolgesi; ic: parcanin icine dogru birim yon. Renk oyugun dibine verilir."""
    liste.append((hacim, ic))


metin, mw = kalin_yazi("ZAHA", 3.2)
for s in (1, -1):
    ys = (s * (HW - SC), s * (HW + 1))
    t = metin.translate([6.0, 29.6]) if s < 0 else metin.mirror([1, 0]).translate([6.0 + mw, 29.6])
    oy(beyaz, c_xz(t, *ys), (0, -s, 0))

# arka yuz: rampa kapagi, ic kapi, menteseler, kol, basamaklar, ceki halkalari
kapi = rect(-15.5, 17.4, 15.5, 35.0).offset(-2.5, JT).offset(2.5, JoinType.Round, 2.0, 32)   # rampa oluguyla arada 0.5 cidar kalsin
govde -= c_yz(kapi - kapi.offset(-0.6, JT), -1, SC + 0.05)
govde -= c_yz(rect(-6.0, 18.6, 6.0, 31.0) - rect(-5.4, 19.2, 5.4, 30.4), -1, SC + 0.05)


def arka_kabarti(y0, y1, z0, z1, h=0.7):
    return hull(box(-0.01, 0.1, y0, y1, z0 - h, z1), box(-h, 0.1, y0, y1, z0, z1))


ark = []
for y in (-12.5, 10.5):
    ark += [arka_kabarti(y, y + 2.0, 16.6, 17.6), arka_kabarti(y, y + 2.0, 33.0, 34.0)]
ark.append(arka_kabarti(2.4, 4.6, 24.0, 24.7))
for y in (-13.0, 10.0):
    ark.append(arka_kabarti(y, y + 3.0, 16.4, 18.8, 0.9) - box(-2, 0, y + 0.6, y + 2.4, 17.0, 18.2))
for y in (-20.0, 18.0):
    ark.append(arka_kabarti(y, y + 2.0, 20.0, 23.0, 0.9) - cylz(-0.4, y + 1.0, 19, 25, 0.4, seg=24))
for y in (-7.0, 6.4):
    ark.append(arka_kabarti(y, y + 0.6, 22.0, 28.0, 0.5))
govde += union(ark)
for s_ in (1, -1):                                                        # stoplar: cerceve icinde iki lamba
    ys = sorted((s_ * 17.8, s_ * 21.8))
    cer = arka_kabarti(ys[0], ys[1], 30.4, 35.6, 0.6) - box(-2, 1, ys[0] + 0.7, ys[1] - 0.7, 31.1, 34.9)
    govde += cer
    for z0 in (31.4, 33.3):
        oy(kirmizi, box(-1, SC, ys[0] + 1.0, ys[1] - 1.0, z0, z0 + 1.3), (1, 0, 0))

# on: far yuvalari, paneldeki takozlar, dalga plakasi gobegi


def on_kabarti(x, y0, y1, z0, z1, h):
    """One bakan yuze kabartma, alti 45 derece pahli."""
    return hull(box(x - 0.2, x, y0, y1, z0 - h, z1), box(x - 0.2, x + h, y0, y1, z0, z1))


for s in (1, -1):
    govde -= box(L - 0.6, L + 1, s * 9.5, s * 18.0, 33.8, 35.6)
    oy(koyu, box(L - 1.0, L - 0.3, s * 9.5, s * 18.0, 33.8, 35.6), (-1, 0, 0))
    for y in (11.5, 15.0):
        oy(cam, cylx(L - 1.5, L - 0.3, s * y, 34.7, 0.75, 24), (-1, 0, 0))
    govde += on_kabarti(110.2, s * 11.0, s * 12.4, 26.6, 28.4, 1.2)
govde += on_kabarti(110.2, -2.5, 2.5, 26.4, 28.6, 1.8) + on_kabarti(L, -1.2, 1.2, 34.0, 35.4, 0.8)

# ------------------------------------------------------------ ince dis ayrintilar
def civata_z(x, y, z=DECK, r=0.4, h=0.45):
    return cylz(x, y, z - 0.05, z + h, r, seg=16)


def halka_x(x, y, z, r0, r1, h):
    """On/arka yuze basik halka (x ekseninde)."""
    a, b = sorted((x, x + h))
    return cylx(a, b, y, z, r1, 32) - cylx(a - 1, b + 1, y, z, r0, 32)


ince = []
# burun kenari civatalari ve kaldirma mapalari
for s_ in (1, -1):
    for x in np.arange(96.0, 103.0, 3.2):
        ince.append(civata_z(float(x), s_ * (HW - 0.9)))
    mapa = box(99.5, 101.9, s_ * 20.6, s_ * 21.6, DECK - 0.05, DECK + 1.9)
    ince.append(mapa - box(100.2, 101.2, -30, 30, DECK + 0.6, DECK + 1.3))
# surucu ve komutan kapaklari cevresinde periskoplar
periskop, camlar = [], []
for (cx, cy, rr, aci) in ((102.0, 14.0, 4.6, (-60, -20, 20, 60)), (91.0, 15.0, 4.6, (-50, 0, 50, 130, 180)),
                          (81.7, -15.2, 4.8, (-50, 0, 50, 130, 180))):
    for a in aci:
        kutle = hull(box(rr + 0.2, rr + 1.8, -0.9, 0.9, DECK - 0.05, DECK + 1.3),
                     box(rr + 0.2, rr + 1.0, -0.9, 0.9, DECK + 1.2, DECK + 2.1))
        periskop.append(kutle.rotate([0, 0, a]).translate([cx, cy, 0]))
        pencere = box(rr + 1.1, rr + 2.2, -0.55, 0.55, DECK + 0.6, DECK + 2.0).rotate([0, 0, a]).translate([cx, cy, 0])
        camlar.append((pencere, (-np.cos(np.radians(a)), -np.sin(np.radians(a)), 0)))
ince += periskop
# arka kapaklarda tutamak ve civatalar
for x in (19.8, 34.6):
    for y in (-6.0, 6.0):
        for dx, dy in ((-3.6, -3.9), (-3.6, 3.9), (3.0, -3.9), (3.0, 3.9), (0.0, -3.9), (0.0, 3.9)):
            ince.append(civata_z(x + dx, y + dy, DECK + 0.9, 0.35))
        ince.append(box(x + 0.6, x + 1.2, y - 2.0, y + 2.0, DECK + 0.8, DECK + 1.7))
# fan kutulari, izgarali kutu ve susturucu civatalari
for x0, x1, y0, y1 in ((31.0, 46.5, -20.4, -14.6), (39.0, 55.5, 14.6, 20.4), (73.5, 80.0, -7.0, 3.5)):
    top = DECK + (2.4 if x0 < 60 else 3.0)
    for x in (x0 + 0.6, (x0 + x1) / 2, x1 - 0.6):
        for y in (y0 + 0.6, y1 - 0.6):
            ince.append(civata_z(x, y, top, 0.35, 0.4))
ince.append(cylx(57.0, 57.8, 11.5, DECK + 2.3, 1.7, 32) - cylx(57.3, 59, 11.5, DECK + 2.3, 0.9, 24))    # egzoz agzi
# halat kangali ve arka halat
kangal = CrossSection()
for rr in (2.9, 1.7):
    kangal += CrossSection.circle(rr + 0.35, 48) - CrossSection.circle(rr - 0.35, 48)
ince.append(kangal.extrude(0.8).translate([12.0, 7.5, DECK - 0.05]))
ince.append(stroke([(14.9, 7.5), (16.0, 3.0), (13.0, -2.0), (15.0, -8.0), (11.0, -12.0)], 0.7).extrude(0.75).translate([0, 0, DECK - 0.05]))
# yan paneller: ust ve alt kenar civata siralari, on ucgen plaka civatalari, arka tutamak
for s_ in (1, -1):
    for x in np.arange(30.0, 90.0, 2.75):
        ince.append(nokta(float(x), s_ * HW, DECK - 1.9, s_, 0.38))
        ince.append(nokta(float(x), s_ * HW, 23.8, s_, 0.38))
    for t in np.arange(0.0, 1.01, 0.125):
        ince.append(nokta(100.8, s_ * HW, 22.5 + 12.0 * float(t), s_, 0.38))
    for x in np.arange(33.0, 90.0, 5.5):
        ince.append(nokta(float(x), s_ * HW, 19.0, s_, 0.45))
    for x in (33.0, 67.5):                                                  # alt yan baglama halkalari
        ince.append(yan_kabarti(x + 6.0, x + 8.6, 18.6, 20.6, s_, 0.7)
                    - box(x + 6.8, x + 7.8, s_ * (HW + 0.2), s_ * (HW + 2), 19.2, 20.0))
    ince.append(yan_kabarti(21.0, 26.0, 26.0, 26.6, s_, 0.7))
    # far cerceveleri
    cerceve = (box(L - 0.2, L + 0.5, s_ * 8.9, s_ * 18.6, 33.35, 36.0)
               - box(L - 1, L + 2, s_ * 9.5, s_ * 18.0, 33.8, 35.6))
    ince.append(cerceve)
    # dalga plakasi kollari ve ceki halkalari
    ince.append(hull(box(110.0, 110.2, s_ * 7.0, s_ * 8.2, 25.7, 25.8), box(110.0, 111.6, s_ * 7.0, s_ * 8.2, 27.2, 28.3)))
    ince.append(on_kabarti(110.2, s_ * 16.0, s_ * 17.2, 26.4, 28.2, 0.8))
for y in (-7.5, -4.5, 4.5, 7.5):
    ince.append(cylx(110.1, 110.6, y, 27.3, 0.4, 16))
for y in np.arange(-16.5, 17.0, 3.0):
    if abs(y) > 3.0:
        ince.append(cylx(111.9, 112.9, float(y), 25.2, 0.38, 16))
govde += union(ince)
for s_ in (1, -1):                                                        # dalga plakasi yuzunde ceki halkasi yuvasi
    d = cylx(-0.3, 0.5, 0, 0, 1.3, 32).rotate([0, 45, 0])
    govde -= d.translate([106.4, s_ * 10.0, 18.4])
    for t in (0.6, 2.4, 4.2, 6.0, 7.8):                                   # dalga plakasi civatalari (yuva)
        govde -= cylx(-0.35, 0.3, 0, 0, 0.45, 16).rotate([0, 45, 0]).translate([104.0 + t, s_ * 13.2, 16.0 + t])
periler = union(periskop) ^ box(0, 130, -30, 30, DECK + 0.8, DECK + 1.7)
for pencere, ic in camlar:
    oy(cam, pencere ^ periler, ic)

# arka rampa: cerceve olugu, mentese, civata siralari, stop cerceveleri, su jeti cikislari
govde -= c_yz(rect(-17.0, 16.3, 17.0, 36.0) - rect(-16.4, 16.9, 16.4, 35.4), -1, 0.3)
arka = []
for y in (-9.0, -3.0, 3.0, 9.0):
    arka.append(hull(box(-0.01, 0.1, y - 1.6, y + 1.6, 15.0, 17.4), box(-0.9, 0.1, y - 1.6, y + 1.6, 16.0, 17.2)))
for y in np.arange(-14.0, 15.0, 3.5):
    y0, y1 = float(y) - 0.38, float(y) + 0.38                              # olugun dibine degen, alti 45 derece civata
    arka.append(hull(box(-0.01, 0.35, y0, y1, 35.0, 36.08), box(-0.45, 0.35, y0, y1, 35.44, 36.08)))
for s_ in (1, -1):
    for z in np.arange(19.0, 29.0, 3.0):
        arka.append(cylx(-0.45, 0.05, s_ * 17.7, float(z), 0.38, 16))
    arka.append(halka_x(0.05, s_ * 19.2, 19.0, 1.4, 2.3, -0.9))             # su jeti cikisi
    for dz in (-0.85, 0.0, 0.85):
        arka.append(box(-0.45, 0.05, s_ * 19.2 - 1.6, s_ * 19.2 + 1.6, 19.0 + dz - 0.22, 19.0 + dz + 0.22))
govde += union(arka)

oyulan = union(h for h, _ in beyaz + kirmizi + cam + koyu)
govde -= oyulan

# aynalar (on koselerde boru kollu): siyah, STL'de kalir
siyah = []
for s in (1, -1):
    y = lambda a, b: (s * a, s * b)
    siyah.append(box(102.4, 103.6, *y(20.9, 22.1), DECK - 0.05, DECK + 3.0))
    siyah.append(hull(box(102.4, 103.6, *y(20.9, 22.1), DECK + 2.8, DECK + 3.0),
                      box(102.4, 103.6, *y(22.3, 23.5), DECK + 4.2, DECK + 4.4)))
    siyah.append(hull(box(102.4, 103.6, *y(22.3, 23.5), DECK + 4.2, DECK + 4.4),
                      box(102.3, 103.7, *y(21.6, 24.6), DECK + 5.8, DECK + 9.0),
                      box(102.3, 103.7, *y(22.3, 23.9), DECK + 9.0, DECK + 9.8)))
siyah = union(siyah) - govde - oyulan
govde += siyah

# gecmeler: tekne -> ust govde
g = [dik_gecme("ust_govde: arka D pim", "ust_govde", "alt_govde", D_GOV, 25.0, 0, ZU),
     dik_gecme("ust_govde: on kose pim", "ust_govde", "alt_govde", K_GOV, 85.0, 0, ZU)]
J += g
for j in g:
    alt += j.pin
    govde -= j.yuva
for j in J:
    if j.es == "alt_govde" and j.parca.startswith("palet"):
        alt -= j.yuva

# ------------------------------------------------------------ KULE (dis kutle)
KX, KY = 60.0, -11.0
D_KULE = d_sect(3.5, 2.2).rotate(90)
jk = dik_gecme("kule: D pim", "kule", "ust_govde", D_KULE, KX, KY, DECK)
J.append(jk)
govde += jk.pin


def plan_kule(x0, x1, w, c, z):
    y0, y1 = KY - w, KY + w
    return xy([[x0, y0 + c], [x0 + c, y0], [x1 - c, y0], [x1, y0 + c], [x1, y1 - c], [x1 - c, y1], [x0 + c, y1], [x0, y1 - c]], z, z + 0.05)


# kapali, koseli zirh kutusu: dar taban, 45 derece acilan alt, arkaya tasan govde, pahli tavan
KW = 8.2
bel = plan_kule(51.0, 70.0, KW, 2.2, DECK + 4.4)
kule = hull(plan_kule(51.0, 69.0, 6.4, 3.0, DECK), plan_kule(51.0, 69.0, 6.4, 3.0, DECK + 2.6))
kule += hull(plan_kule(51.0, 69.0, 6.4, 3.0, DECK + 2.6), bel)
kule += hull(bel, plan_kule(48.8, 70.0, KW, 2.2, DECK + 6.8), plan_kule(48.8, 70.0, KW, 2.2, DECK + 12.6),
             plan_kule(50.2, 69.0, KW - 1.6, 1.8, TEPE - 0.05))
# on girinti; tavani 45 derece
GIR = [[64.5, DECK + 6.0], [70.0, DECK + 4.6], [73.0, DECK + 4.4], [73.0, DECK + 16.5], [64.5, DECK + 8.0]]
kule -= xz(GIR, KY - 3.8, KY + 3.8)
girinti = xz(GIR, KY - 4.2, KY + 4.2).translate([-0.4, 0, -0.4])

# girintideki optik kutu ve silah
mek = box(63.5, 68.6, KY - 0.2, KY + 3.0, DECK + 4.6, DECK + 9.4)
mek += box(63.5, 68.0, KY - 3.2, KY - 0.8, DECK + 4.6, DECK + 11.2)
mek += cylx(66.0, 72.6, KY - 1.7, DECK + 10.6, 0.65, 24)
mek += xz([[67.0, DECK + 5.0], [68.0, DECK + 5.4], [72.6, DECK + 10.0], [72.6, DECK + 10.6], [67.0, DECK + 10.6]], KY - 2.1, KY - 1.3)
mek += cylx(71.6, 72.7, KY - 1.7, DECK + 10.6, 0.9, 24)                        # namlu agzi
mek += box(68.5, 69.1, KY + 0.2, KY + 2.6, DECK + 8.6, DECK + 9.4)             # mercek siperi


def dikme(x, s, z0, z1, h=0.55):
    """Kule yan yuzunde dikey tutamak, alti 45 derece."""
    y = lambda a: KY + s * a
    return hull(box(x, x + 0.6, y(KW - 0.1), y(KW), z0 - h, z1), box(x, x + 0.6, y(KW - 0.1), y(KW + h), z0, z1))


for s_ in (1, -1):
    for x in (57.0, 64.0):                                                       # yan yuz panel ek yerleri
        kule -= box(x, x + 0.5, KY + s_ * (KW - 0.35), KY + s_ * (KW + 1), DECK + 5.0, DECK + 13.0)
    kule += dikme(53.0, s_, DECK + 7.6, DECK + 11.0) + dikme(66.2, s_, DECK + 7.6, DECK + 11.0)
    for x in (52.3, 56.0, 58.6, 62.6, 65.4):
        for z in (DECK + 6.2, DECK + 12.0):
            kule += cylx(-0.1, 0.4, 0, 0, 0.4, 16).rotate([0, 0, s_ * 90]).translate([x, KY + s_ * KW, z])
    for y in (4.2, 5.6):                                                        # on blok civatalari
        for z in (DECK + 6.0, DECK + 11.4):
            kule += cylx(69.9, 70.4, KY + s_ * y, z, 0.4, 16)
    for x in (52.0, 58.0, 64.0, 67.0):                                          # tavan civatalari
        kule += cylz(float(x), KY + s_ * 5.2, TEPE - 0.05, TEPE + 0.45, 0.4, seg=16)
kapak = cylz(55.0, KY + 2.0, TEPE - 0.05, TEPE + 0.6, 2.2, seg=48) - cylz(55.0, KY + 2.0, TEPE + 0.25, TEPE + 2, 1.6, seg=48)
kule += kapak + box(54.2, 55.8, KY + 1.65, KY + 2.35, TEPE - 0.05, TEPE + 0.6)  # tavan kapagi ve kolu
kule += cylz(62.0, KY - 2.4, TEPE - 0.05, TEPE + 1.6, 0.9, 0.7, 24)             # tavan algilayicisi
kule += mek
kule_cam = kule ^ (cylx(68.2, 69.2, KY + 2.0, DECK + 7.4, 0.8, 24) + cylx(68.2, 69.2, KY + 0.6, DECK + 6.4, 0.55, 24))
kule -= kule_cam
kule -= jk.yuva

# anten (arka, sol)
ant, ant_pin, ant_yuva = anten(6.0, 17.0, DECK, 28.0)
J.append(Joint("anten: kirik koseli pim", "anten", "ust_govde", ant_pin, ant_yuva, (0, 0, 1), 4.0))
govde -= ant_yuva

# ------------------------------------------------------------ parcalar
def boyali(m, katmanlar):
    """Bitmis parcayi renk katmanlarina boler; toplam hacim m'ye esit, kalan yesil."""
    out, kalan = {}, m
    for ad, bolge in katmanlar:
        out[ad] = kalan ^ bolge
        kalan -= out[ad]
    out["yesil"] = kalan
    return out


def dip(liste, m):
    """Oyugun tabani ve yan duvarlari. Duvar yesil kalirsa egik bakista harf inceliyor.
    Duvar boyasi dis yuzeyin 0,02 altinda biter, disarida halka kalmaz."""
    out = []
    for h, ic in liste:
        x, y, z = (float(c) for c in ic)
        yan = ((-y, x, 0), (y, -x, 0), (0, 0, 1), (0, 0, -1))
        duvar = union(h.translate([0.3 * c for c in d]) for d in yan)
        out.append(h.translate([0.3 * x, 0.3 * y, 0.3 * z]) + (duvar ^ m.translate([0.02 * x, 0.02 * y, 0.02 * z])))
    return union(out)


# burun alti, far bandi, panjur yuvasi ve panel araliklari yalniz renk, oyulmaz
BURUN = xz([[97, ZU - 1], [L + 3, ZU - 1], [L + 3, 35.8], [110, 35.8], [109.5, 27.5]], -HW - 1, HW + 1)
boya = [BURUN, siyah]
for s in (1, -1):
    boya.append(box(3.9, 27.1, s * (HW - 2.2), s * (HW - 0.45), 15.9, 25.0))
    boya += [box(x, x + 0.9, s * (HW - 1.0), s * (HW - 0.45), 17.0, DECK - 0.7) for x in EK]
ust_renk = boyali(govde, [("beyaz", dip(beyaz, govde)), ("kirmizi", dip(kirmizi, govde)), ("cam", dip(cam, govde)), ("koyu", dip(koyu, govde) + union(boya))])
kule_renk = boyali(kule, [("cam", dip([(kule_cam, (-1, 0, 0))], kule)), ("koyuyesil", mek + girinti)])

PARCALAR = {
    "alt_govde": (alt, {"yesil": alt - BURUN, "koyu": alt ^ BURUN}),
    "palet_sol": (paletler["palet_sol"], palet_renk["palet_sol"]),
    "palet_sag": (paletler["palet_sag"], palet_renk["palet_sag"]),
    "ust_govde": (govde, ust_renk),
    "kule": (kule, kule_renk),
    "anten": (ant, {"koyu": ant}),
}
SIRA = ["alt_govde", "palet_sol", "palet_sag", "ust_govde", "kule", "anten"]     # montaj sirasi
STL = {"1_alt_govde": (alt, DIK), "2_palet_sol": (PARCALAR["palet_sol"][0], YATIK(1)),
       "3_palet_sag": (PARCALAR["palet_sag"][0], YATIK(-1)), "4_ust_govde": (govde, DIK), "5_kule": (kule, DIK),
       "6_anten": (ant, ANTEN_YAT)}
STL_PARCA = {"1_alt_govde": ["alt_govde"], "2_palet_sol": ["palet_sol"], "3_palet_sag": ["palet_sag"],
             "4_ust_govde": ["ust_govde"], "5_kule": ["kule"], "6_anten": ["anten"]}

# ------------------------------------------------------------ stand
CUKUR, KAL = 1.0, 5.0
levha, kab = stand_levha(-10.0, 126.0, -40.0, 34.0, CUKUR, KAL, "ZAHA")
for s in (1, -1):
    levha -= c_xz(dis_hat.offset(0.25, JT), s * (TY0 - 0.25), s * (TY1 + 0.25))
levha += box(1.5, 5.0, -6, 6, CUKUR - 0.01, ZU - 0.4)          # arka dayama: ters konulursa burna carpar
stand = levha + kab
STL["7_stand"] = (stand, DIK)
STAND_ON = stand

def ters():
    """Yanlis takma denemeleri: (ad, yanlis konumdaki parca, o anda takili parcalar)."""
    def don(m, x, y):
        return m.translate([-x, -y, 0]).rotate([0, 0, 180]).translate([x, y, 0])
    return [("ust govde on-arka ters", don(govde, 55.0, 0), ["alt_govde"]),
            ("sol palet saga", don(paletler["palet_sol"], 54.0, 0), ["alt_govde"]),
            ("sag palet sola", don(paletler["palet_sag"], 54.0, 0), ["alt_govde"]),
            ("kule ters", don(kule, KX, KY), ["ust_govde"]),
            ("anten ters", don(ant, 6.0, 17.0), ["ust_govde"])]


C = [58, 0, 24]
M = {"ad": "zaha", "parcalar": PARCALAR, "stl": STL, "stand_renk": {"stand": levha, "beyaz": kab}, "stand_alt": CUKUR - KAL - 0.02,
     "merkez": C,
     "explode": {"alt_govde": [0, 0, 0], "palet_sol": [0, 30, 0], "palet_sag": [0, -30, 0], "ust_govde": [0, 0, 34],
                 "kule": [0, 0, 56], "anten": [-6, 0, 48]},
     "shots": [["render_34.png", [330, 240, 160], [56, 0, 30], 80, 0, [1600, 1000], 1, 0],
               ["render_yan.png", [58, -600, 33], [58, 0, 33], 0, 136, [1800, 900], 0, 0],
               ["render_on.png", [500, 40, 60], [58, 0, 33], 150, 0, [1400, 1100], 1, 0],
               ["render_arka.png", [-240, -240, 145], [55, 0, 30], 76, 0, [1600, 1000], 1, 0],
               ["render_ust.png", [58, 0, 600], [58, 0, 0], 0, 136, [1600, 800], 0, 0],
               ["render_stand.png", [290, -260, 180], [58, -5, 26], 72, 0, [1600, 1100], 1, 1],
               ["render_detay_on.png", [235, 105, 80], [100, 4, 29], 95, 0, [1600, 1100], 1, 0],
               ["render_detay_ust.png", [150, -110, 150], [68, -4, 40], 80, 0, [1600, 1100], 1, 0]],
     "parcalar_cam": [[330, -330, 290], [58, 0, 38], 60],
     # montaj kesitleri: (parcalar, kesen kutu, z donusu, kaydirma)
     "kesitler": [(["alt_govde", "ust_govde"], box(-20, 130, 0, 60, -5, 36.9), 0, [0, 0, 0]),
                  (["ust_govde", "kule"], box(44, 78, KY, 60, 26, 80), 0, [86, 0, 0]),
                  (["alt_govde", "palet_sol", "palet_sag", "ust_govde"], box(30, 36, -40, 40, -5, 30), 90, [194, 0, 0]),
                  (["ust_govde", "anten"], box(1, 12, 17, 40, 24, 90), 0, [226, 0, 0])],
     "montaj_cam": [[119, -700, 33], [119, 0, 33], 262]}

if __name__ == "__main__":
    yaz(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)), M)
