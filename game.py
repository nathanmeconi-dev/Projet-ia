import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"

def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)
    cars["conso_l100km"] = 235.215 / cars["mpg"]
    X = cars[VARIABLES]
    y = cars["conso_l100km"]
    X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
    modele3 = LinearRegression()
    modele3.fit(X_train, y_train )
    test = cars.loc[X_test.index]
    return modele3, test

def read_propositions(text):
    try:
        text = text.replace(",", ".")
        valeur = float(text)
        if valeur <= 0:
            return None
    except ValueError:
        return None
        
    return valeur
    
def compare(proposition_player, proposition_ai, real_value):
    ecart_player = abs(proposition_player - real_value)
    ecart_ia = abs(proposition_ai - real_value)

    if ecart_player < ecart_ia:
        return "player"

    elif ecart_ia < ecart_player:
        return "IA"
        
    else:
        return "draw"

def play_game(modele, test, nb_rounds=5):
    score_player = 0
    score_ia = 0
    cars_sample = test.sample(n=nb_rounds)

    # On pioche 5 voitures au hasard
    voitures = test.sample(n=nb_rounds)

    # On fait une boucle sur chaque voiture
    for index, car in voitures.iterrows():

        # 1. On montre la voiture au joueur
        print("Voiture :", car["car_name"])
        print("Poids :", car["weight"], "| Puissance :", car["horsepower"], "| Cylindres :", car["cylinders"])

        # 2. On demande un chiffre au joueur jusqu'à ce qu'il soit bon
        prop_player = None
        while prop_player is None:
            texte = input("Ta proposition (L/100km) : ")
            prop_player = read_propositions(texte)

        # 3. L'IA fait sa prédiction et on prend la vraie réponse
        donnees_voiture = car[VARIABLES].to_frame().T
        prop_ia = modele.predict(donnees_voiture)[0]
        real_value = car[TARGET]

        # 4. On regarde qui a gagné la manche
        gagnant = compare(prop_player, prop_ia, real_value)
        print("Toi :", round(prop_player, 1), "| IA :", round(prop_ia, 1), "| Réalité :", round(real_value, 1))

        if gagnant == "player":
            print("Tu gagnes ce point !")
            score_player = score_player + 1
        elif gagnant == "IA":
            print("L'IA gagne ce point !")
            score_ia = score_ia + 1
        else:
            print("Égalité !")

        print("----------------------------")

    # 5. Fin du jeu : on affiche le score
    print("SCORE FINAL -> Toi :", score_player, "| IA :", score_ia)

if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)