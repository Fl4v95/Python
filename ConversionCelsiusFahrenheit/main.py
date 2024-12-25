# Fonction pour convertir Celsius en Fahrenheit
def celsius_en_fahrenheit(celsius):
    """
    Convertit une température de Celsius en Fahrenheit.

    Paramètres:
    celsius (float): La température en degrés Celsius.

    Retourne:
    float: La température convertie en degrés Fahrenheit.
    """
    # Formule de conversion de Celsius à Fahrenheit
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# Fonction principale pour exécuter le programme
def main():
    # Demander à l'utilisateur d'entrer une température en Celsius
    celsius = float(input("Entrez la température en degrés Celsius : "))
    
    # Convertir la température en Fahrenheit
    fahrenheit = celsius_en_fahrenheit(celsius)
    
    # Afficher le résultat
    print(f"{celsius} degrés Celsius est égal à {fahrenheit} degrés Fahrenheit.")

# Exécuter la fonction principale
if __name__ == "__main__":
    main()
