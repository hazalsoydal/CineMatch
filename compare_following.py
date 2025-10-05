from letterboxdpy import user
from letterboxdpy.utils.utils_terminal import get_input

def analyze_follow_stats(username: str) -> tuple:
    user_instance = user.User(username)
    followers = set(user_instance.get_followers().keys())
    following = set(user_instance.get_following().keys())
    return following, followers

def get_follow_score(user1: str, user2: str) -> int:
    """
    Eğer iki kullanıcı birbirini takip ediyorsa 30 puan döndürür, değilse 0.
    """
    try:
        following, followers = analyze_follow_stats(user1)
        if user2 in following and user2 in followers:
            print("You both follow each other! +30 points")
            return 30
        elif user2 in followers and user2 not in following:
            print(f"Ooops. You seem to forget to follow {user2} back. Your secret is safe with us.")
        elif user2 in following and user2 not in followers:
            print(f"{user2} forgot to follow you back. Maybe remind them. Nicely.")
        else:
            print("You both do not follow each other. Go follow them. Make the first move.")
        return 0
    except Exception as e:
        print(f"An error occurred while checking follow status: {e}")
        return 0

