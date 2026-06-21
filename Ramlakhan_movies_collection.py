
### -------------------------------------------------
# Author: Doodnauth Ramlakhan
# Date: 2026/06/19
# Program: Movie Collection Manager
# Level Attempted: Intermediate
#
# Test Cases:
# --- Displayed starter movie collection
# --- Added two movies successfully
# --- Sorted movies by year
# --- Displayed top 3 rated movies
# --- Calculated average rating
# --- Filtered by genre (Drama)
# --- Updated movie rating
# --- Displayed genre statistics
# --- Sorted by title, year, and rating
### -------------------------------------------------


# Function 1
def create_movie(title, year, genres, rating):
    """Create and return a movie dictionary"""

    movie = {
        "title": title,
        "year": year,
        "genres": genres,
        "rating": rating
    }

    return movie


# Function 2
def display_movies(movies, heading):
    """Display movie collection"""

    print("\n" + heading)
    print("-" * 75)

    if len(movies) == 0:
        print("No movies in this collection.")
        return

    print(
        f"{'Title':<25}"
        f"{'Year':<8}"
        f"{'Genres':<25}"
        f"{'Rating':<8}"
    )

    print("-" * 75)

    for movie in movies:

        genres_text = " / ".join(movie["genres"])

        print(
            f"{movie['title']:<25}"
            f"{movie['year']:<8}"
            f"{genres_text:<25}"
            f"{movie['rating']:<8.1f}"
        )


# Function 3
def find_top_rated(movies, n):
    """Return top n rated movies"""

    sorted_movies = sorted(
        movies,
        key=lambda movie: movie["rating"],
        reverse=True
    )

    return sorted_movies[:n]


# Function 4
def get_average_rating(movies):
    """Calculate average rating"""

    if len(movies) == 0:
        return 0.0

    total = 0

    for movie in movies:
        total += movie["rating"]

    average = total / len(movies)

    return round(average, 2)


# Function 5
def filter_by_genre(movies, genre):
    """Return movies matching genre"""

    matches = []

    for movie in movies:

        for movie_genre in movie["genres"]:

            if movie_genre.lower() == genre.lower():
                matches.append(movie)
                break

    return matches


# Function 6
def update_rating(movies, title, new_rating):
    """Update rating of movie"""

    for movie in movies:

        if movie["title"].lower() == title.lower():

            movie["rating"] = new_rating

            return True

    return False


# Function 7
def get_genre_stats(movies):
    """Return genre statistics"""

    unique_genres = []

    for movie in movies:

        for genre in movie["genres"]:

            if genre not in unique_genres:
                unique_genres.append(genre)

    stats = []

    for genre in unique_genres:

        total = 0
        count = 0

        for movie in movies:

            if genre in movie["genres"]:

                total += movie["rating"]
                count += 1

        average = round(total / count, 2)

        stats.append(
            (genre, average, count)
        )

    stats.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return stats


# Function 8
def sort_movies(movies, sort_key, reverse=False):
    """Return sorted movie list"""

    if sort_key not in ["title", "year", "rating"]:
        return movies

    return sorted(
        movies,
        key=lambda movie: movie[sort_key],
        reverse=reverse
    )


# ---------------- MAIN PROGRAM ----------------

movies = [

    {
        "title": "Inception",
        "year": 2010,
        "genres": ["Sci-Fi", "Thriller"],
        "rating": 8.8
    },

    {
        "title": "The Shawshank Redemption",
        "year": 1994,
        "genres": ["Drama"],
        "rating": 9.3
    },

    {
        "title": "The Godfather",
        "year": 1972,
        "genres": ["Crime", "Drama"],
        "rating": 9.2
    },

    {
        "title": "Interstellar",
        "year": 2014,
        "genres": ["Sci-Fi", "Adventure"],
        "rating": 8.7
    },

    {
        "title": "Top Gun Maverick",
        "year": 2022,
        "genres": ["Action", "Drama"],
        "rating": 8.3
    }
]

# Display starter collection

display_movies(
    movies,
    "Your Movie Collection"
)

# Add two movies

for count in range(2):

    print(f"\nEnter Movie {count + 1}")

    title = input("Title: ")

    year = int(
        input("Year: ")
    )

    genres_input = input(
        "Genres (comma separated): "
    )

    genres = [
        genre.strip()
        for genre in genres_input.split(",")
    ]

    rating = float(
        input("Rating: ")
    )

    new_movie = create_movie(
        title,
        year,
        genres,
        rating
    )

    movies.append(new_movie)

# Sort by year

movies.sort(
    key=lambda movie: movie["year"]
)

display_movies(
    movies,
    "All Movies Sorted by Year"
)

# Top 3 rated

top_movies = find_top_rated(
    movies,
    3
)

display_movies(
    top_movies,
    "Top 3 Rated Movies"
)

# Average rating

average_rating = get_average_rating(
    movies
)

print(
    f"\nCollection Average Rating: "
    f"{average_rating}"
)

# Unique genres

unique_genres = []

for movie in movies:

    for genre in movie["genres"]:

        if genre not in unique_genres:
            unique_genres.append(genre)

unique_genres.sort()

print("\nUnique Genres:")

for genre in unique_genres:
    print("-", genre)

# Filter by genre

genre_choice = input(
    "\nEnter a genre to filter by: "
)

filtered_movies = filter_by_genre(
    movies,
    genre_choice
)

if len(filtered_movies) == 0:

    print(
        "\nNo movies match that genre."
    )

else:

    display_movies(
        filtered_movies,
        f"Movies in Genre: {genre_choice}"
    )

# Update rating

choice = input(
    "\nUpdate a rating? (yes/no): "
).lower()

if choice == "yes":

    title = input(
        "Movie title: "
    )

    new_rating = float(
        input("New rating: ")
    )

    updated = update_rating(
        movies,
        title,
        new_rating
    )

    if updated:

        print("Rating updated!")

        display_movies(
            movies,
            "Updated Collection"
        )

    else:

        print("Movie not found.")

# Genre statistics

stats = get_genre_stats(movies)

print("\n===== Genre Statistics =====")

print(
    f"{'Genre':<15}"
    f"{'Average':<12}"
    f"{'Count':<10}"
)

print("-" * 40)

for genre, average, count in stats:

    print(
        f"{genre:<15}"
        f"{average:<12.2f}"
        f"{count:<10}"
    )

# Flexible sorting

sort_key = input(
    "\nSort by (title/year/rating): "
).lower()

order = input(
    "Ascending or Descending? "
).lower()

reverse = False

if order == "descending":
    reverse = True

sorted_movies = sort_movies(
    movies,
    sort_key,
    reverse
)

display_movies(
    sorted_movies,
    f"Movies Sorted by {sort_key.title()}"
)

print("\nProgram Complete.")

