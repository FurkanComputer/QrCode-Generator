# QR Studio — Akıllı QR Kod Üretici

QR Studio, Python ve PyQt5 kullanılarak geliştirilmiş modern bir masaüstü QR kod üretim uygulamasıdır. Kullanıcıların URL ve metin içeriklerini QR kodlarına dönüştürmesini, canlı önizleme yapmasını ve PNG formatında kaydetmesini sağlar.

## 🚀 Özellikler

- **Tekli QR Kod Üretimi:** Tek bir URL veya metinden QR kod oluşturma.
- **Toplu QR Kod Üretimi:** Birden fazla URL veya metni aynı anda QR koduna dönüştürme.
- **Canlı Önizleme:** Girilen ilk verinin QR kodunu anlık görüntüleme.
- **Çözünürlük Seçenekleri:** Standart (6x), Yüksek (10x) ve Ultra (14x).
- **PNG Formatı:** QR kodlarını PNG olarak kaydetme.
- **Otomatik Dosya Adlandırma:** QR kodları için otomatik dosya isimleri oluşturma.
- **İlerleme Çubuğu:** Toplu üretim işlemlerini takip etme.
- **Modern Kullanıcı Arayüzü:** PyQt5 ile geliştirilmiş sade ve kullanıcı dostu tasarım.

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Açıklama |
|---|---|
| Python | Ana programlama dili |
| PyQt5 | Grafiksel kullanıcı arayüzü |
| PyQRCode | QR kod oluşturma |
| PyPNG | PNG görsel çıktısı |
| OS | Dosya ve klasör yönetimi |
| Regex | Dosya isimlerini düzenleme |
| IO | Bellek içi görsel işlemleri |

## 📦 Kurulum

### 1. Projeyi indirin

```bash
git clone https://github.com/kullanici/qr-studio.git
```

### 2. Proje dizinine girin

```bash
cd qr-studio
```

### 3. Gerekli kütüphaneleri yükleyin

```bash
pip install -r requirements.txt
```

### 4. Uygulamayı başlatın

```bash
python Qr.py
```

## 📋 Gereksinimler

- Python 3.x
- PyQt5
- PyQRCode
- PyPNG

## 📁 Proje Dosya Yapısı

```text
QR-Studio/
│
├── Qr.py
├── requirements.txt
└── README.md
```

## 💻 Kullanım

1. Uygulamayı çalıştırın.
2. URL veya metin giriş alanına içeriğinizi yazın.
3. Toplu QR kod üretimi için her satıra ayrı bir URL veya metin girin.
4. Çıktı kalitesini seçin.
5. Canlı önizleme alanından QR kodunuzu kontrol edin.
6. QR Kodu Kaydet butonuna tıklayın.
7. Tekli üretimde dosya konumunu, toplu üretimde kayıt klasörünü belirleyin.

## 🔐 Gizlilik ve Güvenlik

QR Studio, QR kodlarını yerel bilgisayar üzerinde oluşturur. Mevcut sürümde harici QR kod üretim API'si kullanılmamaktadır.

## 📌 Geliştirme Durumu

**Sürüm:** 1.0

**Durum:** Temel özellikler kullanılabilir durumda.

## 👨‍💻 Geliştirici

**Furkan Bilişim**

Web: https://furkanyazilim.com/

**Kodla, Öğren, Üret, İlham Ver.**

---

© 2026 Furkan Bilişim. Tüm hakları saklıdır.
