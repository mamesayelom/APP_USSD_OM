def Mon_condamné():
    print("vide")
def Reception_Internationale():
    print("vide")
def Compteur_KDO():
    print("vide")
def Transfert_International():
    print("vide")
def Reception_Internationale_transfert():
    print("vide")
def utiliser_mon_code_de_transfert_RIA():
    print("vide")
def Numeros_Favoris_transfert():
    print("vide")
def Pour_autre_numéro():
    print("vide")
def Pour_numéro_promobile():
    print("vide")
def Paiement_de_facture():
    print("vide")
def Paiement_de_biens_services():
    print("vide")
def Dons_et_cotisations():
    print("vide")
def Banques():
    print("vide")


import json
from datetime import datetime
code_secret="1234"
#Fonction qui permet de creer le fichier historiques_transactions.json
def creer_historiques_transactions():
    with open("historiques_transactions.json","w",encoding="utf-8") as f:
        json.dump([],f,indent=4,ensure_ascii=False)
    return []

#Fonction qui permet de charger le fichier historiques_transactions.json
def charger_transactions():
    try:
        with open("historiques_transactions.json","r",encoding="utf-8") as f:
            transactions=json.load(f)
        return transactions
    except FileNotFoundError:
        return creer_historiques_transactions()
    except json.JSONDecodeError:
        return creer_historiques_transactions()

#Fonction qui permet de sauvegarder une transaction
def sauvegarde_transactions(transaction):
    with open("historiques_transactions.json","w",encoding="utf-8") as f:
        json.dump(transaction,f,indent=4,ensure_ascii=False)

# def creer_historique_achats_credits_et_pass():
#     with open("historique_achats_credits_et_pass.json","w",encoding="utf-8") as f:
#         json.dump([],f,ensure_ascii=False)
#     return []
# def charger_historique_achats_credits_et_pass():
#     try:
#         with open("historique_achats_credits_et_pass.json","r",encoding="utf-8") as f:
#             historique_achats=json.load(f)
#         return historique_achats
#     except FileNotFoundError:
#         return creer_historique_achats_credits_et_pass()
#     except json.JSONDecodeError:
#         return creer_historique_achats_credits_et_pass() 
# def sauvegarder_historique_achats_credits_et_pass(achats_credits_et_pass):
#     with open("historique_achats_credits_et_pass.json","w",encoding="utf_8") as f:
#         json.dump(achats_credits_et_pass,f,indent=4,ensure_ascii=False)   
#Fonction qui permet de creer le fichier solde.json pour le solde initial
def creer_solde_initial():
    solde = {
    "solde_ini":100000
    }
    with open("solde.json","w",encoding="utf-8") as fichier:
        json.dump(solde,fichier,indent=4,ensure_ascii=False)
    return solde

#Fonction qui charge le fichier
def charger_solde():
    try:
        with open("solde.json","r",encoding="utf-8") as fichier:
            solde=json.load(fichier)
            return solde
    except FileNotFoundError:
        return creer_solde_initial()    
    except json.JSONDecodeError:
        return creer_solde_initial()

solde_ini=charger_solde()
solde=solde_ini["solde_ini"]

#Fonction qui permet de sauvegarder les modifications
def persister_solde(solde):
    with open("solde.json","w",encoding="utf-8") as f:
        json.dump(solde,f,indent=4,ensure_ascii=False)

#Fonction qui permet d'accrediter le solde quand on annule le dernier transfert
def accrediter_solde(montant):
    global solde
    solde= solde + montant
    solde_persister={
        "solde_ini":solde
    }
    persister_solde(solde_persister)

#Fonction qui permet de debiter le solde apres chaque transaction
def debiter_solde(montant):
    global solde
    solde= solde - montant
    solde_persister={
        "solde_ini":solde
    }
    persister_solde(solde_persister)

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

#Fonction qui permet d'afficher le menu principal et les differents sous menu
def AfficherMenu(options,message):
    print("-"*10,message,"-"*10)
    for i,option in enumerate(options,1):
        print(f"{i}:{option}")

#Fonction qui permet d'afficher un menu pour retourner au menu precedent
def Retour_au_Menu_precedent():
    print("\n\n----")
    print("9:Accueil")
    print("0:prec")

#Fonction qui permet d'afficher un menu pour confirmer ou annuler une transaction 
def Confirmer_Annuler_transaction():
    print("1:Confirmer")
    print("0:Annuler")

