
# 🚗 خزنده آگهی خودرو

<p align="center">
  یک پروژه پایتونی برای جمع‌آوری آگهی‌های خودرو،
  ذخیره اطلاعات در دیتابیس،
  ارائه اطلاعات از طریق REST API
  و نمایش آن‌ها در یک برنامه دسکتاپ
</p>

<p align="center">
  <a href="README.md">
    <img src="https://img.shields.io/badge/🇬🇧%20English%20README-6ea8fe?style=for-the-badge&labelColor=1e1e1e" alt="English README">
  </a>
</p>

---

## 📌 درباره پروژه

**Car Ads Crawler** یک پروژه پایتونی برای جمع‌آوری اطلاعات آگهی‌های خودرو
از یک وب‌سایت هدف است.

اطلاعات جمع‌آوری‌شده در دیتابیس ذخیره می‌شوند و سپس توسط یک
**REST API** در اختیار برنامه کلاینت قرار می‌گیرند.

این پروژه از سه بخش اصلی تشکیل شده است:

- 🕷️ **Crawler** — جمع‌آوری اطلاعات آگهی‌ها
- ⚡ **FastAPI Server** — ارائه اطلاعات از طریق API
- 🖥️ **PySide6 Client** — نمایش آگهی‌ها در برنامه دسکتاپ

---

# 🏗️ معماری پروژه

