import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample movie dataset
movies = pd.DataFrame({
    "Movie": [
        "Avatar",
        "Titanic",
        "The Avengers",
        "Iron Man",
        "Batman Begins",
        "The Dark Knight",
        "Interstellar",
        "Inception"
    ],
    "Genre": [
        "Action Adventure Sci-Fi",
        "Romance Drama",
        "Action Superhero Adventure",
        "Action Superhero Sci-Fi",
        "Action Crime Drama",
        "Action Crime Superhero",
        "Sci-Fi Adventure Drama",
        "Sci-Fi Action Thriller"
    ]
})

# Convert genres into feature vectors
cv = CountVectorizer()
features = cv.fit_transform(movies["Genre"])

# Compute similarity matrix
similarity = cosine_similarity(features)

# Recommendation function
def recommend(movie_name):
    if movie_name not in movies["Movie"].values:
        print("Movie not found!")
        return

    index = movies[movies["Movie"] == movie_name].index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print(f"\nRecommended movies for '{movie_name}':\n")

    count = 0
    for movie in scores[1:]:
        print(movies.iloc[movie[0]]["Movie"])
        count += 1
        if count == 5:
            break

# User input
movie = input("Enter your favorite movie: ")
recommend(movie)