# HomeWorth AI – Smart Price Predictor

HomeWorth AI is an end-to-end machine learning web application that predicts real estate property prices using engineered housing features and regression-based ML models. The project integrates data preprocessing, model training, REST APIs, and a browser-based frontend to deliver real-time property valuation predictions.

---

# Features

- Real-time house price prediction
- FastAPI-powered ML backend
- Browser-based frontend using HTML, CSS, and JavaScript
- Random Forest Regression model
- Feature engineering and preprocessing
- Outlier removal using IQR method
- Data normalization using StandardScaler
- Cross-validation for model evaluation
- REST API architecture
- Interactive Swagger API documentation

---

# Tech Stack

## Machine Learning
- Python
- Scikit-learn
- Pandas
- NumPy

## Backend
- FastAPI
- Uvicorn
- Pydantic

## Frontend
- HTML
- CSS
- Vanilla JavaScript

## Tools
- Git
- GitHub

---

# Project Architecture

```text
Frontend (HTML/CSS/JS)
          ↓
FastAPI Backend API
          ↓
Machine Learning Model
          ↓
Predicted Property Price
```

---

# Dataset

The project uses a housing dataset containing property-related features such as:

- Bedrooms
- Bathrooms
- Square Footage
- Floors
- Waterfront
- Property Condition

Dataset Source:
https://www.kaggle.com/datasets/harlfoxem/housesalesprediction

---

# Machine Learning Pipeline

## 1. Data Loading
Dataset loaded using Pandas.

## 2. Feature Engineering
Selected important predictive features:
- bedrooms
- bathrooms
- sqft_living
- floors
- waterfront
- condition

## 3. Outlier Removal
Applied IQR-based outlier removal to improve model generalization.

## 4. Train-Test Split
Split dataset into training and testing sets using Scikit-learn.

## 5. Normalization
Applied StandardScaler for feature scaling.

## 6. Model Training
Used RandomForestRegressor for prediction.

## 7. Cross Validation
Applied 5-fold cross-validation for performance evaluation.

## 8. Model Persistence
Saved trained model and scaler using Joblib.

---

# API Endpoints

## Home Route

```http
GET /
```

Response:

```json
{
  "message": "HomeWorth AI API Running"
}
```

---

## Prediction Route

```http
POST /predict
```

Request Example:

```json
{
  "bedrooms": 3,
  "bathrooms": 2,
  "sqft_living": 1800,
  "floors": 2,
  "waterfront": 0,
  "condition": 3
}
```

Response Example:

```json
{
  "predicted_price": 737146.97
}
```

---

# Installation and Setup

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/HomeWorth-AI.git
```

---

## Navigate to Backend

```bash
cd HomeWorth-AI/backend
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Train ML Model

```bash
python train.py
```

---

## Run FastAPI Server

```bash
uvicorn app:app --reload
```

---

## Open Swagger Docs

```text
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

Open:

```text
frontend/index.html
```

in browser.

---

# Future Improvements

- Add location-based prediction
- Add authentication system
- Deploy backend using Render/Railway
- Deploy frontend using Vercel
- Add MongoDB integration
- Add price trend visualizations
- Add model comparison dashboard
- Add Docker support

---

# Learning Outcomes

This project helped in understanding:

- Machine Learning workflows
- Feature engineering
- Regression modeling
- FastAPI backend development
- REST APIs
- Data preprocessing
- Model evaluation
- Frontend-backend integration
- Real-time inference systems

---

# Author

PVS Deepak

LinkedIn:
https://www.linkedin.com/in/pvs-deepak-7b095a335

GitHub:
https://github.com/PVSDEEPAK