```text
                 ┌──────────────────┐
                 │     وب‌سایت هدف    │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │     Crawler      │
                 │     Selenium     │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │     Database     │
                 │    PostgreSQL    │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │   FastAPI API    │
                 │      Server      │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │   PySide6 Client │
                 └──────────────────┘
✨ امکانات
🕷️ جمع‌آوری خودکار آگهی‌های خودرو
🚗 دریافت اطلاعات خودرو شامل:
عنوان
قیمت
رنگ
محل بازدید
کارکرد
لینک آگهی
🗄️ ذخیره اطلاعات در دیتابیس
⚡ REST API با FastAPI
🖥️ رابط گرافیکی دسکتاپ با PySide6
🔄 دریافت مجدد اطلاعات
📊 نمایش تعداد آگهی‌ها
🟢 نمایش وضعیت اتصال به سرور و دیتابیس
🗑️ امکان خالی کردن دیتابیس
🔗 باز کردن مستقیم لینک آگهی
🌙 رابط کاربری دارک
🔐 استفاده از متغیرهای محیطی برای اطلاعات حساس
🛠️ تکنولوژی‌های استفاده‌شده
تکنولوژی	کاربرد
Python	زبان اصلی پروژه
Selenium	Web Crawling
FastAPI	ساخت REST API
Uvicorn	اجرای FastAPI
SQLAlchemy	ارتباط با دیتابیس
PostgreSQL	دیتابیس
Requests	ارسال درخواست‌های HTTP
PySide6	ساخت برنامه دسکتاپ
python-dotenv	مدیریت متغیرهای محیطی
🚀 نصب و راه‌اندازی
1. دریافت پروژه

ابتدا Repository را Clone کنید:

git clone https://github.com/parsasdg8/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY

به جای YOUR-REPOSITORY نام واقعی Repository را قرار دهید.

2. ساخت Virtual Environment

پیشنهاد می‌شود پروژه را داخل یک محیط مجازی اجرا کنید.

Windows
python -m venv myenv

فعال‌سازی:

myenv\Scripts\activate
Linux / macOS
python3 -m venv myenv

فعال‌سازی:

source myenv/bin/activate
3. نصب کتابخانه‌ها

تمام وابستگی‌های پروژه در requirements.txt قرار دارند.

برای نصب:

pip install -r requirements.txt
🗄️ تنظیم Database URL

پروژه برای ذخیره آگهی‌ها به دیتابیس نیاز دارد.

Database URL را مستقیماً داخل کد قرار ندهید و آن را در GitHub منتشر نکنید.

در مسیر اصلی پروژه یک فایل به نام:

.env

بسازید.

سپس:

DATABASE_URL=postgresql://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME

برای مثال:

DATABASE_URL=postgresql://postgres:123456@localhost:5432/car_ads

مقادیر زیر را با اطلاعات دیتابیس خودتان جایگزین کنید:

USERNAME       → نام کاربری دیتابیس
PASSWORD       → رمز عبور دیتابیس
HOST           → آدرس سرور دیتابیس
PORT           → پورت دیتابیس
DATABASE_NAME  → نام دیتابیس

مثلاً:

DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/car_ads
🐘 تنظیم PostgreSQL

ابتدا مطمئن شوید PostgreSQL روی سیستم نصب و اجرا شده است.

یک دیتابیس برای پروژه ایجاد کنید.

مثلاً:

Database Name: car_ads
Username: postgres
Port: 5432

سپس Database URL را در .env قرار دهید:

DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/car_ads

به جای YOUR_PASSWORD رمز عبور PostgreSQL خودتان را قرار دهید.

🕷️ اجرای Crawler

Crawler باید قبل از Server اجرا شود.

Crawler اطلاعات آگهی‌ها را از وب‌سایت دریافت کرده و
در دیتابیس ذخیره می‌کند.

مثلاً:

python crawler.py

پس از پایان اجرای Crawler، اطلاعات آگهی‌ها در دیتابیس قرار می‌گیرند.

نام فایل Crawler ممکن است با توجه به ساختار نهایی پروژه متفاوت باشد.

⚡ اجرای FastAPI Server

بعد از اینکه اطلاعات داخل دیتابیس قرار گرفتند،
FastAPI Server را اجرا کنید.

مثلاً:

uvicorn main:app --reload

سرور معمولاً روی آدرس زیر اجرا می‌شود:

http://127.0.0.1:8000

مستندات API نیز از طریق این آدرس قابل مشاهده است:

http://127.0.0.1:8000/docs
🖥️ اجرای Client

بعد از اجرای FastAPI Server، برنامه دسکتاپ را اجرا کنید.

مثلاً:

python client.py

Client به FastAPI Server متصل شده و اطلاعات آگهی‌ها را دریافت می‌کند.

🔄 ترتیب صحیح اجرای پروژه

برای اجرای کامل پروژه، مراحل زیر را به ترتیب انجام دهید:

1️⃣ اجرای PostgreSQL
        ↓
2️⃣ تنظیم .env و Database URL
        ↓
3️⃣ اجرای Crawler
        ↓
4️⃣ اجرای FastAPI Server
        ↓
5️⃣ اجرای PySide6 Client

به صورت خلاصه:

python crawler.py

سپس:

uvicorn main:app --reload

و در یک Terminal جدید:

python client.py
🔌 API Endpoints

Client از Endpointهای زیر استفاده می‌کند:

Endpoint	Method	توضیحات
/api/ads	GET	دریافت لیست آگهی‌ها
/api/status	GET	بررسی وضعیت سرور و دیتابیس
/api/clear	POST	خالی کردن دیتابیس
دریافت آگهی‌ها
GET /api/ads
بررسی وضعیت
GET /api/status
خالی کردن دیتابیس
POST /api/clear
📋 ساختار اطلاعات آگهی

اطلاعات هر آگهی می‌تواند شامل موارد زیر باشد:

{
  "title": "Example Car",
  "price": "1,500,000,000",
  "color": "White",
  "location": "Tehran",
  "mileage": "80,000 km",
  "url": "https://example.com/ad/123"
}
📁 ساختار پروژه

ساختار کلی پروژه می‌تواند به شکل زیر باشد:

Car-Ads-Crawler/
│
├── crawler/
│   └── ...
│
├── server/
│   └── ...
│
├── client/
│   └── ...
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── README-fa.md

ساختار دقیق ممکن است با توجه به فایل‌های پروژه متفاوت باشد.

🔐 امنیت

برای نگهداری اطلاعات حساس از .env استفاده می‌شود.

مثال:

DATABASE_URL=postgresql://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME

فایل زیر نباید روی GitHub قرار بگیرد:

.env

در .gitignore نیز موارد زیر قرار دهید:

.env
myenv/
venv/
.venv/
__pycache__/
*.pyc

فایل .env.example برای نمایش ساختار مورد نیاز تنظیمات استفاده می‌شود
و می‌تواند داخل Repository قرار بگیرد.

⚠️ نکات مهم
Selenium

برای اجرای Crawler باید Selenium و مرورگر مورد نیاز روی سیستم
به‌درستی تنظیم شده باشند.

PostgreSQL

قبل از اجرای برنامه مطمئن شوید PostgreSQL در حال اجراست.

ترتیب اجرا

Client را قبل از Server اجرا نکنید.

ترتیب صحیح:

Database → Crawler → Server → Client
📄 مجوز

این پروژه با هدف آموزشی و توسعه نرم‌افزاری ایجاد شده است.


### ساختار نهایی Repository

در نهایت بهتره ریشه پروژه‌ات این شکلی باشد:
Car-Ads-Crawler/
│
├── crawler/
├── server/
├── client/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── README-fa.md


```




👨‍💻 سازنده

Parsa Sadeghi

<a href="https://github.com/parsasdg8"> <img src="https://img.shields.io/badge/GitHub-parsasdg8-181717?style=for-the-badge&logo=github" alt="GitHub"> </a>

<a href="<a href="YOUR_LINKEDIN_URL">
  <img src="https://img.shields.io/badge/LinkedIn-Parsa%20Sadeghi-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
</a>">
  <img src="https://img.shields.io/badge/LinkedIn-Parsa%20Sadeghi-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
</a>

