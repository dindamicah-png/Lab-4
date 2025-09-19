favorite_movies = ["24Hrs", "Lost", "The Blacklist", "See", "Ironheart", "Mpali"]
print("\n list of favorite movies:") 
for movie in favorite_movies: 
    print(f"-{movie}")

new_movie = input("Enter the name of a movie to add: ")
favorite_movies.append(new_movie)

remove_movie = input("Enter the name of a movie to remove: ")

lowercase_movies = [movie.lower() for movie in favorite_movies]

if remove_movie.lower() in lowercase_movies:
    index = lowercase_movies.index(remove_movie.lower())
    actual_movie = favorite_movies[index]
    favorite_movies.remove(actual_movie)
    print(f"Removed '{actual_movie}' from the list.")
else:
    print(f"'{remove_movie}' is not in the list.")


favorite_movies.sort()
print("\nFinal sorted list of favorite movies:")
for movie in favorite_movies:
    print(f"- {movie}")
