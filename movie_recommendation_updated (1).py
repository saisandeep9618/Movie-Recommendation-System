
import pandas as pd

# ===============================
# Sample movie dataset with genres and average user ratings
# ===============================
movies = {
    'MovieID': list(range(1, 13)),
    'Title': [
        'Inception', 'The Matrix', 'Interstellar', 'The Shawshank Redemption',
        'The Godfather', 'Pulp Fiction', 'Forrest Gump', 'The Dark Knight',
        'Fight Club', 'The Silence of the Lambs',
        'The Lord of the Rings: The Fellowship of the Ring', 'The Avengers'
    ],
    'Genre': [
        'Sci-Fi, Action', 'Sci-Fi, Action', 'Adventure, Sci-Fi', 'Drama',
        'Crime, Drama', 'Crime, Drama', 'Drama, Romance', 'Action, Crime',
        'Drama', 'Thriller, Crime', 'Fantasy, Adventure', 'Action, Sci-Fi'
    ],
    'AvgRating': [
        8.8, 8.7, 8.6, 9.3, 9.2, 8.9, 8.8, 9.0, 8.8, 8.6, 8.8, 8.0
    ]
}

ratings_data = [
    (1, 1, 5), (1, 4, 5), (1, 5, 4),
    (2, 2, 4), (2, 3, 5), (2, 8, 4),
    (3, 4, 5), (3, 7, 4), (3, 9, 4),
    (4, 1, 5), (4, 2, 4), (4, 11, 5),
]

movies_df = pd.DataFrame(movies)
ratings_df = pd.DataFrame(ratings_data, columns=["UserID", "MovieID", "Rating"])

# ===============================
# Functions
# ===============================

def recommend_movies_by_genre(genre):
    filtered = movies_df[movies_df['Genre'].str.contains(genre, case=False)]
    sorted_movies = filtered.sort_values(by='AvgRating', ascending=False)
    return sorted_movies[['Title', 'Genre', 'AvgRating']]

def recommend_by_watched_movie(movie_title):
    movie = movies_df[movies_df['Title'].str.lower() == movie_title.lower()]
    if movie.empty:
        return f"No movie found with title: {movie_title}"
    base_genre = movie.iloc[0]['Genre'].split(',')[0]
    recommendations = recommend_movies_by_genre(base_genre)
    recommendations = recommendations[recommendations['Title'].str.lower() != movie_title.lower()]
    return recommendations

def recommend_by_user(user_id):
    if user_id not in ratings_df['UserID'].values:
        return f"No data found for user {user_id}"
    user_rated = ratings_df[ratings_df['UserID'] == user_id]
    watched_ids = user_rated['MovieID'].tolist()
    avg_movie_ratings = ratings_df.groupby("MovieID")["Rating"].mean().reset_index()
    avg_movie_ratings.columns = ["MovieID", "AvgUserRating"]
    unseen_movies = movies_df[~movies_df['MovieID'].isin(watched_ids)]
    recommended = unseen_movies.merge(avg_movie_ratings, on="MovieID", how="left").fillna(0)
    recommended = recommended.sort_values(by="AvgUserRating", ascending=False)
    return recommended[['Title', 'Genre', 'AvgUserRating']].head(5)

def genre_summary():
    genre_counts = movies_df['Genre'].str.split(', ').explode().value_counts()
    return genre_counts

def recommend_by_rating(min_rating):
    filtered = movies_df[movies_df['AvgRating'] >= min_rating]
    sorted_movies = filtered.sort_values(by='AvgRating', ascending=False)
    return sorted_movies[['Title', 'Genre', 'AvgRating']]

# ===============================
# Main CLI
# ===============================
def main():
    while True:
        print("\n🎬 Movie Recommendation System")
        print("1. Recommend movies by Genre")
        print("2. Recommend based on a watched Movie")
        print("3. Recommend for a User (Collaborative Filtering)")
        print("4. Show Genre Popularity Summary")
        print("5. Recommend movies by Rating")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            genre = input("Enter a genre (e.g. Drama, Action, Comedy): ")
            print(recommend_movies_by_genre(genre))
        elif choice == '2':
            title = input("Enter the movie title you've seen: ")
            print(recommend_by_watched_movie(title))
        elif choice == '3':
            try:
                user_id = int(input("Enter user ID (e.g. 1, 2, 3): "))
                print(recommend_by_user(user_id))
            except ValueError:
                print("Invalid user ID.")
        elif choice == '4':
            print("🎭 Genre Popularity:")
            print(genre_summary())
        elif choice == '5':
            try:
                min_rating = float(input("Enter minimum rating (e.g. 8.5): "))
                print(recommend_by_rating(min_rating))
            except ValueError:
                print("Invalid rating.")
        elif choice == '6':
            print("Exiting... 🍿")
            break
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()
