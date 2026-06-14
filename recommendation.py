# AI Recommendation System

movies = {
    "action": [
        {"name": "John Wick", "rating": 95},
        {"name": "Avengers Endgame", "rating": 92},
        {"name": "Mission Impossible", "rating": 89}
    ],

    "comedy": [
        {"name": "The Mask", "rating": 91},
        {"name": "Jumanji", "rating": 88},
        {"name": "Free Guy", "rating": 85}
    ],

    "horror": [
        {"name": "The Conjuring", "rating": 94},
        {"name": "Insidious", "rating": 90},
        {"name": "Annabelle", "rating": 86}
    ],

    "sci-fi": [
        {"name": "Interstellar", "rating": 98},
        {"name": "Avatar", "rating": 93},
        {"name": "The Martian", "rating": 89}
    ]
}

moods = {
    "happy": "comedy",
    "excited": "action",
    "scared": "horror",
    "curious": "sci-fi"
}

print("=" * 50)
print("SMART AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 50)

name = input("Enter your name: ")

while True:

    print("\n")
    print("1. Recommend by Genre")
    print("2. Recommend by Mood")
    print("3. Search Movie")
    print("4. Show Top Rated Movies")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\nAvailable Genres:")
        print("action, comedy, horror, sci-fi")

        user_genres = input(
            "\nEnter genres separated by comma: "
        ).lower()

        genre_list = user_genres.split(",")

        recommendations = []

        for genre in genre_list:

            genre = genre.strip()

            if genre in movies:

                for movie in movies[genre]:
                    recommendations.append(movie)

        if recommendations:

            recommendations = sorted(
                recommendations,
                key=lambda x: x["rating"],
                reverse=True
            )

            print(f"\nRecommendations for {name}:\n")

            for movie in recommendations:
                print(
                    f"{movie['name']} "
                    f"(Match Score: {movie['rating']}%)"
                )

        else:
            print("No matching genre found.")

    elif choice == "2":

        print("\nAvailable Moods:")
        print("happy, excited, scared, curious")

        mood = input("\nEnter your mood: ").lower()

        if mood in moods:

            genre = moods[mood]

            print("\nRecommended Movies:\n")

            for movie in movies[genre]:
                print(
                    f"{movie['name']} "
                    f"(Score: {movie['rating']}%)"
                )

        else:
            print("Mood not available.")

    elif choice == "3":

        search = input(
            "\nEnter movie name to search: "
        ).lower()

        found = False

        for genre in movies:

            for movie in movies[genre]:

                if search in movie["name"].lower():

                    print("\nMovie Found")
                    print("Movie:", movie["name"])
                    print("Rating:", movie["rating"])

                    found = True

        if not found:
            print("Movie not found.")

    elif choice == "4":

        all_movies = []

        for genre in movies:

            for movie in movies[genre]:
                all_movies.append(movie)

        all_movies = sorted(
            all_movies,
            key=lambda x: x["rating"],
            reverse=True
        )

        print("\nTop Rated Movies:\n")

        for movie in all_movies:
            print(
                f"{movie['name']} "
                f"- {movie['rating']}%"
            )

    elif choice == "5":

        print("\nThank you for using the system!")
        break

    else:
        print("Invalid Choice.")