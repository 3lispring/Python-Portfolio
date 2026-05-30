#Madlibs
#eli

import random

places = ["Beach","Store","Park", "Train station","Library","School","Company"]
names = ["Eamon", "Natalia", "Copper", "Roy"]
adjectives = ["Great", "Spotless", "Nonchalant", "Terrible", "Dazzling", "Homely","Roasted", "Amazing"]
restaurant = ["Panda Express", "Chilis", "The Chesecake Factory","Olive graden", "Applebee's","Epic Burger", "Potbell's"]
activity =["Skating", "Reading", "Painting","Dancing"]
food = ["Chicken", "Rice", "Bread", "Pasta", "Fries", "Soup", "Mashpotates", "Sandwhich "]
emotion =["Happy", "Sad", "Stressed","Mad"]

while True:

    a = random.randint(0,6)
    b = random.randint(0,3)
    c = random.randint(0,7)
    d = random.randint(0,6)
    e = random.randint(0,3)
    f = random.randint(0,7)
    g = random.randint(0,3)


        #story
    sentence = f"""I went to the {places[a]} with {names[b]}.
    We were {activity[e]} and had a {adjectives[c]} time. We then went to {restaurant[d]} and we ate {food[f]}!
    I'm so {emotion[g]} about today!"""

    print  ("\033[1m" + sentence.upper() + "\033[0m")

    again = input("Play Again? (Yes/No): ")
    if again == "No":
        break



