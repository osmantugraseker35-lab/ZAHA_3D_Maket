[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

![montaj kesitleri](render_montaj.png)

![parçalar](render_parcalar.png)

| ![ön yakın plan](render_detay_on.png) | ![güverte ve kule yakın plan](render_detay_ust.png) |
|---|---|

<a id="english"></a>

# ZAHA – 1:72 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is an unofficial hobby model. It is not connected with FNSS, SSB, the Turkish Armed Forces or any other organisation.
> Dimensions and details were taken from public pages and photos; do not use it as a technical reference.
> It has not been printed or tried yet.

A printable model of the FNSS **ZAHA** armoured amphibious assault vehicle, personnel carrier variant with the ÇAKA turret on top.

## Source for it being in service

The first delivery was announced by the Presidency of Defence Industries on 25 March 2023
([Shephard, 30 Mart 2023](https://www.shephardmedia.com/news/landwarfareintl/fnss-starts-deliveries-of-zaha-marine-assault-vehicle-to-turkish-navy);
[FNSS press release](https://www.fnss.com.tr/tr/medya/basin-bultenleri/zaha-deniz-kuvvetleri-komutanligi-teslimatlari-basladi-)).

## Size (1:72)

| | Real | Model |
|---|---|---|
| Length | 8.3 m | 115.3 mm |
| Width (hull) | 3.3 m | 45.8 mm (49 with mirrors) |
| Height (top of turret) | 3.8 m | 52.8 mm (about 65 with antenna) |

Stand 136 x 74 mm. Length, width and height are from the [FNSS technical specifications](https://www.fnss.com.tr/tr/urunler/zaha-zirhli-amfibi-hucum-araci/zaha-teknik-ozellikler) page.
Deck height, track, wheel, turret and deck layout were scaled from photos.

## Parts

| STL | Part | Print orientation | Colour |
|---|---|---|---|
| `1_alt_govde` | lower hull | underside on the bed | dark green, under the nose dark |
| `2_palet_sol` | left track assembly | outer face on the bed, pins up | track and rubber black, wheel hubs dark green |
| `3_palet_sag` | right track assembly | same | same |
| `4_ust_govde` | upper hull | underside on the bed | dark green; mirror, under the nose, light strip and louvre dark |
| `5_kule` | turret | base on the bed | dark green |
| `6_anten` | antenna | flat face on the bed, lying down | black |
| `7_stand` | stand | underside on the bed | anthracite, lettering white |

## Printing

0.4 mm nozzle, 0.12–0.16 mm layers, 3 walls, 15% infill, supports on only for `2_palet_sol`, `3_palet_sag`, off for all other parts ([BASKI.md](BASKI.md)). For fine details print the outer wall slowly (20–30 mm/s).
Most details are 0.4 mm and up (louvres, grille bars and handles about 0.45–0.55 mm). Some edges and tips are thinner and may not print in places.
On the outer face of the tracks there are bridges of at most 7 mm between the wheels.
`renksiz_STL` is for single-colour printing. Lettering and rear lights are recessed 0.35 mm and the headlights sit in sockets; all can be painted by hand. The coloured version is in `renkli_OBJ` and `renkli_GLB`.

## Joints

Clearance is 0.13 mm on each side, mouths are chamfered.

| Joint | Pin | Insertion | Thinnest wall |
|---|---|---|---|
| Left and right track – lower hull | D at the back, rectangle at the front | 4.5 mm | 2.9 mm |
| Upper hull – lower hull | D at the back, rectangle at the front | 4.5 mm | 5 mm and up |
| Turret – upper hull | D | 4.5 mm | 2.4 mm |
| Antenna – upper hull | square with clipped corner | 4 mm | 4.2 mm |

## Assembly order

Glue: tracks, upper hull, turret and antenna pins. The turret sits on a D pin so it does not rotate, and may fall off if not glued. The stand is not glued; the vehicle just sits in the sockets.

1. Fit the two tracks to the lower hull from the side. The D pin goes at the back.
2. Seat the upper hull on the pins of the lower hull.
3. Fit the turret with the gun facing forward.
4. Fit the antenna at the rear left corner.
5. Seat the model on the stand. The tracks go into the sockets and the rear rest stays under the hull.

## Exterior details

- Nose: dark protruding light strip and headlight frames, recessed panel and its blocks, forward-folding trim vane, its arms, bolts and tow sockets. The lower front corners at the sides are cut at a slant.
- Sides: six armour panels rising 2.6 mm above the deck (vertical gaps between them, a 0.9 mm slit behind), bolt rows, tie-down rings, steps, a recessed vertical louvre low at the rear, small white ZAHA lettering.
- Deck: hatches, hinges and handles, driver's and commander's periscopes, fan boxes, exhaust and muffler, smoke launchers, lifting eyes, rope, edge bolts.
- Turret: closed angular armour box; overhanging back, weapon and optics in the front recess, seams, handles and bolts on the sides, hatch and sensor on the roof.
- Rear: ramp frame and hinges, bolts, tail lights, water jet outlets.
- Running gear: pad notches and centre groove, sprocket teeth, rim bolts, swing arms.

## Uncertainties

The underside was left plain. The deck layout was taken from a single top-down photo at sea; it may vary between vehicles.
The number and spacing of panels and the rear face of the turret are estimated from photos. There is no photo showing the rear face clearly, so the ramp, hinges and water jet outlets are approximate. The colour is plain dark green after photos of the delivered vehicle; the shade is a guess.
The shape was in places taken from photos of the demonstrator vehicle.
Deliberately left out: company logo, cables, cargo and tarpaulin on the deck, screw heads that would be thinner than 0.4 mm.

## Files and regenerating

`zaha.py` (manifold3d, numpy, fontTools; Arial Bold from Windows for lettering) produces the STLs; `zaha_blender.py` produces the colour models, the `zaha.blend` file and the renders. `ortak.py` holds the joint, lettering, stand and export helpers.

```
python zaha.py
blender --background --factory-startup --python zaha_blender.py -- .
```

## Photo sources

Used for reference only, not in the repository: [FNSS ZAHA photos](https://www.fnss.com.tr/tr/urunler/zaha-zirhli-amfibi-hucum-araci/zaha-fotograflar) and FNSS press images; Naval Forces delivery and exhibition photos.

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# ZAHA – 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. FNSS, SSB, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.
> Henüz basılıp denenmedi.

FNSS **ZAHA** zırhlı amfibi hücum aracının, üstünde ÇAKA kulesiyle personel taşıyıcı tipinin basılabilir maketi.

## Hizmette olduğunun kaynağı

İlk teslimat Savunma Sanayii Başkanlığı tarafından 25 Mart 2023'te duyuruldu
([Shephard, 30 Mart 2023](https://www.shephardmedia.com/news/landwarfareintl/fnss-starts-deliveries-of-zaha-marine-assault-vehicle-to-turkish-navy);
[FNSS basın bülteni](https://www.fnss.com.tr/tr/medya/basin-bultenleri/zaha-deniz-kuvvetleri-komutanligi-teslimatlari-basladi-)).

## Ölçüler (1:72)

| | Gerçek | Maket |
|---|---|---|
| Boy | 8,3 m | 115,3 mm |
| En (gövde) | 3,3 m | 45,8 mm (aynalarla 49) |
| Yükseklik (kule üstü) | 3,8 m | 52,8 mm (antenle yaklaşık 65) |

Stand 136 x 74 mm. Boy, en ve yükseklik [FNSS teknik özellikler](https://www.fnss.com.tr/tr/urunler/zaha-zirhli-amfibi-hucum-araci/zaha-teknik-ozellikler) sayfasındandır.
Güverte yüksekliği, palet, teker, kule ve güverte yerleşimi fotoğraflardan oranlanmıştır.

## Parçalar

| STL | Parça | Baskı yönü | Renk |
|---|---|---|---|
| `1_alt_govde` | alt tekne | alt yüzü tablada | koyu yeşil, burun altı koyu |
| `2_palet_sol` | sol palet takımı | dış yüzü tablada, pimler yukarı | palet ve lastik siyah, teker göbekleri koyu yeşil |
| `3_palet_sag` | sağ palet takımı | aynı | aynı |
| `4_ust_govde` | üst gövde | alt yüzü tablada | koyu yeşil; ayna, burun altı, far bandı ve panjur koyu |
| `5_kule` | kule | tabanı tablada | koyu yeşil |
| `6_anten` | anten | düz yüzü tablada, yatık | siyah |
| `7_stand` | stand | alt yüzü tablada | antrasit, yazı beyaz |

## Baskı

0,4 mm uç, 0,12–0,16 mm katman, 3 duvar, %15 dolgu, destek yalnız `2_palet_sol`, `3_palet_sag` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)). İnce ayrıntılar için dış duvarı yavaş (20–30 mm/s) basın.
Ayrıntıların çoğu 0,4 mm ve üstüdür (panjur, ızgara çubuğu ve saplar yaklaşık 0,45–0,55 mm). Bazı kenar ve uçlar daha incedir, yer yer basılmayabilir.
Paletlerin dış yüzünde tekerlekler arasında en çok 7 mm'lik köprüler oluşur.
`renksiz_STL` tek renk baskı içindir. Yazı ve arka stoplar 0,35 mm gömmedir, farlar yuva içindedir; hepsi elle boyanabilir. Renkli hali `renkli_OBJ` ve `renkli_GLB` içindedir.

## Geçmeler

Her yanda boşluk 0,13 mm, ağızlar pahlı.

| Birleşme | Pim | Giriş | En ince cidar |
|---|---|---|---|
| Sol ve sağ palet – alt tekne | arkada D, önde dikdörtgen | 4,5 mm | 2,9 mm |
| Üst gövde – alt tekne | arkada D, önde dikdörtgen | 4,5 mm | 5 mm ve üstü |
| Kule – üst gövde | D | 4,5 mm | 2,4 mm |
| Anten – üst gövde | kırık köşeli kare | 4 mm | 4,2 mm |

## Montaj sırası

Yapıştırılacaklar: paletler, üst gövde, kule ve anten pimleri. Kule D pimle oturduğu için dönmez, yapıştırılmazsa düşebilir. Stand yapıştırılmaz, araç yuvalara yalnız oturur.

1. İki paleti alt tekneye yandan takın. D pim arkada kalır.
2. Üst gövdeyi alt teknenin pimlerine oturtun.
3. Kuleyi takın; namlu öne bakar.
4. Anteni arka sol köşeye takın.
5. Maketi standa oturtun. Paletler yuvalara girer, arka dayama gövdenin altında kalır.

## Dış ayrıntılar

- Burun: koyu renkli, öne çıkan far bandı ve far çerçeveleri, geri çekik panel ve takozları, öne katlanan dalga plakası, kolları, cıvataları ve çeki yuvaları. Yanlarda ön alt köşe eğimli kesik.
- Yanlar: güverteden 2,6 mm yukarı taşan altı zırh paneli (aralarında dikey boşluk, arkalarında 0,9 mm yarık), cıvata sıraları, bağlama halkaları, basamaklar, arka altta girintili dikey panjur, küçük beyaz ZAHA yazısı.
- Güverte: kapaklar, menteşe ve kulplar, sürücü ve komutan periskopları, fan kutuları, egzoz ve susturucu, sis havanları, kaldırma mapaları, halat, kenar cıvataları.
- Kule: kapalı, köşeli zırh kutusu; arkası taşkın, ön girintide silah ve optik, yanlarda ek yerleri, tutamaklar ve cıvatalar, tavanda kapak ve algılayıcı.
- Arka: rampa çerçevesi ve menteşeleri, cıvatalar, stoplar, su jeti çıkışları.
- Yürüyen aksam: pabuç çentikleri ve orta oluğu, cer dişlisi dişleri, jant cıvataları, salıncak kolları.

## Emin olunmayanlar

Alt yüz sade bırakıldı. Güverte yerleşimi denizde çekilmiş tek bir üstten fotoğraftan alındı; araçtan araca değişebilir.
Panel sayısı ve aralıkları ile kulenin arka yüzü fotoğraflardan tahmindir. Arka yüz net görülen bir fotoğraf olmadığı için rampa, menteşeler ve su jeti çıkışları yaklaşıktır. Renk teslim edilen aracın fotoğraflarına göre düz koyu yeşildir, ton tahmindir.
Biçim yer yer tanıtım aracının fotoğraflarından alındı.
Bilerek konmayanlar: firma logosu, kablolar, güvertedeki yük ve branda, 0,4 mm'den ince kalacak vida başları.

## Dosyalar ve yeniden üretme

`zaha.py` (manifold3d, numpy, fontTools; yazı için Windows'taki Arial Bold) STL'leri, `zaha_blender.py` renkli modelleri, `zaha.blend` dosyasını ve renderları üretir. `ortak.py` geçme, yazı, stand ve dışa aktarma yardımcılarıdır.

```
python zaha.py
blender --background --factory-startup --python zaha_blender.py -- .
```

## Fotoğraf kaynakları

Yalnız bakmak için kullanıldı, depoda yoktur: [FNSS ZAHA fotoğrafları](https://www.fnss.com.tr/tr/urunler/zaha-zirhli-amfibi-hucum-araci/zaha-fotograflar) ve FNSS basın görselleri; Deniz Kuvvetleri teslimat ve sergi fotoğrafları.

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).
