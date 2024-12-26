import random

def play_game():
    print("Bienvenue dans le jeu de devinettes de nombres !")
    difficulty = input("Choisissez un niveau de difficulté (facile, moyen, difficile) : ").lower()
    
    if difficulty == 'facile':
        max_number = 10
    elif difficulty == 'moyen':
        max_number = 50
    elif difficulty == 'difficile':
        max_number = 100
    else:
        print("Niveau de difficulté non reconnu, par défaut : facile.")
        max_number = 10
    
    number_to_guess = random.randint(1, max_number)
    attempts = 0
    guessed = False
    
    while not guessed:
        try:
            guess = int(input(f"Devinez le nombre (entre 1 et {max_number}) : "))
            attempts += 1
            if guess < number_to_guess:
                print("Plus grand !")
            elif guess > number_to_guess:
                print("Plus petit !")
            else:
                guessed = True
                print(f"Félicitations ! Vous avez deviné le nombre en {attempts} essais.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

if __name__ == "__main__":
    play_game()
