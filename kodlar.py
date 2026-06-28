import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# .env dosyasındaki çevre değişkenlerini yükle
load_dotenv()

USERNAME = os.getenv("INSTAGRAM_USERNAME")
PASSWORD = os.getenv("INSTAGRAM_PASSWORD")

if not USERNAME or not PASSWORD:
    raise ValueError("Hata: .env dosyasında INSTAGRAM_USERNAME ve/veya INSTAGRAM_PASSWORD eksik!")

# ChromeDriver'ı başlat (Selenium 4+ sürücüyü otomatik yönetir)
driver = webdriver.Chrome()
driver.get("https://www.instagram.com")

time.sleep(5)  # Sayfa yüklenmesini bekle

# Giriş işlemi
driver.find_element(By.NAME, "username").send_keys(USERNAME)
driver.find_element(By.NAME, "password").send_keys(PASSWORD + Keys.RETURN)

time.sleep(60)  # Giriş sonrası bekle

# Profil Ayarlarına Git
driver.get("https://www.instagram.com/accounts/hide_story_and_live_from/")

time.sleep(3)

# "Hikaye Kontrolü" sekmesine git
story_settings = driver.find_element(By.LINK_TEXT, "Hikaye Ayarları")  # Bu kısmı düzenlemeniz gerekebilir
story_settings.click()

time.sleep(3)

# Hikayeyi Herkese Gizle
hide_story_from_all = driver.find_element(By.XPATH, '//div[@aria-label="Kutuyu işaretle / işaretini kaldır"]')  # XPath ile tüm kişileri seç
hide_story_from_all.click()

time.sleep(2)

# Botu kapat
driver.quit()
