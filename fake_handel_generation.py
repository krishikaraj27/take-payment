#1- import the random module
import random

#2 create subjects
subjects = {
    "sharukh khan",
    "virat kholi",
    "Nirmala Sitaraman",
    "A mumbai cat",
    "A group of Monkeys",
    "prime Ministed modi",
    "auto Rickshaw driver from delhi"
    
}

actions = {
    "launches",
    "cancels",
    "dance with",
    "eats",
    "declares war on"
    "orders"
    "celebrates"
}

places_or_things= {
    "at red fort",
    "in mumbai local train",
    "a plate of samosa",
    "inside parliament",
    "at ganga ghat",
    "during ipl match",
    "at india gate" 
}
# 3 start the headline generation loop
while True:
    subject = random.choice(list(subjects))
    action = random.choice(list(actions))
    place_or_thing = random.choice(list(places_or_things))
    
    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n"+ headline)
    
    user_input = input("\nDo you want another headline? (Yes/No)").strip()
    if user_input == "No":
        break
print("\nThanks for using the Fake News Headline Generator. have a fun day")    