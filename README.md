# 🎬 Movie Recommendation System - Content-Based Filtering Engine

A smart movie discovery platform that recommends similar movies based on content, cast, crew, genres, and keywords. Built using Machine Learning and deployed with an interactive Streamlit interface, this system analyzes thousands of movies from the TMDB dataset to deliver instant, personalized recommendations.

Users simply select a movie they like, and the system instantly finds the top 5 most similar movies using vector similarity calculations.

---

## 🚀 Key Features

### 🎯 Content-Based Recommendation
- Recommends movies based on story overview, genres, keywords, cast, and director
- No user history or ratings required, works for every user instantly
- Top 5 similar movies generated in real-time

### 🧠 Machine Learning Model
- Text vectorization using **CountVectorizer**
- Similarity calculation using **Cosine Similarity**
- Stemming applied using **Porter Stemmer** for better text matching
- Pre-computed similarity matrix stored for fast results

### 🖥️ Interactive Web App
- Clean and simple Streamlit UI
- Dropdown search to select any movie from the dataset
- One-click recommendation generation
- Fast loading using pre-trained `.pkl` model files

### 📊 Data Processing Pipeline
- Merged Movies and Credits datasets from TMDB
- Cleaned missing values and duplicate records
- Extracted cast, crew, genres, and keywords from JSON format
- Created a combined `tags` column for model training

---

## 🏗️ System Architecture

The project is structured into a training pipeline and a deployment application:

```text
NetflixProject/
│
├── Movies.ipynb        # Data cleaning, preprocessing & model training notebook
├── app.py              # Streamlit web application (Frontend + Logic)
├── Movies.csv          # TMDB Movies dataset (title, overview, genres, keywords)
├── Credits.csv         # TMDB Credits dataset (cast & crew information)
├── movies.pkl          # Processed movie data for the app
├── similarity.pkl      # Pre-computed cosine similarity matrix (Generated locally)
└── README.md           # Project documentation