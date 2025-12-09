import streamlit as st
# api refernce ke liyr library indstall kro
import pickle
import pandas as pd
import requests

# real main function

# api ko hit krega
def fetch_poster(movie_id):
    # GPT se movie ID aur API key mangi aur URL me paste kiya
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=1a54dcaa87776823bfeda3b0dcb8f8f9&language=en-US"

    # API call karke JSON data fetch kar raha hai
    data = requests.get(url).json()

    # JSON data me se poster_path fetch kar raha hai
    poster_path = data.get('poster_path')

    # Agar poster path available hai, TMDB ke image base URL ke saath join karo
    # Nahi hai to ek default placeholder image dikhao
    if poster_path:
        full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    else:
        full_path = "https://via.placeholder.com/500x750?text=No+Image"

    return full_path


def recommend(movie):
    movie_index = movies[movies['title']== movie].index[0]
    distances= similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movie_posters= []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id

        # poster ko lana and ismein dalna
        recommended_movie_posters.append(fetch_poster(movie_id))
        # fetch poster from api
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies, recommended_movie_posters


        # yha pr bulay sare movies datases ko
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

# similarity ko bhi import krna hoga n pura multiply wala data set

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'How would you like to be contacted?',
    movies['title'].values)

# taki poster bhi kra ske

if st.button('Show Recommendation'):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie_name)

    # Recommended movies ki actual length ke hisaab se columns banao
    num_movies = len(recommended_movie_names)
    cols = st.columns(num_movies)

    for i, col in enumerate(cols):
        col.text(recommended_movie_names[i])
        col.image(recommended_movie_posters[i])

# tbmdb 1-->49 thk gyi thi yr

# working process--> api connect
# https://api.themoviedb.org/3/movie/65?api_key=1a54dcaa87776823bfeda3b0dcb8f8f9
#
# api key lgana h khud ke account ki aur 65--> movie id --> json nikalna h
