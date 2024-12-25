import random
import string

def generate_password(length=12, use_letters=True, use_digits=True, use_symbols=True):
    if length < 6:
        raise ValueError("Le mot de passe doit avoir au moins 6 caractères.")
    
    # Construire les ensembles de caractères
    characters = ''
    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    
    if not characters:
        raise ValueError("Au moins un type de caractère doit être sélectionné.")
    
    # Générer un mot de passe aléatoire
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == '__main__':
    # Demander les préférences de l'utilisateur
    try:
        length = int(input("Entrez la longueur du mot de passe : "))
        use_letters = input("Inclure des lettres ? (o/n) : ").lower() == 'o'
        use_digits = input("Inclure des chiffres ? (o/n) : ").lower() == 'o'
        use_symbols = input("Inclure des symboles ? (o/n) : ").lower() == 'o'
        
        # Générer le mot de passe
        print("Mot de passe généré :", generate_password(length, use_letters, use_digits, use_symbols))
    except ValueError as e:
        print("Erreur :", e)
