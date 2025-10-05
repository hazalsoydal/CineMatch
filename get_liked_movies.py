import requests
from bs4 import BeautifulSoup

def get_liked_movies(username):
    movies = []
    page = 1

    while True:
        url = f"https://letterboxd.com/{username}/likes/films/page/{page}/"
        response = requests.get(url)

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, 'html.parser')
        posters = soup.find_all('li', class_='poster-container')

        if not posters:
            break

        for poster in posters:
            poster_div = poster.find('div', class_='poster')
            if poster_div is not None:
                slug = poster_div.get('data-film-slug')
                if slug is not None:
                    name = slug.split('/')[-1]
                    name = name.replace('-', ' ')
                    name = name.title()
                    movies.append(name)

        page += 1

    return movies


def get_liked_score(user1: str, user2: str) -> int:
    """
    Ortak beğenilen her film için 5 puan döndürür.
    """
    try:
        user1_movies = set(get_liked_movies(user1))
        user2_movies = set(get_liked_movies(user2))

        shared_movies = user1_movies.intersection(user2_movies)
        shared_count = len(shared_movies)

        if shared_count > 0:
            print(f"{shared_count} shared liked movies — +{shared_count * 5} points")
        else:
            print("No shared liked movies — +0 points")

        return shared_count * 5

    except Exception as e:
        print(f"An error occurred while comparing liked movies: {e}")
        return 0

