# 🧹 Nettoyage et Analyse de Données E-commerce (Python / Pandas)

## 🎯 Contexte de la mission
Un site de vente de sneakers en ligne souhaitait rendre son export brut de commandes exploitable pour sa comptabilité et analyser ses ventes. Le fichier initial (`commandes_brutes.csv`) contenait des doublons, des erreurs de saisie, des valeurs manquantes et des formats de dates ou de prix incohérents.

## 🛠️ Étapes de nettoyage réalisées
* **Suppression des doublons :** Élimination des commandes enregistrées en double.
* **Gestion des valeurs manquantes :** 
  * Suppression des lignes inexploitables (sans nom de client ou sans prix).
  * Conservation des commandes sans adresse e-mail en remplaçant le vide par `"non renseigné"` afin de ne pas fausser le chiffre d'affaires.
* **Uniformisation du texte :** Suppression des espaces parasites (`.strip()`) et standardisation de la casse (`client` et `produit` en format Titre, `email` en minuscules).
* **Nettoyage financier :** Retrait des symboles monétaires (`€`), remplacement des virgules par des points, conversion en format numérique (`float`) et filtrage des montants négatifs aberrants.
* **Harmonisation des dates :** Conversion des formats mixtes (`JJ/MM/AAAA` et `AAAA-MM-JJ`) vers la norme internationale `AAAA-MM-JJ`.

## 📊 Indicateurs commerciaux générés
Une fois la base de données assainie (`commandes_propres.csv`), le script calcule automatiquement :
* **Le chiffre d'affaires global valide :** `531.0 €`
* **La répartition du chiffre d'affaires par modèle :**
  * Air Max 90 : `241.0 €`
  * Jordan 1 : `180.0 €`
  * Dunk Low : `110.0 €`

## 💻 Technologies utilisées
* **Python 3**
* **Pandas** (manipulation, nettoyage et agrégation de données)

## 🚀 Utilisation
1. Placer le fichier brut `commandes_brutes.csv` dans le même dossier que le script.
2. Exécuter le script Python :
   ```bash
   python nettoyage_commandes.py
   ```
3. Le fichier nettoyé est automatiquement exporté sous le nom `commandes_propres.csv` et les statistiques s'affichent dans le terminal.
