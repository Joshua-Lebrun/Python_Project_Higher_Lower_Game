from game_data import data
import random
import art
print(art.logo)

#Pull the info of one dict and another at random
def random_selection():
    return random.choice(data)

final_score = 0
game_over = False

choice_a = random_selection()
choice_b = random_selection()

while not game_over:

    if choice_a != choice_b:
        print(f"\nComparison A: {choice_a['name']}, is a {choice_a['description']}, from {choice_a['country']}.")
        print(art.vs)
        print(f"Comparison B: {choice_b['name']}, is a {choice_b['description']}, from {choice_b['country']}.\n")


    elif choice_a == choice_b:
        print(f"Comparison A: {choice_a['name']}, is a {choice_a['description']}, from {choice_a['country']}.")
        choice_b = random.choice(data)
        print(art.vs)
        print(f"Comparison B: {choice_b['name']}, is a {choice_b['description']}, from {choice_b['country']}.\n")


#Create and input where A is one person and B is the other
    user_selection = input("Who has more followers? Type 'A' or 'B': ").lower()


#To compare follower count in one dict vs another based on user input
    choice_a_followers = int(choice_a['follower_count'])
    choice_b_followers = int(choice_b['follower_count'])

    if choice_a_followers > choice_b_followers and user_selection == "a": #Correct choice A
        print("\n" * 100)
        print(f"\nThat is CORRECT. Current score: {final_score}.")
        new_score = final_score + 1
        final_score = new_score
        choice_a = choice_b
        choice_b = random_selection()

    elif choice_a_followers < choice_b_followers and user_selection == "a":
        print("\n"*100)
        print(f"\nThat is NOT correct. Final score: {final_score}.")
        game_over = True

    elif choice_a_followers > choice_b_followers and user_selection == "b":
        print("\n" * 100)
        print(f"\nThat is NOT correct. Final score: {final_score}.")
        game_over = True

    elif choice_a_followers < choice_b_followers and user_selection == "b": #Correct choice B
        print("\n" * 100)
        print(f"\nThat is CORRECT. Current score: {final_score}.")
        new_score = final_score + 1
        final_score = new_score
        choice_a = choice_b
        choice_b = random_selection()

    else:
        print("\nInvalid Entry. Please restart the game!")
        game_over = True


