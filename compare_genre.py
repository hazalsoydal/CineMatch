from letterboxdpy import user

def get_genre_score(user1: str, user2: str) -> int:
    """
    Eğer iki kullanıcının en çok izlediği tür aynıysa 30 puan döndürür, değilse 0.
    """
    try:
        user1_instance = user.User(user1)
        user2_instance = user.User(user2)

        genres_user1 = user1_instance.get_genre_info()
        genres_user2 = user2_instance.get_genre_info()

        if not genres_user1 or not genres_user2:
            print("Genre info could not be retrieved for one or both users.")
            return 0

        top_genre_user1 = max(genres_user1, key=genres_user1.get)
        top_genre_user2 = max(genres_user2, key=genres_user2.get)

        if top_genre_user1 == top_genre_user2:
            print(f"Same favorite genre: {top_genre_user1} — +30 points")
            return 30
        else:
            print(f"Different favorite genres: {top_genre_user1} vs {top_genre_user2} — +0 points")
            return 0

    except Exception as e:
        #print(f"An error occurred while comparing genres: {e}")
        return 0

