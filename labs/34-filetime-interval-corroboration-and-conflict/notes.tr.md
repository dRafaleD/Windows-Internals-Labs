# Gün 34 — FILETIME Aralık Doğrulama ve Çelişki

## Temel kavram

Kapalı FILETIME aralıklarını yalnızca aynı olaya ait ve güvenilir sınırlı saat hatası varsayımları altında kesiştir. Ayrık aralıklar ortalama zaman değil varsayım veya gözlem çelişkisi gösterir.

## Çözümlü örnek

[100,120] ∩ [110,130] = [110,120]; [100,110] ∩ [111,120] = ∅.

## Yerel uygulama

```sh
python lab.py
python -m unittest -v test_lab.py
```

[Uygulama](lab.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

Tek uç noktaya değen üçüncü aralık ekle ve koşullu kesinliği tartış.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
