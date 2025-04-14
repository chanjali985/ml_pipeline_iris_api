# 🌸 Iris ML API with FastAPI

This project is a **FastAPI-based ML pipeline** for predicting iris flower species using a trained scikit-learn model. It includes modular route handling, request/response validation, logging, model versioning, and Docker support.

---

## 🧠 Features

- 🚀 FastAPI for high-performance API
- 🧪 Model prediction using trained scikit-learn model
- 🧾 Pydantic-based schema validation
- 🧱 Modular architecture (routes, services, schemas, models)
- 🐳 Dockerized
- 🪵 Logging and Monitoring
- 🚢 Deployed using [Render](https://render.com)

---

## 🌍 Live API

You can test the API live on Render using Swagger UI:  
🔗 [https://iris-ml-api.onrender.com/docs](https://iris-ml-api.onrender.com/docs)

---

## 🛠️ Setup Instructions

### 🧾 Step 1: Clone the Repository

```bash
git clone https://github.com/chanjali11/iris-ml-api.git
cd iris-ml-api
🐳 Docker Instructions
If you're using Docker, start from here 👇

📦 Step 2: Build the Docker Image
bash
Copy
Edit
docker build -t iris-api .
🐳 Step 3: Run the Docker Container
bash
Copy
Edit
docker run -d -p 8000:8000 --name iris-api-container iris-api
🌐 Step 4: Access the API Docs
Once the container is running:

📄 Open your browser and visit:
http://localhost:8000/docs

☁️ Deployment
This project is deployed using Render. Render automatically detects the Dockerfile and runs your app.

🧪 Environment Variables on Render
If needed, add the following environment variables under Render > Environment:

env
Copy
Edit
# Example if using a .env file (not required here, unless you configure secrets)
ENV=production
🧪 API Endpoints
GET /: Health check

POST /predict: Predict iris species from input features

GET /logs: Retrieve logs (if enabled)

📂 Project Structure
pgsql
Copy
Edit
iris-ml-api/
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
🧑‍💻 Author
👩‍💻 Anjali Chandel

🧠 Credits
FastAPI

Scikit-learn

Docker

Render

⭐️ Show some love
If you like this project, give it a ⭐ on GitHub!

vbnet
Copy
Edit

Let me know if you'd like to add badges (like `Docker`, `FastAPI`, `Deployed on Render`) at the top — they look cool on your resume too!







