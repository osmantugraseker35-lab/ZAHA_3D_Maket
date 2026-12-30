# ZAHA – 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. FNSS, SSB, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.
> Henüz basılıp denenmedi.

FNSS **ZAHA** zırhlı amfibi hücum aracının, üstünde ÇAKA kulesiyle personel taşıyıcı tipinin basılabilir maketi.

![3/4 görünüm](render_34.png)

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

0,4 mm uç, 0,12–0,16 mm katman, 3 duvar, %15 dolgu, destek yok. İnce ayrıntılar için dış duvarı yavaş (20–30 mm/s) basın.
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

![montaj kesitleri](render_montaj.png)

## Montaj sırası

Yapıştırılacaklar: paletler, üst gövde, kule ve anten pimleri. Kule D pimle oturduğu için dönmez, yapıştırılmazsa düşebilir. Stand yapıştırılmaz, araç yuvalara yalnız oturur.

1. İki paleti alt tekneye yandan takın. D pim arkada kalır.
2. Üst gövdeyi alt teknenin pimlerine oturtun.
3. Kuleyi takın; namlu öne bakar.
4. Anteni arka sol köşeye takın.
5. Maketi standa oturtun. Paletler yuvalara girer, arka dayama gövdenin altında kalır.

![parçalar](render_parcalar.png)

## Dış ayrıntılar

- Burun: koyu renkli, öne çıkan far bandı ve far çerçeveleri, geri çekik panel ve takozları, öne katlanan dalga plakası, kolları, cıvataları ve çeki yuvaları. Yanlarda ön alt köşe eğimli kesik.
- Yanlar: güverteden 2,6 mm yukarı taşan altı zırh paneli (aralarında dikey boşluk, arkalarında 0,9 mm yarık), cıvata sıraları, bağlama halkaları, basamaklar, arka altta girintili dikey panjur, küçük beyaz ZAHA yazısı.
- Güverte: kapaklar, menteşe ve kulplar, sürücü ve komutan periskopları, fan kutuları, egzoz ve susturucu, sis havanları, kaldırma mapaları, halat, kenar cıvataları.
- Kule: kapalı, köşeli zırh kutusu; arkası taşkın, ön girintide silah ve optik, yanlarda ek yerleri, tutamaklar ve cıvatalar, tavanda kapak ve algılayıcı.
- Arka: rampa çerçevesi ve menteşeleri, cıvatalar, stoplar, su jeti çıkışları.
- Yürüyen aksam: pabuç çentikleri ve orta oluğu, cer dişlisi dişleri, jant cıvataları, salıncak kolları.

| ![ön yakın plan](render_detay_on.png) | ![güverte ve kule yakın plan](render_detay_ust.png) |
|---|---|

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
