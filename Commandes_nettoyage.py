import pandas as pd
pd.set_option("display.max_columns", None)

df = pd.read_csv("commandes_brutes.csv", sep=";", encoding="utf-8")
print(df)
df.info()

"""1. Les cases vides (Non-Null Count) : 
Le tableau fait 8 lignes au total, mais client, email et prix n'ont que 7 non-null. 
--> Tu vois immédiatement qu'il y a 1 case vide dans chacune de ces 3 colonnes.
2. Les types de données (Dtype) : 
prix et date_commande sont actuellement vus comme du texte (str). 
Tu as donc la preuve technique qu'il faudra les convertir pour pouvoir faire des calculs ou trier par date."""

""" supprimer les doublons"""
df = df.drop_duplicates() #pour suprimer lucas

"""corriger email vide"""
df["email"] = df["email"].fillna("non renseigné")  #donc ici le 103 qui ets vide. le "non renseigné" en minuscule car c'est le format de base, comme ça c'est  propre direct



"""supprimé celles qui ont pas d'infos vitals (prix, client, mail)"""
df = df.dropna(subset=["client", "prix"])



"""Uniformiser le texte """
df["client"] = df["client"].str.strip().str.title()
df["email"] = df["email"].str.strip().str.lower()
df["produit"] = df["produit"].str.strip().str.title()

"""gerer les prix"""
df["prix"] = df["prix"].str.replace("€", "")
df["prix"] = df["prix"].str.replace(",", ".").str.strip()
df["prix"] = df["prix"].astype(float)
df = df[df["prix"] > 0]


"""gerer la date"""
df["date_commande"] = pd.to_datetime(df["date_commande"], errors="coerce", format="mixed")
# 2. Changer le format d'affichage (ex: JJ-MM-AAAA)
df["date_commande"] = df["date_commande"].dt.strftime("%Y-%m-%d")

"""Maintenant que le tableau est propre, regarder la rentabilité
Chiffre d'affaire sur le mois : 
Chiffre d'affaire par produit : 
"""
CA_mois = df["prix"].sum()
totaux_par_produit = df.groupby("produit")["prix"].sum()

print(df)
df.to_csv("commandes_propres.csv", index=False)
print(f"Chiffre d'affaires total : {CA_mois} €")
print(totaux_par_produit)