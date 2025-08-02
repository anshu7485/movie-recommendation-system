# Movie Recommender System

A content-based movie recommendation system built with Python and Streamlit.

## Features
- Content-based filtering using movie metadata
- Interactive web interface with Streamlit
- Movie poster display using TMDB API
- Recommendations based on genres, cast, crew, and plot

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Training Notebook**
   - Open `Movie Recommender Systems.ipynb`
   - Run all cells to generate the model files (`movies.pkl`, `similarity.pkl`)

3. **Launch the App**
   ```bash
   streamlit run app.py
   ```

## Files Structure
- `Movie Recommender Systems.ipynb` - Data preprocessing and model training
- `app.py` - Streamlit web application
- `movies.pkl` - Processed movie data
- `similarity.pkl` - Cosine similarity matrix
- `requirements.txt` - Python dependencies

## Dataset
Uses TMDB 5000 Movie Dataset with features like:
- Movie genres
- Cast and crew information
- Plot overview
- Keywords

## How to Use
1. Select a movie from the dropdown
2. Click "Show Recommendation"
3. View 5 similar movie recommendations with posters
