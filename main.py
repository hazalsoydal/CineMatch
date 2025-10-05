from compare_following import get_follow_score
from compare_genre import get_genre_score
from get_liked_movies import get_liked_score

MAX_SCORE = 100  # total

def calculate_total_match_score(user1: str, user2: str) -> tuple[int, float]:
    total_score = 0

    total_score += get_follow_score(user1, user2)
    total_score += get_genre_score(user1, user2)
    liked_score = get_liked_score(user1, user2)
    total_score += min(liked_score, 30)

    match_percent = (total_score / MAX_SCORE) * 100
    return total_score, match_percent

def get_match_comment(percent: float) -> str:
    if percent >= 70:
        return "High match! You two are movie soulmates!"
    elif percent >= 30:
        return "Moderate match. There's some common ground!"
    else:
        return "Low match. Maybe try watching more together."


if __name__ == "__main__":
    user1 = input("Enter your username: ")
    user2 = input("Enter soulmate's username: ")

    score, percent = calculate_total_match_score(user1, user2)
    print(f"Match Score: {score}/100")
    print(f"Match Percentage: %{percent:.2f}")
    print(get_match_comment(percent))
