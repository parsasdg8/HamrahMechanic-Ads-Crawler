# 🚗 Car Ads Crawler

<p align="center">
  A Python-based car advertisement crawler that collects vehicle listings,
  stores them in a database, provides them through a REST API,
  and displays them in a desktop application.
</p>

<p align="center">
  <a href="README-fa.md">
    <img src="https://img.shields.io/badge/🇮🇷%20نسخه%20فارسی-6ea8fe?style=for-the-badge&labelColor=1e1e1e" alt="Persian README">
  </a>
</p>

---

## 📌 About

**Car Ads Crawler** is a full-stack Python project designed to collect
car advertisements from a target website and make the collected data
available through a REST API.

The project consists of three main parts:

- 🕷️ **Crawler** — Collects car advertisement data
- ⚡ **FastAPI Server** — Provides the collected data through REST API endpoints
- 🖥️ **PySide6 Client** — Displays advertisements in a desktop interface

The collected information is stored in a database and can then be retrieved
and displayed by the client application.

---

## 🏗️ Project Architecture

```text
                    ┌─────────────────┐
                    │  Target Website │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │     Crawler     │
                    │    Selenium     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    Database     │
                    │   PostgreSQL    │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │   FastAPI API   │
                    │      Server     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │   PySide6       │
                    │     Client      │
                    └─────────────────┘
✨ Features
🕷️ Automated car advertisement crawling
🚗 Collects vehicle information such as:
Title
Price
Color
Location
Mileage
Advertisement URL
🗄️ Database storage
⚡ FastAPI REST API
🖥️ Desktop GUI built with PySide6
🔄 Refresh advertisement data
📊 Display the number of available advertisements
🟢 Server/database connection status
🗑️ Clear database functionality
🔗 Open original advertisement directly from the client
🌙 Dark desktop interface
🔐 Environment variable support for sensitive configuration
🛠️ Technologies
Technology	Purpose
Python	Main programming language
Selenium	Web crawling
FastAPI	REST API server
Uvicorn	ASGI server
SQLAlchemy	Database ORM
PostgreSQL	Database
Requests	HTTP requests
PySide6	Desktop GUI
python-dotenv	Environment variable management
🚀 Installation
1. Clone the repository
git clone https://github.com/parsasdg8/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY

Replace YOUR-REPOSITORY with the actual repository name.

2. Create a virtual environment

It is recommended to use a virtual environment.

Windows
python -m venv myenv

Activate it:

myenv\Scripts\activate
Linux / macOS
python3 -m venv myenv

Activate it:

source myenv/bin/activate
3. Install dependencies

Install all required Python packages:

pip install -r requirements.txt
🗄️ Database Configuration

The project requires a database connection URL.

For security reasons, the database URL should not be written directly
inside the source code or committed to GitHub.

Instead, create a .env file in the project root.

Create .env
DATABASE_URL=postgresql://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME

For example:

DATABASE_URL=postgresql://postgres:123456@localhost:5432/car_ads

Replace the following values with your own database information:

USERNAME       → Database username
PASSWORD       → Database password
HOST           → Database host
PORT           → Database port
DATABASE_NAME  → Database name
Example
DATABASE_URL=postgresql://postgres:my_password@localhost:5432/car_ads

⚠️ Never commit your real .env file to GitHub.

The repository includes .env.example as a template.

You can copy it:

copy .env.example .env

Then edit .env and add your own database URL.

🐘 PostgreSQL Setup

Make sure PostgreSQL is installed and running on your system.

Create a database for the project.

For example:

Database Name: car_ads
Username: postgres
Port: 5432

Your .env file could then contain:

DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/car_ads

Replace YOUR_PASSWORD with your PostgreSQL password.

🕷️ Running the Crawler

The crawler must be executed before starting the API server.

The crawler collects advertisement information and stores it in the database.

Run the crawler using the appropriate crawler file:

python crawler.py

The exact command may differ depending on the project structure.

After the crawler finishes, the collected advertisements should be available
in the database.

⚡ Running the FastAPI Server

After the database has been populated, start the API server.

For example:

uvicorn main:app --reload

The server should normally be available at:

http://127.0.0.1:8000

FastAPI documentation is available at:

http://127.0.0.1:8000/docs
🖥️ Running the Client

After the FastAPI server is running, start the PySide6 desktop client.

For example:

python client.py

The client connects to:

http://127.0.0.1:8000

and retrieves the advertisements through the API.

🔄 Recommended Execution Order

The correct order for running the complete application is:

1️⃣ Start PostgreSQL
        ↓
2️⃣ Configure .env
        ↓
3️⃣ Run Crawler
        ↓
4️⃣ Start FastAPI Server
        ↓
5️⃣ Start PySide6 Client
In short:
python crawler.py

Then:

uvicorn main:app --reload

Then, in another terminal:

python client.py
🔌 API Endpoints

The client communicates with the FastAPI server using the following endpoints:

Endpoint	Method	Description
/api/ads	GET	Retrieve advertisements
/api/status	GET	Check server/database status
/api/clear	POST	Clear the database
Get advertisements
GET /api/ads
Check status
GET /api/status
Clear database
POST /api/clear
📋 Advertisement Data

Each advertisement may contain information similar to:

{
  "title": "Example Car",
  "price": "1,500,000,000",
  "color": "White",
  "location": "Tehran",
  "mileage": "80,000 km",
  "url": "https://example.com/ad/123"
}
📁 Project Structure

A typical project structure looks like this:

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

The actual structure may vary depending on the project files.

🔐 Environment Variables

The project uses python-dotenv to load environment variables.

Example:

DATABASE_URL=postgresql://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME

Do not commit:

.env

to the repository.

Your .gitignore should contain:

.env
myenv/
venv/
.venv/
__pycache__/
*.pyc
⚠️ Important Notes
Selenium

Make sure the required browser and Selenium configuration are available
on your system.

Database

The PostgreSQL server must be running before starting the application.

Execution order

Do not start the client before the FastAPI server is running.

The recommended order is:

Database → Crawler → Server → Client


```

👨‍💻 Author

Parsa Sadeghi

GitHub:


<a href="https://github.com/parsasdg8"> <img src="https://img.shields.io/badge/GitHub-parsasdg8-181717?style=for-the-badge&logo=github" alt="GitHub"> </a>
<a href="https://www.linkedin.com/in/parsa-sadeghi-141a0b389?utm_source=share_via&utm_content=profile&utm_medium=member_android">
  <img src="https://img.shields.io/badge/LinkedIn-Parsa%20Sadeghi-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
</a>

