# Exercise 10: Film Dictionary

film = {
    "Title": "Inception",
    "Director": "Christopher Nolan",
    "Year": 2010,
    "Genre": "Sci-Fi",
    "Rating": 8.8
}

# just looping through the dictionary to print everything nicely
for key, value in film.items():
    print(f"{key}: {value}")
