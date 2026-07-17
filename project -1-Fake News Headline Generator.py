# 1. Import the random module
import random

# 2. Create lists
subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "A Mumbai cat",
    "Prime Minister Modi",
    "A group of monkeys",
    "An auto rickshaw driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "orders",
    "declares war on",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in a Mumbai local train",
    "a plate of samosas",
    "inside Parliament",
    "at Ganga Ghat",
    "during an IPL match",
    "at India Gate"
]

# 3. Start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()

    if user_input == "no":
        break

# Goodbye message
print("\nThanks for using the Fake News Headline Generator. Have a fun day!")
