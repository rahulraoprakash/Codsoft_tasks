# Movie Recommendation System

movies = {
    "Avengers": ["Action", "Sci-Fi", "Adventure"],
    "Iron Man": ["Action", "Sci-Fi"],
    "Interstellar": ["Sci-Fi", "Drama"],
    "Titanic": ["Romance", "Drama"],
    "The Notebook": ["Romance", "Drama"],
    "John Wick": ["Action", "Thriller"],
    "Avatar": ["Action", "Sci-Fi", "Adventure"],
    "Joker": ["Drama", "Thriller"],
    "Inception": ["Action", "Sci-Fi", "Thriller"],
    "Frozen": ["Animation", "Adventure"]
}

# Display available movies
print("===== MOVIE RECOMMENDATION SYSTEM =====")

print("\nAvailable Movies:")
for movie in movies:
    print("-", movie)

# Get user's favourite movie
favorite = input("\nEnter your favourite movie: ").strip().title()

if favorite in movies:

    favorite_genres = set(movies[favorite])

    recommendations = []

    # Find movies with similar genres
    for movie, genres in movies.items():

        if movie != favorite:

            common_genres = favorite_genres.intersection(genres)

            if common_genres:
                recommendations.append(
                    (movie, len(common_genres))
                )

    # Sort by number of matching genres
    recommendations.sort(key=lambda x: x[1], reverse=True)

    print("\nRecommended Movies for You:")

    if recommendations:
        for movie, score in recommendations:
            print("-", movie)
    else:
        print("No recommendations found.")

else:
    print("\nMovie not found. Please try again.")
