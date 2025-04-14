# 🌸 Iris ML API with FastAPI

This project is a **FastAPI-based ML pipeline** that predicts Iris flower species using a trained Scikit-learn model.  
It includes modular route handling, request/response validation, logging, testing, Docker support, and is deployed live on Render.

---

## 🧠 Features

- 🚀 FastAPI for high-performance API
- 🧪 Machine Learning model (Logistic Regression)
- 🧾 Pydantic schema validation
- 🧱 Modular architecture (routes, services, schemas)
- 🐳 Dockerized for easy deployment
- 🧪 Pytest-based unit testing
- 🪵 Logging & Error Handling
- ☁️ Deployed with [Render](https://render.com)

---

## 🌍 Live Demo

Test the deployed API here:  
🔗 [https://iris-ml-api.onrender.com/docs](https://iris-ml-api.onrender.com/docs)

---

## 🛠️ Local Setup

### 🧾 Step 1: Clone the Repository

```bash
git clone https://github.com/chanjali11/iris-ml-api.git
cd iris-ml-a##

```

## 🐳 Docker Instructions
### 📦 Step 2: Build the Docker Image

```bash
docker build -t iris-api .
```
### 🐳 Step 3: Run the Docker Container

```bash
docker run -d -p 8000:8000 --name iris-api-container iris-api
```
### 🌐 Step 4: Access the API Docs
Open your browser and visit:
📄 http://localhost:8000/docs

## ☁️ Deployment
This project is deployed using Render. Render automatically detects the Dockerfile and runs your app.

## 📚 API Endpoints

| Method | Endpoint        | Description                    |
|--------|-----------------|--------------------------------|
| GET    | /               | Health check (optional)        |
| POST   | /predict        | Predict Iris species           |
| GET    | /logs           | Retrieve logs (if enabled)     |

Use the Swagger UI at `/docs` to interact with them.



## 📁 Project Structure
```iris-ml-api/
│
├── app/
│   ├── routes/
│   ├── services/
│   ├── schemas/
│   ├── middleware/
│   └── models/
│
├── tests/
├── logs/
├── Dockerfile
├── requirements.txt
└── README.md
```


## 🧠 Built With
FastAPI

Scikit-learn

Docker

Render

### ⭐️ Show Some Love
If you like this project, give it a ⭐ on GitHub!
