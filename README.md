# Instagram Hikaye Gizleme Botu

Bu bot, Instagram üzerindeki hikaye gizleme ayarlarını otomatikleştiren bir Selenium scriptidir.

## 🚀 Özellikler

* **Çevre Değişkenleri ile Güvenli Giriş:** Kullanıcı adı ve şifreniz kod içine yazılmaz; `.env` dosyası üzerinden okunur. Böylece projenizi GitHub'da güvenle paylaşabilirsiniz.
* **Otomatik Sürücü Yönetimi (Selenium 4):** Artık bilgisayarınıza manuel olarak `chromedriver.exe` indirmenize ve kodda yol (path) belirtmenize gerek yoktur. Selenium, uygun sürücüyü arka planda otomatik olarak indirir ve yönetir.

## 🛠️ Kurulum ve Çalıştırma

### 1. Gereksinimleri Yükleme
Öncelikle gerekli Python paketlerini yükleyin:
```bash
pip install -r requirements.txt
```

### 2. Giriş Bilgilerini Yapılandırma
1. Proje dizininde yer alan `.env.example` dosyasının adını `.env` olarak değiştirin (veya yeni bir `.env` dosyası oluşturun).
2. Dosya içerisindeki alanları kendi bilgilerinizle doldurun:
```env
INSTAGRAM_USERNAME=kullanici_adiniz
INSTAGRAM_PASSWORD=sifreniz
```

> **Önemli:** `.gitignore` dosyası sayesinde `.env` dosyanız asla GitHub'a yüklenmez ve şifreniz güvende kalır.

### 3. Programı Çalıştırma
Tüm adımları tamamladıktan sonra botu aşağıdaki komutla çalıştırabilirsiniz:
```bash
python kodlar.py
```

## ⚠️ Dikkat Edilmesi Gerekenler
* Bot çalıştırıldığında Instagram'a giriş yaptıktan sonra 60 saniye bekler. Eğer hesabınızda İki Faktörlü Doğrulama (2FA) aktifse, bu 60 saniye içinde tarayıcı penceresinden doğrulama kodunu el ile girmelisiniz.
* Instagram arayüz ve HTML yapısı güncellendiğinde kodda yer alan bazı element seçicilerin (XPath veya Link Text) güncellenmesi gerekebilir.
