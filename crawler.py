# -*- coding: utf-8 -*-

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from sqlalchemy import create_engine, Column, Integer, String, DateTime, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import time
import re

# ==================================================
# Helper function
# ==================================================
def format_price(price_str):
    try:
        numbers = re.findall(r'\d+', price_str)
        if numbers:
            num = int(''.join(numbers))
            formatted = f"{num:,}"
            return formatted + " تومان"
        return price_str
    except:
        return price_str

# ==================================================
# Database connection
# ==================================================
# PostgreSQL database connection
# Replace the value below with your own PostgreSQL connection URL.
# Example:
# postgresql://username:password@localhost:5432/database_name
DATABASE_URL = "your_database_url_here"
engine = create_engine(DATABASE_URL, client_encoding='utf8')
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class AdModel(Base):
    __tablename__ = "ads"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(500))
    price = Column(String(200))
    color = Column(String(100))
    location = Column(String(200))
    mileage = Column(String(100))
    url = Column(String(500), unique=True)
    created_at = Column(DateTime, default=datetime.now)

# ساخت جدول
Base.metadata.create_all(engine)
print("[OK] Database is ready")

# ==================================================
# Browser setup
# ==================================================
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
driver = webdriver.Chrome(options=options)
db = SessionLocal()

# ==================================================
# Extract ad information
# ==================================================
def extract_ad_info(driver, url):
    info = {
        "title": "Unknown",
        "price": "Unknown",
        "color": "Unknown",
        "location": "Unknown",
        "mileage": "Unknown",
        "url": url
    }
    
    try:
        info["title"] = driver.find_element(By.TAG_NAME, "h1").text.strip()
    except:
        pass
    
    try:
        price_elem = driver.find_element(By.CSS_SELECTOR, "#__next > main > div.d-none.d-lg-block.container > div.row > div.col-12.col-lg-5.cars-for-sale-detail_sticky-section__qRZ9x > div > div > div.CarInformation_price-section__GEoOu > div.CarInformation_price-value__JnQJY")
        numbers = re.findall(r'[\d,]+', price_elem.text)
        if numbers:
            info["price"] = format_price(numbers[0].replace(',', ''))
    except:
        pass
    
    try:
        info["color"] = driver.find_element(By.CSS_SELECTOR, "#__next > main > div.d-none.d-lg-block.container > div.row > div.col-12.col-lg-7 > div > div.mt-4 > div.CarTechnicalDetails_car-details__wrapper__newXo > div:nth-child(4) > div.CarTechnicalDetails_car-details__item-subtitle__kHiYG").text.strip()
    except:
        pass
    
    try:
        info["mileage"] = driver.find_element(By.CSS_SELECTOR, "#__next > main > div.d-none.d-lg-block.container > div.row > div.col-12.col-lg-7 > div > div.mt-4 > div.CarTechnicalDetails_car-details__wrapper__newXo > div:nth-child(3) > div.CarTechnicalDetails_car-details__item-subtitle__kHiYG").text.strip()
    except:
        pass
    
    try:
        info["location"] = driver.find_element(By.CSS_SELECTOR, "#__next > main > div.d-none.d-lg-block.container > div.row > div.col-12.col-lg-7 > div > div.mt-4 > div.CarTechnicalDetails_car-details__wrapper__newXo > div:nth-child(8) > div.CarTechnicalDetails_car-details__item-subtitle__kHiYG").text.strip()
    except:
        pass
    
    return info

# ==================================================
# Get all ad links (faster - no scroll)
# ==================================================
def get_all_links():
    links = []
    try:
        # فقط لینک‌های قابل مشاهده رو بگیر (بدون اسکرول اضافی)
        all_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/cars-for-sale/']")
        
        for link in all_links:
            href = link.get_attribute("href")
            if href and re.search(r'/cars-for-sale/[a-zA-Z0-9-]+/[a-zA-Z0-9-]+/\d+/$', href):
                if href not in links:
                    links.append(href)
        return links
    except Exception as e:
        print(f"[ERROR] Getting links: {e}")
        return []

# ==================================================
# Main crawler
# ==================================================
try:
    print("[INFO] Going to Hamrah Mechanic...")
    driver.get("https://www.hamrah-mechanic.com/cars-for-sale/?kmStatus=2")
    time.sleep(5)
    
    post_links = get_all_links()
    print(f"[INFO] Found {len(post_links)} ads in total")
    
    # برای ریست شدن id بعد از clear
    db.execute(text("ALTER SEQUENCE ads_id_seq RESTART WITH 1"))
    db.commit()
    
    new_count = 0
    duplicate_count = 0
    
    for i, post_url in enumerate(post_links):
        print(f"\n--- {i+1}/{len(post_links)}. Processing ---")
        
        if db.query(AdModel).filter(AdModel.url == post_url).first():
            duplicate_count += 1
            print("[SKIP] Already exists")
            continue
        
        try:
            driver.get(post_url)
            time.sleep(2)
            
            info = extract_ad_info(driver, post_url)
            
            print(f"Title: {info['title'][:50]}")
            print(f"Price: {info['price']}")
            print(f"Color: {info['color']}")
            print(f"Location: {info['location']}")
            print(f"Mileage: {info['mileage']}")
            
            ad = AdModel(
                title=info["title"],
                price=info["price"],
                color=info["color"],
                location=info["location"],
                mileage=info["mileage"],
                url=info["url"]
            )
            db.add(ad)
            db.commit()
            new_count += 1
            print("[OK] Saved to database (NEW)")
            
        except Exception as e:
            print(f"[ERROR] {e}")
            db.rollback()
    
    print(f"\n[DONE] === SUMMARY ===")
    print(f"New ads saved: {new_count}")
    print(f"Duplicate ads: {duplicate_count}")
    print(f"Total ads in database: {db.query(AdModel).count()}")

finally:
    db.close()
    driver.quit()
    print("[INFO] Browser closed")