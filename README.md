# 🧠 DocuBrain - Smart Document OCR API

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0-092E20?style=for-the-badge&logo=django&logoColor=white)
![Celery](https://img.shields.io/badge/Celery-Async-37814A?style=for-the-badge&logo=celery&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-Broker-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Tesseract](https://img.shields.io/badge/Tesseract-OCR-blue?style=for-the-badge)

> **Enterprise-grade Asynchronous OCR Microservice**. 
> Uploads documents, processes them in the background using Celery workers, and extracts structured data (PII, Dates) using an intelligent parsing engine.

---

## 🏗️ System Architecture

This project implements an **Event-Driven Architecture** to handle heavy image processing without blocking the main API thread.

1.  **Client** uploads file -> **Django API** (Saves file, pushes Job ID to Redis).
2.  **Redis** acts as the Message Broker.
3.  **Celery Worker** picks up the job -> Runs **Tesseract OCR**.
4.  **Parser Engine** (Regex) extracts structured data (Aadhaar, PAN, Email).
5.  **Client** polls `/status/` endpoint -> Gets final JSON result.

---

## 🚀 Key Features

* ⚡ **Async Processing**: Zero-blocking uploads using Celery & Redis.
* 👁️ **Optical Character Recognition (OCR)**: Integrates `Tesseract 5` engine to read text from Images/PDFs.
* 🧠 **Intelligent Parsing**: Custom Regex engine extracts **Aadhaar Numbers**, **PAN Cards**, **Dates**, and **Emails** automatically.
* 🔄 **Polling & Status API**: Dedicated endpoints for frontend clients to check job progress (`pending` -> `processing` -> `completed`).
* 🐳 **Scalable**: Designed to run in Docker containers (Worker and API scale independently).

---

## 🛠️ Tech Stack

* **Backend:** Django 5, Django REST Framework
* **Async Task Queue:** Celery 5
* **Message Broker:** Redis
* **OCR Engine:** Tesseract-OCR
* **Image Processing:** Pillow (PIL)
* **Database:** SQLite (Dev) / PostgreSQL (Prod)

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/documents/` | Upload a file (Starts Async Job) |
| `GET` | `/api/documents/{id}/status/` | Check if OCR is finished |
| `GET` | `/api/documents/{id}/result/` | Get Extracted Text & Structured JSON |

---

## 🏁 Installation & Setup

### 1. Prerequisites
* **Redis** (Must be running on port 6379)
* **Tesseract-OCR** (Installed on your machine)

### 2. Clone Repository
git clone [https://github.com/YOUR_USERNAME/docubrain-ocr.git](https://github.com/YOUR_USERNAME/docubrain-ocr.git)
cd docubrain-ocr

### 3. Install Dependencies

python -m venv venv
# Activate venv
pip install -r requirements.txt


### 4. Configuration

If you are on Windows, verify your Tesseract path in `documents/tasks.py`:

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

### 5. Run the System

You need **two** terminals running simultaneously:

**Terminal 1: The API Server**

python manage.py migrate
python manage.py runserver

**Terminal 2: The Celery Worker**

# Windows
celery -A config worker -l info --pool=solo

# Mac/Linux
celery -A config worker -l info

### 6. Test It

* Upload an image via Postman to `http://127.0.0.1:8000/api/documents/`.
* Watch the Celery terminal process the job!

---

*Built with ❤️ by Dhruvit Patel*

---
