# MyPustak Full Stack Developer – Coding Challenge

A minimal **Post Management Application** built with **FastAPI (backend)** and **React.js with TypeScript (frontend)**.

---

# 🚀 Features

* View all posts
* Create new posts
* Delete posts
* Loading and error states
* Responsive UI
* TypeScript support

---

# 🛠 Tech Stack

**Backend**

* FastAPI
* Python 3.8+
* In-memory storage

**Frontend**

* React.js 18
* TypeScript
* CSS3
* Fetch API

---

# 📦 Setup Instructions

## Prerequisites

* Python 3.8+
* Node.js 14+
* npm

---

## 1️⃣ Backend

```bash
cd backend
pip install -r requirements.txt
python main.py
```

Backend runs at:

```
http://localhost:8000
```

API documentation:

```
http://localhost:8000/docs
```

---

## 2️⃣ Frontend

```bash
cd frontend
npm install
npm start
```

Frontend runs at:

```
http://localhost:3000
```

---

# 📝 API Endpoints

| Method | Endpoint    | Description       |
| ------ | ----------- | ----------------- |
| GET    | /posts      | Fetch all posts   |
| POST   | /posts      | Create a new post |
| DELETE | /posts/{id} | Delete a post     |

---

# 📂 Project Structure

```
mypustak-fullstack-challenge/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── App.css
│   │   └── types.ts
│   │
│   └── package.json
│
└── README.md
```

---
