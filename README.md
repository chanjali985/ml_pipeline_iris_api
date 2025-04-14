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
cd iris-ml-api
docker build -t iris-api .
docker run -d -p 8000:8000 iris-api
```
