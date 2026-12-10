# Şifre Üretici ve Güç Analizörü

Python ve PyQt5 ile geliştirilmiş, rastgele şifre üreten ve şifrenin gücünü gösteren bir masaüstü uygulaması.

## Özellikler

- 4 ile 64 karakter arasında şifre üretme
- Büyük harf, küçük harf, rakam ve özel karakter seçenekleri
- Güvenli rastgelelik için Python'un `secrets` modülü
- Uzunluk ve karakter çeşitliliğine göre güç göstergesi (Zayıf / Orta / Güçlü)
- Elle yazılan şifreleri de analiz etme
- Tek tıkla panoya kopyalama

## Kullanılan Teknolojiler

- Python 3
- PyQt5
- Qt Designer

## Kurulum ve Çalıştırma

Uygulamayı kendi bilgisayarınızda çalıştırmak için [Python 3](https://www.python.org/downloads/) ve [Git](https://git-scm.com/downloads) kurulu olmalıdır. Aşağıdaki komutları terminalde sırayla çalıştırın.

**1. Projeyi bilgisayarınıza indirin:**

```bash
git clone https://github.com/yusufbaranalpar/Sifre-Uretici-PyQt5.git
```

**2. Uygulamanın bulunduğu klasöre girin:**

```bash
cd Sifre-Uretici-PyQt5/SifreUretici
```

**3. Gerekli kütüphaneyi (PyQt5) kurun:**

```bash
pip install PyQt5
```

**4. Uygulamayı başlatın:**

```bash
python SifreUretici.py
```