#Fonction pour verifier le code PIN avant de faire une transaction
def Verif_code_pin(fonction,message):
    while True:
        code=input(message)
        if not code.isnumeric():
            print("Erreur : veuillez entrer un nombre.")
        else:
            if code==code_secret:
                fonction()
                return Menu_principal()
            else:
                print("le code saisi est incorrect") 

#Fonction qui nous permet de verifier le solde compte Orange money
def Solde_compte_Orange_Money():
    solde=charger_solde()
    solde_ini=solde["solde_ini"]
    print(f"Votre solde compte orange money est de : {solde_ini} F")

#Fonction qui permet d'afficher le sous menu quand on clique sur consulter mes soldes.  
def Solde():
    while True:
        print("\n")
        AfficherMenu(["Solde compte Orange Money","Mon condamné","Reception Internationale","Compteur KDO"],"Mes soldes")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Verif_code_pin(Solde_compte_Orange_Money,"\nPour recevoir le solde de votre compte Orange Money par SMS, veuillez entrer votre code secret: ")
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

#Fonction qui nous permet de saisir un montant et de debiter le solde
def saisi_montant():
    global solde
    while True:
        montant=input("Veillez saisir le montant: ")
        if montant.isnumeric():
            montant=int(montant)
            if montant > solde:
                print(f"\nVotre solde compte Orange Money est insuffisant: {solde} FCFA",)
                return Menu_principal() 
            elif montant == 0:
                print("Vous ne pouvez pas effectuer cette transaction avec 0F")
            else:
                Confirmer_Annuler_transaction()
                choix=Faire_un_choix()
                match choix:
                    case 1:
                        debiter_solde(montant)
                        # solde=solde-montant
                        return montant
                    case 0:
                        return Menu_principal()
                    case _:
                        print("choix invalide")
                        return Menu_principal()

#Fonction qui permet de faire un tranfert national
def TransfertNational():
    while True:
        num=input("Saisir le numero du destinataire: ")
        if num.isdigit() and len(num)==9:
            if num[:2]=="77" or num[:2]=="78":
                montant=saisi_montant()
                print(f"Vous avez effectué un transfert de {montant} FCFA vers le {num}")
                print(f"Votre solde est de: {solde} FCFA")
                transfert={
                    "type":"Transfert",
                    "numero":num,
                    "montant":montant,
                    "statut":"envoyée",
                    "date": datetime.now().strftime("%d/%m/%Y %H:%M:%S") #Transformer la date en texte
                }
                Liste_transactions=charger_transactions()
                Liste_transactions.append(transfert)
                sauvegarde_transactions(Liste_transactions)
                return Menu_principal()
            else:
                print("Veuillez saisir un numero orange ou kirene")
        else:
            print("Le numero saisi est invalide")  

#Fonction qui permet d'annuler un transfert
def Annuler_un_transfert_vers_un_compte_OM():
    global solde
    Liste_transactions=charger_transactions()
    if len(Liste_transactions)==0:
        print("Auccun transfert n'a été effectué")
        return Menu_principal()
    else:
        print("-"*30,"Annuler le dernier transfert","-"*30)
        Confirmer_Annuler_transaction()
        choix=Faire_un_choix()
        match choix:
            case 1:
                dernier_transaction=Liste_transactions[-1]
                if dernier_transaction["statut"]=="annulée":
                    print("Dernière transfert dèja annulée")
                else:
                    Liste_transactions.remove(dernier_transaction)
                    accrediter_solde(dernier_transaction["montant"])
                    dernier_transaction["statut"]="annulée"
                    Liste_transactions.append(dernier_transaction)
                    sauvegarde_transactions(Liste_transactions)
                    print("Le transfere a été annuler avec succes et votre solde est de: ",solde)
                    Retour_au_Menu_precedent()
                    choix_retour=Faire_un_choix()
                    match choix_retour:
                        case 9|0:
                            return Menu_principal()
                        case _:
                            return Menu_principal() 
            case 0:
                return Menu_principal()
            case _:
                print("choix invalide")
                return Menu_principal()
  
#Fonction qui affiche le sous menu quand on clique sur Transfert
def Transfert():
    while True:
        print("\n")
        AfficherMenu(["Transfert National","Transfert International","Reception Internationale","utiliser mon code de transfert RIA","Annuler un transfert vers un compte OM","Numeros Favoris transfert"],"Transfert")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Verif_code_pin(TransfertNational,"\nVeuillez entrer votre code secret: ")
            case 2:
                return Transfert_International()
            case 3:
                return Reception_Internationale_transfert()
            case 4:
                return utiliser_mon_code_de_transfert_RIA()
            case 5:
                return Verif_code_pin(Annuler_un_transfert_vers_un_compte_OM,"\nVeuillez entrer votre code secret: ")
            case 6:
                return Numeros_Favoris_transfert()
            case 9 | 0:
                return Menu_principal()
            case _:
                print("choix invalide")

