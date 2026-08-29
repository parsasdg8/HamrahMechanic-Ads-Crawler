# -*- coding: utf-8 -*-

# ==================================================
# کتابخانه های مورد نیاز
# ==================================================
import sys
import requests
import webbrowser
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QMessageBox
)

from PySide6.QtCore import Qt, QTimer


# ==================================================
# آدرس های API
# ==================================================
API_URL = "http://127.0.0.1:8000/api/ads"      # دریافت لیست آگهی‌ها
STATUS_URL = "http://127.0.0.1:8000/api/status" # بررسی وضعیت سرور
CLEAR_URL = "http://127.0.0.1:8000/api/clear"   # خالی کردن دیتابیس


# ==================================================
# کلاس اصلی پنجره
# ==================================================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # تنظیمات اولیه پنجره
        self.setWindowTitle("همراه مکانیک - آگهی‌ها")
        self.setMinimumSize(900, 500)   # حداقل اندازه
        self.resize(1380, 650)          # اندازه پیش فرض
        
        # استایل
        self.setStyleSheet("""
            QMainWindow { 
                background-color: #2b2b2b; 
            }
            QTableWidget {
                background-color: #1e1e1e;
                color: #c0c0c0;
                gridline-color: #3d3d3d;
                font-size: 13px;
            }
            QTableWidget::item:hover {
                background-color: #34495E;
            }
            QTableWidget::item:selected {
                background-color: #34495E;
            }
            QHeaderView::section {
                background-color: #252525;
                color: #e0e0e0;
                padding: 8px;
                font-weight: bold;
                border: none;
            }
            QPushButton {
                background-color: #3d3d3d;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 12px;
            }
            QPushButton#clearBtn { 
                background-color: #8b3a3a; 
            }
            QLabel { 
                color: #c0c0c0; 
            }
        """)
        
        # ویجت مرکزی و layout اصلی
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(8, 8, 8, 8)  # پدینگ کوچک
        layout.setSpacing(8)
        
        # ========== خط 1: وضعیت اتصال و تعداد آگهی‌ها ==========
        top_bar = QHBoxLayout()
        
        # تعداد آگهی‌ها (سمت چپ)
        self.count_label = QLabel("0 آگهی")
        top_bar.addWidget(self.count_label)
        
        # فاصله بین دو بخش
        top_bar.addStretch()
        
        # وضعیت اتصال به سرور و دیتابیس (سمت راست)
        self.status_label = QLabel("🔴 قطع")
        top_bar.addWidget(self.status_label)
        
        layout.addLayout(top_bar)
        
        # ========== خط 2: جدول نمایش آگهی‌ها ==========
        self.table = QTableWidget()
        
        # تنظیمات جدول
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)  # غیرفعال کردن ویرایش
        self.table.setSelectionBehavior(QTableWidget.SelectRows) # انتخاب کامل سطر
        self.table.setAlternatingRowColors(True)                # رنگ متناوب سطرها
        self.table.verticalHeader().setVisible(False)           # مخفی کردن شمارنده پیشفرض
        
        # تعریف ستون‌ها (7 ستون)
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["#", "عنوان", "قیمت", "رنگ", "محل بازدید", "کارکرد", "لینک"])
        
        # تنظیم عرض ستون‌ها
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setColumnWidth(0, 60)   # شماره
        self.table.setColumnWidth(1, 350)  # عنوان
        self.table.setColumnWidth(2, 230)  # قیمت
        self.table.setColumnWidth(3, 110)   # رنگ
        self.table.setColumnWidth(4, 230)  # محل بازدید
        self.table.setColumnWidth(5, 210)  # کارکرد
        # ستون 6 (لینک) خودکار کشیده میشه
        
        layout.addWidget(self.table)
        
        # ========== خط 3: دکمه‌های عملیاتی ==========
        btn_bar = QHBoxLayout()
        
        # دکمه دریافت اطلاعات
        self.refresh_btn = QPushButton("🔄 دریافت اطلاعات")
        self.refresh_btn.clicked.connect(self.load_data)
        btn_bar.addWidget(self.refresh_btn)
        
        # دکمه خالی کردن دیتابیس
        self.clear_btn = QPushButton("🗑️ خالی کردن")
        self.clear_btn.setObjectName("clearBtn")
        self.clear_btn.clicked.connect(self.clear_database)
        btn_bar.addWidget(self.clear_btn)
        
        # فاصله به سمت راست
        btn_bar.addStretch()
        
        layout.addLayout(btn_bar)
        
        # ========== خط 4: وضعیت پایین صفحه ==========
        self.bottom_label = QLabel("آماده | برای کپی: Ctrl+C")
        self.bottom_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.bottom_label)
        
        # تایمر برای بررسی خودکار وضعیت سرور
        self.timer = QTimer()
        self.timer.timeout.connect(self.check_status)
        self.timer.start(5000)  # هر 5 ثانیه
        
        # بارگذاری اولیه
        self.check_status()
        self.load_data()


        # ========== فوتر ==========

        footer = QLabel(
            '© 2026 Car Ads Crawler | '
            '<a href="https://github.com/parsasdg8" '
            'style="color:#6ea8fe; text-decoration:none;">GitHub: parsasdg8</a>'
        )

        footer.setOpenExternalLinks(True)
        footer.setAlignment(Qt.AlignCenter)

        layout.addWidget(footer)
            
    
    # ==================================================
    # تابع بررسی وضعیت اتصال به سرور
    # ==================================================
    def check_status(self):
        try:
            r = requests.get(STATUS_URL, timeout=3)
            if r.status_code == 200:
                data = r.json()
                count = data.get('count', 0)
                self.count_label.setText(f"{count} آگهی")
                self.status_label.setText("🟢 متصل")
            else:
                self.status_label.setText("🟡 خطا")
        except:
            self.status_label.setText("🔴 قطع")
    
    
    # ==================================================
    # تابع دریافت و نمایش اطلاعات
    # ==================================================
    def load_data(self):
        try:
            # غیرفعال کردن دکمه در حین دریافت
            self.refresh_btn.setEnabled(False)
            self.bottom_label.setText("در حال دریافت...")
            
            # درخواست به سرور
            r = requests.get(API_URL, timeout=10)
            
            if r.status_code == 200:
                data = r.json()
                self.table.setRowCount(0)  # پاک کردن جدول
                
                if not data:
                    self.bottom_label.setText("دیتابیس خالی است")
                    return
                
                # تنظیم تعداد سطرها
                self.table.setRowCount(len(data))
                
                # پر کردن جدول
                for i, item in enumerate(data):
                    # ستون 0: شماره ردیف
                    num_item = QTableWidgetItem(str(i + 1))
                    num_item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(i, 0, num_item)
                    
                    # ستون 1: عنوان
                    title_item = QTableWidgetItem(str(item.get("title", "نامشخص")))
                    title_item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(i, 1, title_item)
                    
                    # ستون 2: قیمت
                    price_item = QTableWidgetItem(str(item.get("price", "نامشخص")))
                    price_item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(i, 2, price_item)
                    
                    # ستون 3: رنگ
                    color_item = QTableWidgetItem(str(item.get("color", "نامشخص")))
                    color_item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(i, 3, color_item)
                    
                    # ستون 4: محل بازدید
                    location_item = QTableWidgetItem(str(item.get("location", "نامشخص")))
                    location_item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(i, 4, location_item)
                    
                    # ستون 5: کارکرد
                    mileage_item = QTableWidgetItem(str(item.get("mileage", "نامشخص")))
                    mileage_item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(i, 5, mileage_item)
                    
                    # ستون 6: دکمه لینک (آبی کمرنگ - بدون هاور)
                    url = item.get("url", "")
                    if url:
                        btn = QPushButton("🔗 مشاهده آگهی")
                        btn.setCursor(Qt.PointingHandCursor)
                        btn.setStyleSheet("background-color: #1B3B6F;padding: 4px 8px; border-radius: 3px;margin: 7px 20px ;max-width:100px; ")
                        self.table.setCellWidget(i, 6, btn)
                        btn.clicked.connect(lambda checked, u=url: webbrowser.open(u))
                    else:
                        no_link = QTableWidgetItem("-")
                        no_link.setTextAlignment(Qt.AlignCenter)
                        self.table.setItem(i, 6, no_link)
                    
                    # تنظیم ارتفاع هر سطر
                    self.table.setRowHeight(i, 45)
                
                # به روز رسانی وضعیت
                self.bottom_label.setText(f"{len(data)} آگهی دریافت شد | برای کپی: Ctrl+C")
                self.count_label.setText(f"{len(data)} آگهی")
                
        except Exception as e:
            self.bottom_label.setText(f"خطا: {str(e)[:40]}")
        finally:
            self.refresh_btn.setEnabled(True)
            self.check_status()



    
    
    # ==================================================
    # تابع خالی کردن دیتابیس
    # ==================================================
    def clear_database(self):
        reply = QMessageBox.question(self, "تأیید", "آیا از خالی کردن دیتابیس مطمئن هستید؟",
                                      QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            try:
                requests.post(CLEAR_URL, timeout=10)
                self.load_data()
                QMessageBox.information(self, "موفق", "دیتابیس خالی شد")
            except:
                QMessageBox.critical(self, "خطا", "سرور در دسترس نیست")


# ==================================================
# اجرای برنامه
# ==================================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())