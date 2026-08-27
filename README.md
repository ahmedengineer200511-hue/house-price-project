# احمد محمد عبد الفتاح السيد /محمد السيد محمد السيد/علي احمد محمد غريب
# House Price Prediction AI System  

This project is a full-stack AI application for predicting house prices based on various features.

## Project Structure
- `notebooks/`: Contains the EDA and Model Training Jupyter Notebook.
- `backend/`: Contains the FastAPI server and the trained machine learning model (`.pkl`).
- `frontend/`: Contains the HTML/JS web interface.
- `requirements.txt`: List of all Python dependencies.

## How to Run the Project
1. Install dependencies: `pip install -r requirements.txt`
2. Navigate to the backend folder: `cd backend`
3. Run the server: `uvicorn app.main:app --reload`
4. Open `frontend/index.html` in any web browser to use the AI prediction interface.