
****KYC Verification System — Automated Identity Verification****

**(FastAPI + Python ML + Redis + React)**

A full-stack KYC automation platform with OCR, Face Matching, and Liveness Detection to prevent identity fraud and speed up verification workflows.

---

#  Problem Statement

Traditional KYC verification is:

* Slow and manual
* Error-prone
* Vulnerable to fake documents
* Not scalable
* Unable to detect spoofed selfies or edited ID cards

This results in **fraud, delays, and high operational costs**.

---

#  Solution Overview

This project implements a **complete automated KYC pipeline**:

* **OCR** extracts text from ID documents
* **Face Matching** ensures the user selfie matches the ID photo
* **Liveness Detection** prevents spoof attacks
* **Redis Job Queue** scales ML tasks
* **FastAPI Backend** handles submissions & results
* **React Frontend** provides user dashboard & admin panel

---

#  System Architecture Diagram

```
               ┌──────────────────┐
               │     Frontend     │
               │  (React + Vite)  │
               └───────┬──────────┘
                       │ 1. Submit KYC
                       ▼
              ┌─────────────────────┐
              │     FastAPI API     │
              │  Stores DB + Files  │
              └───────┬────────────┘
                      │ 2. Push job
                      ▼
              ┌─────────────────────┐
              │     Redis Queue     │
              └───────┬────────────┘
       (Workers pull) │
                      ▼
        ┌─────────────────────────────┐
        │        ML WORKERS          │
        │  OCR Worker (EasyOCR)      │
        │  Face Worker (DeepFace)    │
        │  Liveness Worker           │
        └───────────┬────────────────┘
                    │ 3. Post results
                    ▼
          ┌──────────────────────────┐
          │     FastAPI Backend      │
          │ Updates DB & Status      │
          └──────────┬──────────────┘
                     │ 4. View status
                     ▼
           ┌────────────────────────┐
           │  User/Admin Dashboard  │
           └────────────────────────┘
```

---

# KYC Verification Flowchart

```
                     ┌────────────────────┐
                     │  User Uploads KYC  │
                     └─────────┬──────────┘
                               ▼
                     ┌────────────────────┐
                     │ Backend Saves Data │
                     └─────────┬──────────┘
                               ▼
                     ┌────────────────────┐
                     │ Push Job to Redis  │
                     └─────────┬──────────┘
                               ▼
                  ┌──────────────────────────┐
                  │ ML Worker Pulls Job      │
                  │ - OCR                    │
                  │ - Face Match             │
                  │ - Liveness Detection     │
                  └──────────┬──────────────┘
                             ▼
                   ┌────────────────────────┐
                   │ Worker Sends Result    │
                   │ Back to Backend        │
                   └──────────┬─────────────┘
                              ▼
                    ┌──────────────────────┐
                    │ Backend Updates DB   │
                    └──────────┬───────────┘
                               ▼
                   ┌────────────────────────┐
                   │ User Checks Status     │
                   └────────────────────────┘
```

---

#  Project Structure

```
KYC-PROJECT/
   backend/
      app/
         main.py
         routes.py
         models.py
         schemas.py
         crud.py
         db.py
         config.py
      uploads/
      requirements.txt
   ml/
      face_worker.py
      ocr_worker.py
      face_match.py
      liveness.py
      ocr.py
      requirements.txt
   frontend/
      src/
      public/
      package.json
   README.md

```

---

#  Backend Features (FastAPI)

* File Upload Handling
* Database storage
* Redis Queue publisher
* Worker result endpoint
* Status retrieval endpoint

---

#  ML Worker Features

### OCR Worker (EasyOCR)

✔ Extract text from ID cards
✔ Preprocess input images

### Face Matching Worker (DeepFace)

✔ Embedding-based face comparison
✔ Similarity score (0–1)

### Liveness Detection Worker

✔ Uses Mediapipe FaceMesh
✔ Detects printed/spoofed photos
✔ EAR (Eye Aspect Ratio)
✔ Facial geometry checks

---

# Frontend Features (React)

* Upload KYC Form
* Status Check Page
* Admin Dashboard
* Responsive UI
* Modern Tailwind design

---

# Running the Project

You need **3 terminals** running at the same time.

---

## **1️. Backend**

```
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Runs at → **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## **2️. ML Workers**

```
cd ml
pip install -r requirements.txt
```

### Run OCR Worker

```
python ocr_worker.py
```

### Run Face Worker

```
python face_worker.py
```

---

## **3️. Redis Server**

```
redis-server
```

---

## **4. Frontend**

```
cd frontend
npm install
npm run dev
```
<img width="877" height="920" alt="Screenshot 2025-12-10 161622" src="https://github.com/user-attachments/assets/452a66f9-491f-419d-88d7-a7401e2baad6" />

<img width="842" height="901" alt="Screenshot 2025-12-10 161635" src="https://github.com/user-attachments/assets/a9af3734-7f27-4624-94de-657a4bd9b9c3" />

<img width="905" height="847" alt="Screenshot 2025-12-10 161646" src="https://github.com/user-attachments/assets/910b11c5-231c-4ee9-9ddd-07b61bd97d20" />

Runs at → **[http://127.0.0.1:5173](http://127.0.0.1:5173)**



---

#  API Endpoints

| Method | Endpoint           | Description             |
| ------ | ------------------ | ----------------------- |
| POST   | `/submit`          | Upload KYC data         |
| GET    | `/submission/{id}` | Check KYC status        |
| POST   | `/worker/result`   | ML worker sends results |

---

# Technologies Used

* **FastAPI**
* **SQLAlchemy**
* **Redis Queue**
* **Python ML (EasyOCR, DeepFace, Mediapipe)**
* **React + Vite + TailwindCSS**
* **SQLite**

---

#  Final Outcome

This system:

* Automates KYC verification
* Reduces fraud
* Speeds up processing
* Uses production-grade architecture
* Is perfect for academic + real-world use

---

#  Author

**Mamoni Sheikh**
*KYC Verification Project — 2025*
