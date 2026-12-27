# sys-net-check

Sistem, ağ, DNS ve yerel port durumunu tek komutta özetleyen Python aracı. Windows ve Linux için yazıldı, ek kütüphane gerektirmez.

## Özellikler

- **Sistem bilgisi:** işletim sistemi, sürüm, cihaz adı, mimari
- **IP bilgisi:** yerel IP ve dış (public) IP (`api.ipify.org` üzerinden)
- **Bağlantı testi:** DNS çözümleme (`google.com`) ve ping (`1.1.1.1`)
- **Port kontrolü:** `127.0.0.1` üzerinde 21, 22, 80, 443, 3306, 5432 ve 8080 (TCP)

## Kurulum ve çalıştırma

Python 3 yeterlidir.

```bash
git clone https://github.com/stsse/-sys-net-check.git sys-net-check
cd sys-net-check
python sys-net-check.py
```

Linux'ta `python` komutu yoksa `python3 sys-net-check.py` kullanın.

## Örnek çıktı

```text
=== SYS-NET-CHECK | Sistem & Ağ Özeti ===

--- SİSTEM BİLGİSİ ---
İşletim Sistemi : Windows 11
Cihaz Adı       : DESKTOP-XXXX
Mimari          : AMD64

--- AĞ VE IP BİLGİSİ ---
Yerel IP Adresi : 192.168.1.X
Dış (Public) IP : X.X.X.X

--- BAĞLANTI VE DNS TESTİ ---
DNS Çözümleme   : Başarılı (google.com -> X.X.X.X)
İnternet Durumu : Aktif (1.1.1.1 erişilebilir)

--- YEREL AÇIK PORT KONTROLÜ (127.0.0.1) ---
Yaygın yerel portlarda dinleyen servis bulunamadı.

Kontrol tamamlandı.
```
