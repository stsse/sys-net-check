import platform
import socket
import subprocess
import urllib.request


def baslik(metin):
    print(f"\n--- {metin} ---")


def sistem_bilgisi():
    baslik("SİSTEM BİLGİSİ")
    print(f"İşletim Sistemi : {platform.system()} {platform.release()}")
    print(f"Cihaz Adı       : {socket.gethostname()}")
    print(f"Mimari          : {platform.machine()}")


def ag_bilgisi():
    baslik("AĞ VE IP BİLGİSİ")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        yerel_ip = s.getsockname()[0]
        s.close()
    except Exception:
        yerel_ip = "Bulunamadı (Ağ bağlantısı yok)"
    print(f"Yerel IP Adresi : {yerel_ip}")

    try:
        dis_ip = urllib.request.urlopen("https://api.ipify.org", timeout=3).read().decode("utf8").strip()
    except Exception:
        dis_ip = "Alınamadı"
    print(f"Dış (Public) IP : {dis_ip}")


def baglanti_ve_dns():
    baslik("BAĞLANTI VE DNS TESTİ")
    try:
        dns_ip = socket.gethostbyname("google.com")
        print(f"DNS Çözümleme   : Başarılı (google.com -> {dns_ip})")
    except Exception:
        print("DNS Çözümleme   : Başarısız!")

    param = "-n" if platform.system().lower() == "windows" else "-c"
    komut = ["ping", param, "1", "1.1.1.1"]
    sonuc = subprocess.run(komut, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    durum = "Aktif (1.1.1.1 erişilebilir)" if sonuc.returncode == 0 else "Bağlantı Yok"
    print(f"İnternet Durumu : {durum}")


def acik_portlar():
    baslik("YEREL AÇIK PORT KONTROLÜ (127.0.0.1)")
    yaygin_portlar = {
        21: "FTP",
        22: "SSH",
        80: "HTTP",
        443: "HTTPS",
        3306: "MySQL",
        5432: "PostgreSQL",
        8080: "HTTP-Alt",
    }
    bulunan = False
    for port, servis in yaygin_portlar.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.2)
        if sock.connect_ex(("127.0.0.1", port)) == 0:
            print(f"[AÇIK] Port {port} ({servis})")
            bulunan = True
        sock.close()
    if not bulunan:
        print("Yaygın yerel portlarda dinleyen servis bulunamadı.")


if __name__ == "__main__":
    print("=== SYS-NET-CHECK | Sistem & Ağ Özeti ===")
    sistem_bilgisi()
    ag_bilgisi()
    baglanti_ve_dns()
    acik_portlar()
    print("\nKontrol tamamlandı.")
