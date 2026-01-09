solde=100000
code_secret="1234"
#Fonction pour le menu principal
def Faire_un_choix():
    while True:
        choix=input("\nFaites votre choix: ")
        if choix.isnumeric():
            choix=int(choix)
            break
        else:
            print("Erreur : veuillez entrer un nombre.")
    return choix

def Retour_au_Menu_precedent():
    print("\n\n----")
    print("9:Accueil")
    print("0:prec")

def Solde_compte_Orange_Money():
    while True:
        code=input("\nPour recevoir le solde de votre compte Orange Money par SMS, veuillez entrer votre code secret: ")
        if not code.isnumeric():
            print("Erreur : veuillez entrer un nombre.")
        else:
            if code==code_secret:
                print(f"Votre solde compte orange money est de : {solde}F")
                return Menu_principal()
            else:
                print("le code saisi est incorrect")

def Mon_condamné():
    print("vide")
def Reception_Internationale():
    print("vide")
def Compteur_KDO():
    print("vide")

def Solde():
    while True:
        print("\n")
        print("-"*30,"Solde","-"*30)
        print("1:Solde compte Orange Money")
        print("2:Mon condamné")
        print("3:Reception Internationale")
        print("4:Compteur KDO")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Solde_compte_Orange_Money()
            case 2:
                return Mon_condamné()
            case 3:
                return Reception_Internationale()
            case 4:
                return Compteur_KDO()
            case 9 | 0:
                return Menu_principal()
            case _:
                print("choix invalide")

def saisi_montant(message):    
    global solde
    while True:
        montant=input("Veillez saisir le montant: ")
        if montant.isnumeric():
            montant=int(montant)
            if montant > solde:
                print(f"\nVotre solde compte Orange Money est insuffisant: {solde} FCFA",)
                return Menu_principal() 
            else:
                solde=solde-montant
                print(message,montant," FCFA")
                print(f"Le solde restant est de :{solde}")
                return Menu_principal()
        else:
            print("Erreur : veuillez entrer un nombre.")

def Transfert_National():
    while True:
        num=input("Saisir le numero du destinataire: ")
        if num.isdigit() and len(num)==9:
            if num[:2]=="77" or num[:2]=="78":
                return saisi_montant(f"Vous avez effectuer un transfere vers {num} avec montant de ")

            else:
                print("Veuillez saisir un numero orange ou kirene")
        else:
            print("Le numero saisi est invalide")
    
    
def Transfert_International():
    print("vide")
def Reception_Internationale_transfert():
    print("vide")
def utiliser_mon_code_de_transfert_RIA():
    print("vide")
def Annuler_un_transfert_vers_un_compte_OM():
    print("vide")
def Numeros_Favoris_transfert():
    print("vide")
def Transfert():
    while True:
        print("\n")
        print("-"*30,"Transfert","-"*30)
        print("1:Transfert National")
        print("2:Transfert International")
        print("3:Reception Internationale")
        print("4:utiliser mon code de transfert RIA")
        print("5:Annuler un transfert vers un compte OM")
        print("6:Numeros Favoris transfert")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Transfert_National()
            case 2:
                return Transfert_International()
            case 3:
                return Reception_Internationale_transfert()
            case 4:
                return utiliser_mon_code_de_transfert_RIA()
            case 5:
                return Annuler_un_transfert_vers_un_compte_OM()
            case 6:
                return Numeros_Favoris_transfert()
            case 9 | 0:
                return Menu_principal()
            case _:
                print("choix invalide")

def Pour_mon_numéro():
    saisi_montant("Vous avez acheter du credit a ")

def Pour_autre_numéro():
    print("vide")
def Pour_numéro_promobile():
    print("vide")
def Achats_credit():
    while True:
        print("\n")
        print("-"*30,"Achats du Crédit","-"*30)
        print("1:Pour mon numéro")
        print("2:Pour un autre numéro Orange ou Kirene")
        print("3:Pour un numéro Promobile")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Pour_mon_numéro()
            case 2:
                return Pour_autre_numéro()
            case 3:
                return Pour_numéro_promobile()
            case 9 | 0:
                return Menu_principal()
            case _:
                print("choix invalide")

def Paiement_de_facture():
    print("vide")
def Paiement_de_biens_services():
    print("vide")
def Dons_et_cotisations():
    print("vide")
def Banques():
    print("vide")

def Services_financiers():
    while True:
        print("\n")
        print("-"*30,"Services Financiers","-"*30)
        print("1:Paiement de facture")
        print("2:Paiement biens et services")
        print("3:Dons et cotisations")
        print("4:Banques")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Paiement_de_facture()
            case 2:
                return Paiement_de_biens_services()
            case 3:
                return Dons_et_cotisations()
            case 4:
                return Banques()
            case 9 | 0:
                return Menu_principal()
            case _:
                print("choix invalide")
    
def Menu_principal():
    while True:
        print("-"*10,"Menu principal","-"*10)
        print("1:Solde de mes comptes")
        print("2:Transfert")
        print("3:Acheter du crédit")
        print("4:Services financiers")
        
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Solde()
            case 2:
                return Transfert()
            case 3:
                return Achats_credit()
            case 4:
                return Services_financiers()
            case _:
                print("choix invalide")

def main():
    USSD="#144#"
    while True:
        nbr=input("Veuillez tapper #144# pour utilisser nos services: ").strip()
        if nbr==USSD:
            return Menu_principal()
main()


