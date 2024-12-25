import random
import string

def generate_password(length=12):
    if length < 6:
        raise ValueError("Le mot de passe doit avoir au moins 6 caractères.")
    # Définir les caractères à utiliser dans le mot de passe
    characters = string.ascii_letters + string.digits + string.punctuation
    # Générer un mot de passe aléatoire
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == '__main__':
    # Définir la longueur du mot de passe par défaut
    length = 12  # Longueur par défaut du mot de passe
    print("Mot de passe généré :", generate_password(length))
