# Gün 36 — FILETIME Çok Kaynaklı Aralık İncelemesi

## Kavram

Birden fazla gözlem aynı varsayılan anı tarif ettiğinde kapalı FILETIME belirsizlik aralıklarını tamsayı tick ile kesiştir. Kaynak kimliklerini koru; eksik gözlemi tutarsız gözlemden ayır. Örtüşme matematiksel uyumluluktur; bağımsız kaynak, doğru saat veya aynı olayı kanıtlamaz.

## Çözümlü örnek

[100,130], [110,140], [115,120] aralıkları [115,120] noktasında kesişir. [121,125] eklenirse ortak aralık boş olur; tüm kaynak kimlikleri korunur.

## Yerel uygulama

[Uygulamayı](lab.py) oku ve örnek sonucu tahmin et.

```sh
python -m unittest -v test_lab.py
```

[Testlerde](test_lab.py) bir sınır durumunu değiştir ve sonucu kaydet.

## Mini görev

Uyumlu, çelişkili ve eksik gözlemler içeren sentetik zaman çizelgesi oluştur. Ham aralıkları ayrı sakla ve aynı olay olarak değerlendirmeyi hangi delilin destekleyeceğini açıkla.

## Tekrar

- Hangi varsayımlar kullanılıyor?
- Hangi durumda sonuç reddediliyor?
- Bu sonuç neyi kanıtlamaz?

Yalnızca sentetik yerel örnekler kullan.

[English](notes.md)
