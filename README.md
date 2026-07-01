# AgriVision AI — Plant Disease Classifier

An end-to-end plant disease detection app using EfficientNet trained on the PlantVillage dataset.

**38 disease classes · 14 plant species**

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Model | EfficientNet (Keras 3) |
| Communication | REST API |

---

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI entry point
│   │   ├── routes.py         # /health  /predict  /generate-report
│   │   ├── config.py         # Paths, class names
│   │   ├── model_loader.py   # Load model once at startup (+ HuggingFace download)
│   │   ├── preprocessing.py  # CLAHE + HSV pipeline (from notebook)
│   │   ├── inference.py      # Prediction logic
│   │   ├── pdf_generator.py  # AgriVision PDF report
│   │   ├── disease_info.py   # Descriptions, treatments, prevention
│   │   ├── schemas.py        # Pydantic models
│   │   └── utils.py
│   ├── models/               # Place model.keras here (not committed to git)
│   ├── requirements.txt
│   ├── Procfile              # Render deployment
│   └── render.yaml
├── frontend/
│   ├── app.py                # Streamlit UI
│   ├── api.py                # HTTP calls (reads BACKEND_URL env var)
│   ├── utils.py
│   └── requirements.txt
├── .streamlit/
│   └── config.toml
├── diagnostic_pipeline.ipynb
├── train_classifier.ipynb
└── .gitignore
```

---

## Run Locally

### Backend
```bash
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
> Place `model.keras` in `backend/models/` before starting.

### Frontend
```bash
cd frontend
streamlit run app.py
```
Open http://localhost:8501

---

## Deploy

### 1. Upload model to HuggingFace

1. Create a free account at https://huggingface.co
2. Create a new model repository (e.g. `yourusername/agrivision-model`)
3. Upload `efficientnet_plant_model.keras` renamed as `model.keras`

### 2. Deploy Backend to Render

1. Push this repo to GitHub
2. Go to https://render.com → New Web Service → connect your repo
3. Set **Root Directory** to `backend`
4. Set **Build Command**: `pip install -r requirements.txt`
5. Set **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Add environment variable: `HF_MODEL_REPO` = `yourusername/agrivision-model`
7. Add environment variable: `TF_ENABLE_ONEDNN_OPTS` = `0`

### 3. Deploy Frontend to Streamlit Cloud

1. Go to https://streamlit.io/cloud → New app → connect your repo
2. Set **Main file path**: `frontend/app.py`
3. Add secret: `BACKEND_URL` = `https://your-render-app.onrender.com`

---

## API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Liveness + model status |
| POST | `/predict` | Upload image → full diagnosis |
| POST | `/generate-report` | Upload image + result → PDF |

Docs: `http://localhost:8000/docs`
