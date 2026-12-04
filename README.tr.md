# Windows Internals Labs

[🇬🇧 English](README.md) · [🇹🇷 Türkçe](README.tr.md)

Windows'un iç yapısını sıfırdan tanımak için hazırlanan **26 günlük iki dilli uygulamalı eğitim serisi**. Süreç, thread, PE, sanal bellek, Registry, erişim kontrolü, Event Log ve ETW/Sysmon kavramlarıyla ilerler.

## Dersler

| Gün | Konu | Notlar | Pratik |
| --- | --- | --- | --- |
| 01 | Windows Süreçleri, PID ve Ebeveyn-Çocuk İlişkileri | [Türkçe](labs/01-processes-pids-and-parent-child-trees/notes.tr.md) · [English](labs/01-processes-pids-and-parent-child-trees/notes.md) | [lab.py](labs/01-processes-pids-and-parent-child-trees/lab.py) |
| 02 | Thread, Handle ve Nesne Yaşam Süresi | [Türkçe](labs/02-threads-handles-and-lifetime/notes.tr.md) · [English](labs/02-threads-handles-and-lifetime/notes.md) | [lab.py](labs/02-threads-handles-and-lifetime/lab.py) |
| 03 | PE Başlıkları, Makine Türleri ve Güvenli Ayrıştırma | [Türkçe](labs/03-pe-headers-and-machine-types/notes.tr.md) · [English](labs/03-pe-headers-and-machine-types/notes.md) | [lab.py](labs/03-pe-headers-and-machine-types/lab.py) |
| 04 | Sanal Bellek Bölgeleri, Sayfalar ve Korumalar | [Türkçe](labs/04-virtual-memory-regions-and-page-protection/notes.tr.md) · [English](labs/04-virtual-memory-regions-and-page-protection/notes.md) | [lab.py](labs/04-virtual-memory-regions-and-page-protection/lab.py) |
| 05 | DLL Yükleme, Arama Yolları ve Güven Sınırları | [Türkçe](labs/05-dll-loading-paths-and-search-boundaries/notes.tr.md) · [English](labs/05-dll-loading-paths-and-search-boundaries/notes.md) | [lab.py](labs/05-dll-loading-paths-and-search-boundaries/lab.py) |
| 06 | Registry Hive, Anahtar ve Değer Bağlamı | [Türkçe](labs/06-registry-hives-keys-and-value-context/notes.tr.md) · [English](labs/06-registry-hives-keys-and-value-context/notes.md) | [lab.py](labs/06-registry-hives-keys-and-value-context/lab.py) |
| 07 | NTFS Dosya Metadatası ve Zaman Damgası Belirsizliği | [Türkçe](labs/07-ntfs-file-metadata-and-time-uncertainty/notes.tr.md) · [English](labs/07-ntfs-file-metadata-and-time-uncertainty/notes.md) | [lab.py](labs/07-ntfs-file-metadata-and-time-uncertainty/lab.py) |
| 08 | Erişim Tokenları, SID ve DACL Değerlendirmesi | [Türkçe](labs/08-access-tokens-sids-and-dacl-models/notes.tr.md) · [English](labs/08-access-tokens-sids-and-dacl-models/notes.md) | [lab.py](labs/08-access-tokens-sids-and-dacl-models/lab.py) |
| 09 | Windows Olay Logları, Sağlayıcılar ve Event ID | [Türkçe](labs/09-windows-event-logs-and-provider-context/notes.tr.md) · [English](labs/09-windows-event-logs-and-provider-context/notes.md) | [lab.py](labs/09-windows-event-logs-and-provider-context/lab.py) |
| 10 | Windows Servisleri, Zamanlanmış Görevler ve Başlangıç | [Türkçe](labs/10-windows-services-and-scheduled-tasks/notes.tr.md) · [English](labs/10-windows-services-and-scheduled-tasks/notes.md) | [lab.py](labs/10-windows-services-and-scheduled-tasks/lab.py) |
| 11 | ETW, Sysmon ve Süreç Olayı Korelasyonu | [Türkçe](labs/11-etw-sysmon-and-process-event-correlation/notes.tr.md) · [English](labs/11-etw-sysmon-and-process-event-correlation/notes.md) | [lab.py](labs/11-etw-sysmon-and-process-event-correlation/lab.py) |
| 12 | Windows Internals Delil Yeniden Yapılandırma Bitirme Çalışması | [Türkçe](labs/12-windows-internals-evidence-capstone/notes.tr.md) · [English](labs/12-windows-internals-evidence-capstone/notes.md) | [lab.py](labs/12-windows-internals-evidence-capstone/lab.py) |
| 13 | Windows Handle Erişim Hakları ve Delil Bağlamı | [Türkçe](labs/13-windows-handle-access-rights-and-evidence/notes.tr.md) · [English](labs/13-windows-handle-access-rights-and-evidence/notes.md) | [lab.py](labs/13-windows-handle-access-rights-and-evidence/lab.py) |
| 14 | Windows Dosya Paylaşım Modları ve Handle Uyumluluğu | [Türkçe](labs/14-file-sharing-modes-and-handle-compatibility/notes.tr.md) · [English](labs/14-file-sharing-modes-and-handle-compatibility/notes.md) | [lab.py](labs/14-file-sharing-modes-and-handle-compatibility/lab.py) |
| 15 | Delete-Pending, FILE_SHARE_DELETE ve Handle Yaşam Süresi | [Türkçe](labs/15-delete-pending-share-delete-and-handle-lifetime/notes.tr.md) · [English](labs/15-delete-pending-share-delete-and-handle-lifetime/notes.md) | [lab.py](labs/15-delete-pending-share-delete-and-handle-lifetime/lab.py) |
| 16 | Yeniden Adlandırma, Handle ve Dosya Kimliği | [Türkçe](labs/16-rename-open-handles-and-file-identity/notes.tr.md) · [English](labs/16-rename-open-handles-and-file-identity/notes.md) | [lab.py](labs/16-rename-open-handles-and-file-identity/lab.py) |
| 17 | Hard Link, File ID ve Dosya Yolu Belirsizliği | [Türkçe](labs/17-hard-links-file-ids-and-path-ambiguity/notes.tr.md) · [English](labs/17-hard-links-file-ids-and-path-ambiguity/notes.md) | [lab.py](labs/17-hard-links-file-ids-and-path-ambiguity/lab.py) |
| 18 | File ID Yeniden Kullanımı ve Handle Kanıtları | [Türkçe](labs/18-file-id-reuse-generations-and-handle-evidence/notes.tr.md) · [English](labs/18-file-id-reuse-generations-and-handle-evidence/notes.md) | [lab.py](labs/18-file-id-reuse-generations-and-handle-evidence/lab.py) |
| 19 | File ID Yeniden Kullanımı ve Olay Korelasyonu | [Türkçe](labs/19-file-identity-reuse-and-event-correlation/notes.tr.md) · [English](labs/19-file-identity-reuse-and-event-correlation/notes.md) | [lab.py](labs/19-file-identity-reuse-and-event-correlation/lab.py) |
| 20 | USN Yeniden Adlandırma ve Dosya Referansı | [Türkçe](labs/20-usn-rename-pairs-and-file-reference-ambiguity/notes.tr.md) · [English](labs/20-usn-rename-pairs-and-file-reference-ambiguity/notes.md) | [lab.py](labs/20-usn-rename-pairs-and-file-reference-ambiguity/lab.py) |
| 21 | USN Bit Flag ve Belirsiz Rename Eşleşmesi | [Türkçe](labs/21-usn-bitflags-and-ambiguous-rename-pairs/notes.tr.md) · [English](labs/21-usn-bitflags-and-ambiguous-rename-pairs/notes.md) | [lab.py](labs/21-usn-bitflags-and-ambiguous-rename-pairs/lab.py) |
| 22 | USN Kayıt Toplama Eksiklikleri ve Rename Belirsizliği | [Türkçe](labs/22-usn-collection-gaps-and-rename-evidence-abstention/notes.tr.md) · [English](labs/22-usn-collection-gaps-and-rename-evidence-abstention/notes.md) | [lab.py](labs/22-usn-collection-gaps-and-rename-evidence-abstention/lab.py) |
| 23 | USN Rename ve Süreç Bağlamı | [Türkçe](labs/23-usn-process-context-and-evidence-corroboration/notes.tr.md) · [English](labs/23-usn-process-context-and-evidence-corroboration/notes.md) | [lab.py](labs/23-usn-process-context-and-evidence-corroboration/lab.py) |
| 24 | USN Süreç Zaman Belirsizliği ve Kanıt Değerlendirme | [Türkçe](labs/24-usn-process-timestamp-uncertainty-and-abstention/notes.tr.md) · [English](labs/24-usn-process-timestamp-uncertainty-and-abstention/notes.md) | [lab.py](labs/24-usn-process-timestamp-uncertainty-and-abstention/lab.py) |
| 25 | USN Rename ve MFT Snapshot Kimliği | [Türkçe](labs/25-usn-rename-and-mft-snapshot-identity-checks/notes.tr.md) · [English](labs/25-usn-rename-and-mft-snapshot-identity-checks/notes.md) | [lab.py](labs/25-usn-rename-and-mft-snapshot-identity-checks/lab.py) |
| 26 | MFT Çoklu Adları ve Rename Belirsizliği | [Türkçe](labs/26-mft-multiple-names-and-rename-ambiguity/notes.tr.md) · [English](labs/26-mft-multiple-names-and-rename-ambiguity/notes.md) | [lab.py](labs/26-mft-multiple-names-and-rename-ambiguity/lab.py) |
| 27 | MFT Parent Referansları ve Yol Belirsizliği | [Türkçe](labs/27-mft-parent-references-and-path-ambiguity/notes.tr.md) · [English](labs/27-mft-parent-references-and-path-ambiguity/notes.md) | [lab.py](labs/27-mft-parent-references-and-path-ambiguity/lab.py) |
| 28 | Uygulama Günü: FILETIME Dönüşümü ve Zaman Damgası | [Türkçe](labs/28-filetime-conversion-and-timestamp-practice/notes.tr.md) · [English](labs/28-filetime-conversion-and-timestamp-practice/notes.md) | [lab.py](labs/28-filetime-conversion-and-timestamp-practice/lab.py) |
| 29 | FILETIME Tam Dönüşüm ve Özel Değerler | [Türkçe](labs/29-filetime-exact-roundtrips-and-sentinel-values/notes.tr.md) · [English](labs/29-filetime-exact-roundtrips-and-sentinel-values/notes.md) | [lab.py](labs/29-filetime-exact-roundtrips-and-sentinel-values/lab.py) |
| 30 | FILETIME Little-Endian Kayıt Çözümleme | [Türkçe](labs/30-filetime-little-endian-record-decoding/notes.tr.md) · [English](labs/30-filetime-little-endian-record-decoding/notes.md) | [lab.py](labs/30-filetime-little-endian-record-decoding/lab.py) |
| 31 | FILETIME High/Low Word Birleştirme | [Türkçe](labs/31-filetime-high-low-word-reconstruction/notes.tr.md) · [English](labs/31-filetime-high-low-word-reconstruction/notes.md) | [lab.py](labs/31-filetime-high-low-word-reconstruction/lab.py) |
| 32 | FILETIME Tam Fark Hesabı ve Saat Belirsizliği | [Türkçe](labs/32-filetime-exact-deltas-and-clock-ambiguity/notes.tr.md) · [English](labs/32-filetime-exact-deltas-and-clock-ambiguity/notes.md) | [lab.py](labs/32-filetime-exact-deltas-and-clock-ambiguity/lab.py) |
| 33 | FILETIME Zaman Aralığı Sırası ve Örtüşme | [Türkçe](labs/33-filetime-interval-order-and-overlap/notes.tr.md) · [English](labs/33-filetime-interval-order-and-overlap/notes.md) | [lab.py](labs/33-filetime-interval-order-and-overlap/lab.py) |
| 34 | FILETIME Aralık Doğrulama ve Çelişki | [Türkçe](labs/34-filetime-interval-corroboration-and-conflict/notes.tr.md) · [English](labs/34-filetime-interval-corroboration-and-conflict/notes.md) | [lab.py](labs/34-filetime-interval-corroboration-and-conflict/lab.py) |
| 35 | FILETIME Aralık Genişliği ve Hassasiyet | [Türkçe](labs/35-filetime-interval-width-and-precision/notes.tr.md) · [English](labs/35-filetime-interval-width-and-precision/notes.md) | [lab.py](labs/35-filetime-interval-width-and-precision/lab.py) |
| 36 | FILETIME Çok Kaynaklı Aralık İncelemesi | [Türkçe](labs/36-filetime-multiple-source-interval-review/notes.tr.md) · [English](labs/36-filetime-multiple-source-interval-review/notes.md) | [lab.py](labs/36-filetime-multiple-source-interval-review/lab.py) |
| 37 | FILETIME aralık çelişki çiftleri | [Türkçe](labs/37-filetime-interval-conflict-pairs/notes.tr.md) · [English](labs/37-filetime-interval-conflict-pairs/notes.md) | [lab.py](labs/37-filetime-interval-conflict-pairs/lab.py) |
| 38 | FILETIME kaynak duyarlılığı | [Türkçe](labs/38-filetime-interval-source-sensitivity/notes.tr.md) · [English](labs/38-filetime-interval-source-sensitivity/notes.md) | [lab.py](labs/38-filetime-interval-source-sensitivity/lab.py) |

