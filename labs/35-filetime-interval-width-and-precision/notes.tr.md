# Gün 35 — FILETIME Aralık Genişliği ve Hassasiyet

## Kavram

FILETIME 100 ns birimleri kullanır; gözlem hassasiyeti farklı olabilir. Kapalı belirsizlik aralıklarını tamsayı aritmetiğiyle kesiştir; sıfır genişlik boş aralık değil noktadır. Genişlik saat doğruluğunu kanıtlamaz.

## Çözümlü örnek

[100,120] ∩ [110,130] = [110,120], genişlik 10 tick = 1 µs. [100,110] ∩ [110,120] = [110,110].

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

Her kaynak aralığını sakla; ayrık gözlemleri silmeden işaretle.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
