
import streamlit as st
import pickle
import pandas as pd


with open('movies.pkl', 'rb') as file:
    movies_dict = pickle.load(file)

with open('similarity.pkl', 'rb') as file:
    similarity = pickle.load(file)

movies = pd.DataFrame(movies_dict)


movie_links = {
    "Aliens": "https://www.imdb.com/title/tt0499549/",
    "Titanic": "https://www.imdb.com/title/tt0120338/",
    "Inception": "https://www.imdb.com/title/tt1375666/",
    "Interstellar": "https://www.imdb.com/title/tt0816692/",
    "The Dark Knight": "https://www.imdb.com/title/tt0468569/",
    "Iron Man": "https://www.imdb.com/title/tt0371746/",
    "Avengers: Endgame": "https://www.imdb.com/title/tt4154796/",
    "Falcon Rising": "https://new17.hdhub4u.cl/nayyi-navelli-2026-hindi-webrip-full-movie/",
    "Batman": "https://new17.hdhub4u.cl/maatrubhumi-2026-hindi-hdtc-full-movie/"
    
}


def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies


st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)


st.title("🎬 Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movies "
    "using Machine Learning."
)

st.divider()

st.subheader("🍿 Find Your Next Movie")

selected_movie = st.selectbox(
    "Select a movie:",
    movies['title'].values
)


if st.button("Recommend Movies 🎥", use_container_width=True):

    recommendations = recommend(selected_movie)

    st.success(
        f"Movies recommended based on: {selected_movie}"
    )

    st.subheader("⭐ Recommended Movies")

    cols = st.columns(5)

    for index, movie in enumerate(recommendations):

        with cols[index]:

            st.markdown(f"### {index + 1}")

            # Get movie website link
            movie_url = movie_links.get(movie)

            if movie_url:

                st.markdown(
                    f"🎬 **[{movie}]({movie_url})**"
                )

                st.caption("Click to open IMDb page")

            else:

                st.markdown(f"**{movie}**")

                st.caption("IMDb link not added yet")


st.divider()

st.caption(
    "Developed using Python, Machine Learning "
    "and Streamlit."
)
