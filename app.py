from llm_service import recommend_movies

print("🎬 AI Movie Recommendation System")

while True:

    mood = input("\nEnter your mood (or 'exit'): ")
    if mood.lower() == "exit":
        break

    genre = input("Enter preferred genre: ")
    preference = input("Any specific preference: ")

    result = recommend_movies(mood, genre, preference)

    print("\n🍿 Recommended Movies:\n")
    print(result)