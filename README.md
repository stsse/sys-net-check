# sys-net-check

Windows ve Linux ortamlarında ek kütüphane gerektirmeden çalışan; temel sistem, ağ, DNS ve yerel port durumunu tek komutta özetleyen Python aracı.

## Özellikler
- **Sistem Bilgisi:** İşletim sistemi, sürüm, cihaz adı ve mimari tespiti.
- **IP Analizi:** Yerel ağ (LAN) IP adresi ve dış (Public) IP kontrolü.
- **Bağlantı & DNS Testi:** Alan adı çözümleme (`google.com`) ve ICMP ping (`1.1.1.1`) erişilebilirlik testi.
- **Yerel Port Kontrolü:** `127.0.0.1` üzerinde yaygın servis portlarının (FTP, SSH, HTTP, HTTPS, MySQL, PostgreSQL) dinleme durumu.

## Kurulum ve Çalıştırma
Harici paket kurulumu gerekmez, standart Python 3 kütüphaneleri ile çalışır:

```bash
git clone https://github.com/stsse/-sys-net-check.git
cd -- -sys-net-check
python sys-net-check.py
```
