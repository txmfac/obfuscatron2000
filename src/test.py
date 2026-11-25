def calculer_moyenne(a, b, c):
    total = a + b + c
    resultat = total / 3
    print("La moyenne est :", resultat)
    return resultat

def saluer(nom):
    message = "Bonjour " + nom
    print(message)
    return message

moyenne = calculer_moyenne(10, 20, 30)
saluer("Tom")