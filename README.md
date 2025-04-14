# Iris ML API 🌸

A FastAPI-based machine learning API for Iris flower classification, complete with Docker containerization and unit tests.

## 🚀 Features

- FastAPI backend
- Iris classification with a trained ML model
- Dockerized for easy deployment
- Unit tests with pytest
- Logging and error handling

## 🧪 How to Run (Locally)

```bash
git clone https://github.com/chanjali11/iris-ml-api.git
cd iris-ml-api
docker build -t iris-api .
docker run -d -p 8000:8000 iris-api
```
