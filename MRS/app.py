import streamlit as st
import pickle
import pandas as pd
import requests
import os

# Set page config
st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

# Function to fetch movie poster from TMDB API
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
        response = requests.get(url, timeout=5)
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
            return full_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"
    except:
        return "https://via.placeholder.com/500x750?text=No+Image"

# Check if model files exist
def check_model_files():
    movies_file = 'movies.pkl'
    similarity_file = 'similarity.pkl'
    
    if not os.path.exists(movies_file) or not os.path.exists(similarity_file):
        return False, movies_file, similarity_file
    return True, movies_file, similarity_file

# Load the model and data
@st.cache_data
def load_data():
    files_exist, movies_file, similarity_file = check_model_files()
    
    if not files_exist:
        return None, None, f"Model files not found! Missing: {movies_file}, {similarity_file}"
    
    try:
        movies = pickle.load(open(movies_file, 'rb'))
        similarity = pickle.load(open(similarity_file, 'rb'))
        return movies, similarity, None
    except Exception as e:
        return None, None, f"Error loading model files: {str(e)}"

def recommend(movie, movies_df, similarity_matrix):
    try:
        index = movies_df[movies_df['title'] == movie].index[0]
        distances = sorted(list(enumerate(similarity_matrix[index])), reverse=True, key=lambda x: x[1])
        
        recommended_movie_names = []
        recommended_movie_posters = []
        
        for i in distances[1:6]:
            movie_id = movies_df.iloc[i[0]].movie_id
            recommended_movie_posters.append(fetch_poster(movie_id))
            recommended_movie_names.append(movies_df.iloc[i[0]].title)
        
        return recommended_movie_names, recommended_movie_posters
    except IndexError:
        return [], []

# Main app
def main():
    # Title and header
    st.title('🎬 Movie Recommender System')
    st.markdown("---")
    
    # Load data
    movies_df, similarity_matrix, error_msg = load_data()
    
    if error_msg:
        st.error(error_msg)
        st.info("""
        **To fix this issue:**
        
        1. 📁 Make sure `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` are in the project folder
        2. 📓 Open and run the `Movie Recommender Systems.ipynb` notebook completely
        3. ✅ The notebook will generate `movies.pkl` and `similarity.pkl` files
        4. 🔄 Refresh this Streamlit app
        
        **Current directory:** `{os.getcwd()}`
        
        **Files in directory:**
        """)
        
        # List files in current directory
        files = os.listdir('.')
        for file in sorted(files):
            if file.endswith(('.pkl', '.csv', '.ipynb')):
                st.write(f"📄 {file}")
        
        st.stop()
    
    # Movie selection
    st.subheader("Select a Movie")
    movie_list = movies_df['title'].values
    selected_movie = st.selectbox(
        "Choose a movie to get recommendations:",
        movie_list,
        index=0
    )
    
    # Show selected movie info
    if selected_movie:
        selected_info = movies_df[movies_df['title'] == selected_movie].iloc[0]
        st.info(f"**Selected:** {selected_movie}")
    
    # Recommendation button
    if st.button('Show Recommendation', type="primary"):
        with st.spinner('Finding similar movies...'):
            recommended_movie_names, recommended_movie_posters = recommend(
                selected_movie, movies_df, similarity_matrix
            )
        
        if recommended_movie_names:
            st.subheader(f"Movies similar to '{selected_movie}':")
            
            # Display recommendations in columns
            cols = st.columns(5)
            for i, col in enumerate(cols):
                with col:
                    st.image(recommended_movie_posters[i], width=150)
                    st.write(f"**{recommended_movie_names[i]}**")
        else:
            st.error("Sorry, no recommendations found!")
    
    # Sidebar with info
    with st.sidebar:
        st.header("About")
        st.write("""
        This Movie Recommender System uses **Content-Based Filtering** to suggest movies similar to your selection.
        
        **How it works:**
        - Analyzes movie features like genres, cast, crew, and plot
        - Uses cosine similarity to find similar movies
        - Recommends top 5 most similar movies
        """)
        
        st.header("Statistics")
        if movies_df is not None:
            st.metric("Total Movies", len(movies_df))
            st.metric("Features Used", "Genres, Cast, Crew, Keywords, Overview")
            
        st.header("File Status")
        files_exist, movies_file, similarity_file = check_model_files()
        if files_exist:
            st.success("✅ Model files loaded successfully")
        else:
            st.error("❌ Model files missing")

if __name__ == '__main__':
    main()
