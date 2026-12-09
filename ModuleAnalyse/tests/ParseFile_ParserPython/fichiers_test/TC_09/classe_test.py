
# Classe représentant un compte bancaire
class CompteBancaire:

    def __init__(self, nom, solde_initial):
        self.nom = nom
        self.solde = solde_initial

    def afficher_solde(self):
        print(f"Solde de {self.nom} : {self.solde} €")


# Fonction pour effectuer un dépôt
def deposer(compte, montant):
    if montant <= 0:
        print("Montant invalide")
    else:
        compte.solde += montant
        print(f"Dépôt de {montant} € effectué")


# Fonction pour effectuer un retrait
def retirer(compte, montant):
    if montant <= 0:
        print("Montant invalide")
    elif montant > compte.solde:
        print("Solde insuffisant")
    else:
        compte.solde -= montant
        print(f"Retrait de {montant} € effectué")


# Fonction pour calculer les intérêts
def calculer_interets(compte, taux):
    return compte.solde * taux / 100


# Fonction principale
def main():

    # Création d'un compte
    compte = CompteBancaire("Alice", 1000)

    compte.afficher_solde()

    # Opérations bancaires
    deposer(compte, 500)
    retirer(compte, 200)

    # Calcul des intérêts
    interets = calculer_interets(compte, 2)

    print(f"Intérêts : {interets} €")

    compte.afficher_solde()


if __name__ == "__main__":
    main()





