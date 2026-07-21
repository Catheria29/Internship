# Retail Stock Sentiment & Trend Predictor

## Project Overview

This project is a web application that combines historical stock market data and financial news to provide sentiment analysis and future stock trend predictions.

## Objectives

* Retrieve historical OHLCV stock data using yfinance.
* Retrieve recent financial news using NewsAPI.
* Analyze news sentiment using VADER.
* Generate technical indicators (SMA, EMA, RSI, MACD, ATR, etc.).
* Use engineered features for future machine learning prediction.
* Present results through a React dashboard.

## Technology Stack

### Frontend

* React
* Vite
* TypeScript

### Backend

* FastAPI
* Uvicorn
* Python

### Data Sources

* yfinance
* NewsAPI

### Data Processing

* Pandas
* NumPy
* pandas-ta

### Planned ML Components

* VADER sentiment analysis
* XGBoost, etc..


## Project Structure

backend/
├── main.py
├── routers/
│   ├── stock.py
│   └── news.py
└── services/
├── stock_service.py
└── news_service.py

frontend/
└── ...

## How to Run

### Backend

pip install -r requirements.txt
uvicorn main:app --reload

### Frontend

npm install
npm run dev

## Author

Remi Toyin Catheria Claire Bara