#Fonction qui permet d'acheter du credit pour son propre numero
def Credit_PourMonNuméro():
    montant=saisi_montant()
    print(f"Vous avez acheter du credit à {montant} FCFA")
    print(f"Votre solde est de: {solde} FCFA")

#Fonction qui permet d'acheter un pass internet   
def Acheter_Pass_Jour(montant,volume):
    global solde
    solde=solde-montant
    print(f"Vous avez acheté un pass Internet de {volume} pour {montant} FCFA.")
    print(f"Votre nouveau solde est de: {solde} FCFA")

#Fonction qui permet d'acheter un pass jour 300Mo
def Acheter_Pass_Jour_200F():
    Acheter_Pass_Jour(200,"300Mo")

#Fonction qui permet d'acheter un pass jour 1,5Go
def Acheter_Pass_Jour_500F():
    Acheter_Pass_Jour(500,"1,5Go")

#Fonction qui permet d'acheter un pass jour 5Go
def Acheter_Pass_Jour_1000F():
    Acheter_Pass_Jour(1000,"5Go")

#Fonction qui permet d'afficher les forfaits pour le pass Jour
def Forfaits_Pass_Jour():
    while True:
        AfficherMenu(["300Mo à 200F","1,5Go à 500F","5Go à 1000F"],"Je choisi mon pass internet")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Verif_code_pin(Acheter_Pass_Jour_200F,"\nVeuillez entrer votre code secret: ")
            case 2:
                return Verif_code_pin(Acheter_Pass_Jour_500F,"\nVeuillez entrer votre code secret: ")
            case 3:
                return Verif_code_pin(Acheter_Pass_Jour_1000F,"\nVeuillez entrer votre code secret: ")
            case 9:
                return Menu_principal()
            case 0:
                return Type_Pass_internet()
            case _:
                print("choix invalide")

#Fonction qui permet d'afficher le sous menu quant on clique sur Pass Internet
def Type_Pass_internet():
    while True:
        AfficherMenu(["Pass Jour","Pass Nuit"],"Je choisi mon type de Pass Internet")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Forfaits_Pass_Jour()
            case 2:
                print("Acheter pass nuit")
            case 9:
                return Menu_principal()
            case 0:
                return Pour_mon_numero()
            case _:
                print("choix invalide")

#Fonction qui affiche le sous menu quand on clique sur Pour mon numéro
def Pour_mon_numero():
    while True:
        print("\n")
        AfficherMenu(["du crédit téléphonique","Pass Internet"],"J'achète pour mon numéro")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
               return Verif_code_pin(Credit_PourMonNuméro,"\nVeuillez entrer votre code secret: ")
            case 2:
                return Type_Pass_internet()
            case 9:
                return Menu_principal()
            case 0:
                return Achats_credit()
            case _:
                print("choix invalide")

#Fonction qui affiche le sous menu quand on clique sur Achats:Crédit et Pass
def Achats_credit():
    while True:
        print("\n")
        AfficherMenu(["Pour mon numéro","Pour un autre numéro Orange ou Kirene","Pour un numéro Promobile"],"Achats du Crédit")
        Retour_au_Menu_precedent()
        choix=Faire_un_choix()
        match choix:
            case 1:
                return Pour_mon_numero()
            case 2:
                return Pour_autre_numéro()
            case 3:
                return Pour_numéro_promobile()
            case 9 | 0:
                return Menu_principal()
            case _:
                print("choix invalide")

#Fonction qui affiche le sous menu quand on clique sur Services financiers
def Services_financiers():
    while True:
        print("\n")
        AfficherMenu(["Paiement de facture","Paiement biens et services","Dons et cotisations","Banques"],"Services Financiers")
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

#Fonction qui affiche le menu principal
def Menu_principal():
    while True:
        AfficherMenu(["Solde de mes comptes","Transfert","Achats:Crédit et Pass","Services financiers"],"Menu principal")
        choix= Faire_un_choix()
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

#Fonction pour le programme principal
def main():
    USSD="#144#"
    while True:
        nbr=input("Veuillez tapper #144# pour utilisser nos services: ").strip()
        if nbr==USSD:
            return Menu_principal()

main()


