# Offer API

A simple FastAPI service that returns a list of offers from a JSON file.

## 🚀 Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API URL:

```
GET http://localhost:8000/offers
```

## ☁️ Deploy to Render (FREE)

1. Push this project to GitHub
2. Go to https://render.com
3. Create "New Web Service"
4. It detects `render.yaml` automatically
5. Deploy 🎉

## 📁 Project Structure

```
offer_api/
│── main.py
│── requirements.txt
│── render.yaml
│── README.md
│
├── routes/
│   └── offers.py
│
├── models/
│   └── offer.py
│
└── sample_data/
    └── offers.json
```

## 🔗 API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