## Nasıl çalışılır?

1. Konuyu Türkçe veya İngilizce notlardan öğren.
2. Örnek kodu inceleyerek sonucu önceden tahmin et.
3. `python lab.py` çalıştır; `assert` denetimlerini gör. Tüm labları sınamak için kök dizinde `python test_all.py` çalıştır.
4. Yalnızca kendi Windows bilgisayarında verilen salt-okunur PowerShell komutunu dene (isteğe bağlı).
5. Bir yanlış pozitif ve bir eksik delil senaryosu yaz.

## Gereksinimler

- Python 3.10+ (standart kütüphane, çoğu lab platform bağımsız)
- İsteğe bağlı: Windows 10/11 + PowerShell 5.1 veya üzeri (salt okunur komutlar).
- Yönetici yetkisi gerektirmeyen örneklerle başla. Bazı Windows logları ve alanları erişim kısıtlı olabilir.

## Dizin yapısı

```text
Windows-Internals-Labs/
├── README.md
├── README.tr.md
├── resources.md
└── labs/
    ├── 01-processes-pids-and-parent-child-trees/
    │   ├── notes.md
    │   ├── notes.tr.md
    │   └── lab.py
    └── ... (toplam 25 gün, aynı düzen)
```

## Sınırlar ve güvenlik

Örnekler gerçek bellek okuması, DLL yüklemesi, Registry değişikliği veya log temizliği yapmaz. Python modelleri gerçek çekirdek davranışıyla birebir eş değildir. Kaynak sistemleri ve dosyaları yalnızca açık izinle inceleyin.

## Devam yolu

Temel 15 günün ardından WinDbg, PE loader ayrıntıları, bellek adli bilişimi, Win32 API ve kontrollü ETW deneylerine geçilebilir.

## En yeni lab

- **Gün 38 — FILETIME kaynak duyarlılığı**
- [Türkçe notlar](labs/38-filetime-interval-source-sensitivity/notes.tr.md) · [English notes](labs/38-filetime-interval-source-sensitivity/notes.md) · [Uygulama ve testler](labs/38-filetime-interval-source-sensitivity/lab.py)
