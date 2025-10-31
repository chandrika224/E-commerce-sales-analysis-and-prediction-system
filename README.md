Amazon Sales Prediction System

📖 Overview
A machine learning system that predicts Amazon product sales using Random Forest regression. Provides accurate sales forecasts and business insights through a desktop GUI and REST API.

🚀 Features
Single & Batch Predictions - Forecast sales for individual or multiple products

87% Accuracy - Random Forest model with high prediction reliability

Desktop GUI - User-friendly Tkinter application

REST API - FastAPI backend with real-time predictions

Business Insights - Pricing analysis and performance metrics

🛠️ Tech Stack
Backend: Python, FastAPI, Scikit-learn, Pandas
Frontend: Tkinter, Threading, Requests
ML: Random Forest, Feature Engineering
Tools: Joblib, Uvicorn, Git

⚡ Quick Start
Installation
bash
git clone https://github.com/yourusername/amazon-sales-prediction.git
cd amazon-sales-prediction
pip install -r requirements.txt
Usage
Start API Server:

bash
python main.py
API Docs: http://localhost:8000/docs

Launch GUI:

bash
python sales_predictor_gui.py
📁 Project Structure
text
amazon-sales-prediction/
├── main.py                 # FastAPI backend
├── sales_predictor_gui.py  # Desktop GUI
├── models/                 # ML models
├── requirements.txt        # Dependencies
└── README.md
🎯 Usage Examples
Single Prediction
Enter product details in GUI:

Prices, discounts, ratings

Category information

Get instant sales forecast

Batch Processing
Upload JSON array of products for bulk analysis:

json
[{
  "discounted_price": 45.99,
  "actual_price": 79.99,
  "discount_percentage": 42.5,
  "rating": 4.3,
  "rating_count": 1200,
  "category": "Electronics"
}]
🌐 API Endpoints
POST /predict - Single product prediction

POST /predict/batch - Batch predictions

GET /health - System status

GET /model-info - Model details

📊 Model Performance
Algorithm: Random Forest Regression

Accuracy (R²): 0.87

Mean Absolute Error: 18.23 units

Features: Price, ratings, discounts, categories

🤝 Contributing
Fork the repository

Create a feature branch

Commit your changes

Push to the branch

Open a Pull Request


Built with ❤️ for e-commerce analytics and machine learning enthusiasts.

