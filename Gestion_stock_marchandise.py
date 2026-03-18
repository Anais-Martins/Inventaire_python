# Gestion d’un stock de marchandises 

# Import du module datetime 
from datetime import datetime

# Déclaration de la liste des articles de l'épicerie
liste_articles = ["tomate", "coco", "pomme", "kiwi"]

# Dictionnaire contenant les produits, leur quantité et leur prix
inventaire = {
    "article1" : {"produit" : "tomate", "quantité" : 4, "prix" : 0.5},
    "article2" : {"produit" : "coco", "quantité" : 6, "prix" : 0.8},
    "article3" : {"produit" : "pomme", "quantité" : 3, "prix" : 0.7},
    "article4" : {"produit" : "kiwi", "quantité" : 8, "prix" : 1.5}
}

# Dictionnaire pour définir les seuils personnalisés par produit (quantité au plus bas autorisée)
seuils = {
    "tomate": 5,
    "coco": 4,
    "pomme": 3,
    "kiwi": 6
}

# Fonction pour afficher l'inventaire du moment (produits et leur quantité)
def demande_inventaire() :
    maintenant = datetime.now()   # Variable pour faire apparaître le temps à un moment T
    print("Stock au ", maintenant.strftime("%d/%m/%Y %H:%M:%S"),":")  # La méthode .strftime permet de définir les formats 

    for i in inventaire:   # Boucle pour passer tous les articles de l'inventaire
        print(inventaire[i]["produit"], ":" , inventaire[i]["quantité"])   # Pour chaque article on montre le produit et la quantité

# Fonction pour vérifier si le stock est inférieur au seuil de chaque produit
def verification_seuil():
    for article in inventaire.values():   # On met .values() parce qu'on veut parcourir les valeurs, et non pas les clés du dictionnaire (article1, article2,...)
        seuil = seuils.get(article["produit"], 5)  # On utilise la méthode .get() pour aller chercher le seuil associé au produit dans le dictionnaire "seuils".
                                                   # Si le seuil n'est pas défini, il sera à 5 par défaut
        if article["quantité"] < seuil:
            print(f"Stock de {article['produit']} bas, achat nécessaire. (Seuil : {seuil})")

# Fonction pour obtenir la valeur totale du stock
def valeur_totale_stock():
    total = 0   # Déclaration de la variable "total"
    print("\nValeur du stock par produit :")

    for article in inventaire.values():   # On met .values() parce qu'on veut parcourir les valeurs, et non pas les clés du dictionnaire (article1, article2,...)
        valeur_article = article["quantité"] * article["prix"]   # Calcule la valeur totale par produit
        print(f"- {article['produit']} : {article['quantité']} x {article['prix']} € = {valeur_article:.2f} €")   # .2f est une instruction de formatage pour mettre 2 chiffres après la virgule
        total += valeur_article   # Pour calculer le total, on stocke la valeur totale d'un produit, puis on y ajoute les autres
    
    print(f"\nValeur totale du stock : {total:.2f} €\n") # .2f est une instruction de formatage pour mettre 2 chiffres après la virgule

# Fonction pour entrer du stock
def entree_stock():
    while True:  # Boucle pour gérer les erreurs d’utilisateur et répéter la demande tant que l’entrée est incorrecte. 
        produit = input("Quel produit à ajouter ? ").lower()   # Input pour saisir le produit. On met .lower() pour que la casse soit automatiquement mise en minuscule
        if produit not in liste_articles:   #  Au cas où l'utilisateur saisisse mal le produit
            print("Produit non trouvé. Les produits disponibles sont :", ", ".join(liste_articles))   # Méthode pour mettre un séparateur entre les éléments de la liste
            continue
        break

    quantite = int(input("Quantité à ajouter ? "))   # Input pour saisir la quantité

    for article in inventaire.values():   # Boucle pour rechercher dans l'inventaire
        if article["produit"] == produit:   # Si le produit saisi correspond à un produit de l'inventaire
            article["quantité"] += quantite   # Alors on ajoute la quantité saisie
            print(f"Vous avez ajouté {quantite} {produit}(s). Nouveau stock : {article['quantité']}")
            break

# Fonction pour sortir du stock
def sortie_stock():
    while True:   # Boucle pour gérer les erreurs d’utilisateur et répéter la demande tant que l’entrée est incorrecte.in
        produit = input("Quel produit à retirer ? ").lower()   # Input pour saisir le produit. On met .lower() pour que la casse soit automatiquement mise en minuscule
        if produit not in liste_articles:    #  Au cas où l'utilisateur saisisse mal le produit
            print("Produit non trouvé. Les produits disponibles sont :", ", ".join(liste_articles))   # Méthode pour mettre un séparateur entre les éléments de la liste
            continue
        break

    quantite = int(input("Quantité à retirer ? "))   # Input pour saisir la quantité

    for article in inventaire.values():   # Boucle pour rechercher dans l'inventaire
        if article["produit"] == produit:   # Si le produit saisi correspond à un produit de l'inventaire
            if article["quantité"] >= quantite:   # Si la quantité actuelle est supérieure à la quantité saisie
                article["quantité"] -= quantite   # Alors on enlève la quantité saisie
                print(f"Vous avez retiré {quantite} {produit}(s). Nouveau stock : {article['quantité']}")
            else:   # S'il n'y a pas assez de quantité actuellement
                print(f"Pas assez de stock pour {produit}.")  # S'il n'y a pas assez de quantité actuellement 
            break


# Déclaration de la variable tache
tache = ""

# Exploitation du système de gestion du stock
while True:
    tache = input("\nQue voulez-vous faire ? (inventaire, entrée, sortie, valeur) \n\nVotre choix : ").lower()   # Input pour saisir l'action à faire. On met .lower() pour que la casse soit automatiquement mise en minuscule

    # Liste de conditions pour vérifier que les mots clefs sont saisis dans l'input + appel des fonctions correspondantes 

    if "inventaire" in tache:   
        demande_inventaire()   
        verification_seuil()  

    elif "entrée" in tache:
        entree_stock()   

    elif "sortie" in tache:
        sortie_stock()   

    elif "valeur" in tache:
        valeur_totale_stock()   

    else:   # Si aucun des mots clefs ne sont saisis dans l'input
        print("Commande non reconnue. Veuillez réessayer. (inventaire, entrée, sortie, valeur)")

