from functools import lru_cache

# 1. Fonction pour créer un compte
def creer_compte(nom, solde_initial):
    account = {
        "nom": nom,
        "solde": solde_initial
    }
    return account


# 2. Fonction pour afficher les informations
def afficher_compte(compte):
    print(f"Titulaire : {compte['nom']}")
    print(f"Solde : {compte['solde']} €")


# 3. Fonction pour déposer de l'argent
def deposer(compte, montant):
    if montant <= 0:
        print("Montant invalide")
        return

    compte["solde"] += montant
    print(f"Dépôt de {montant} € effectué")


# 4. Fonction pour retirer de l'argent
def retirer(compte, montant):
    if montant <= 0:
        print("Montant invalide")
    elif montant > compte["solde"]:
        print("Solde insuffisant")
    else:
        compte["solde"] -= montant
        print(f"Retrait de {montant} € effectué")


# 5. Fonction décorée : calculer les intérêts
@lru_cache(maxsize=100)
def calculer_interets(solde, taux):
    return solde * taux / 100


# 6. Fonction principale
def main():
    compte = creer_compte("Alice", 1000)

    afficher_compte(compte)

    deposer(compte, 500)
    retirer(compte, 200)

    interets = calculer_interets(compte["solde"], 2)

    print(f"Intérêts : {interets} €")

    afficher_compte(compte)


# Lancement du programme
if __name__ == "__main__":
    main()




