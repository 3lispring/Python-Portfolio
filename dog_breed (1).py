# eli
#dog breed (create task)
# the purposen of my program is to help users choose a dog breed that meets their needs.

import pandas as pd
import webbrowser


data = pd.read_csv('1.csv')

names = data["Name"].tolist()
weights = data["Minimum Weight"].tolist()
personality = data["Temperament"].tolist()
desc = data.get("Description", data["Temperament"]).tolist()
ids = data["id"].tolist()
image = data["Image"].tolist()

sorted_list = []

def dog_height(t, s, m):
    y = input("What size dog do you want? (tiny, small, medium, or large): ").lower()
    if y == "tiny":
        for i in range(len(weights)):
            if weights[i] < t:
                sorted_list.append(i)
    elif y == "small":
        for i in range(len(weights)):
            if t <= weights[i] < s:
                sorted_list.append(i)
    elif y == "medium":
        for i in range(len(weights)):
            if s <= weights[i] < m:
                sorted_list.append(i)
    elif y == "large":
        for i in range(len(weights)):
            if m <= weights[i]:
                sorted_list.append(i)
    else:
        print("Invalid input.")

def temperament_check():
    z = input("What quality do you want for your dog? (e.g., Brave, Calm, Playful): ").lower()
    matching_dogs = []

    for i in sorted_list:
        if z in str(personality[i]).lower():
            matching_dogs.append(i)

    if len(matching_dogs) > 0:
        print("\nThese dogs work for you:")
        for idx, dog_idx in enumerate(matching_dogs):
            print(f"{idx + 1}. {names[dog_idx]}")

        choice = input("\nType the number of the dog to see more, or 'q' to quit: ")

        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(matching_dogs):
                final_index = matching_dogs[choice - 1]
                print(f"\nName: {names[final_index]}")
                print(f"Description: {desc[final_index]}")
                webbrowser.open(image[final_index])
            else:
                print("Invalid selection.")
    else:
        print("No dogs found with that temperament in this size category.")

dog_height(10, 25, 60)
temperament_check()


