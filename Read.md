# Scraper Welcome To The Jungle - Offres IT/Data Junior Remote

Ce projet est un scraper Python qui extrait les offres d'emploi **IT/Data** pour les profils **junior** (0 à 1 an d'expérience) en **full remote** sur le site [Welcome To The Jungle](https://www.welcometothejungle.com).

---

## Fonctionnalités

- Recherche les entreprises sur les pages listées de Welcome To The Jungle.
- Récupère les offres d'emploi pour les postes IT/Data.
- Filtrage automatique :
  - Niveau junior (`junior`, `débutant`, `entry level`)
  - Expérience ≤ 1 an (`0 an`, `0-1 an`, `moins d'1 an`, `1 an`)
  - Type de travail : Full Remote / Télétravail total
- Sauvegarde les résultats dans un fichier CSV `postes_it_data_remote.csv`.

---

## Prérequis

- Python 3.8+
- Google Chrome installé
- [ChromeDriver](https://sites.google.com/chromium.org/driver/) compatible avec votre version de Chrome
- Modules Python :

```bash
pip install -r requirements.txt


requirements.txt :
requests
beautifulsoup4
pandas
selenium



Utilisation

Cloner le dépôt :
git clone https://github.com/<votre-utilisateur>/entreprises_remote_WTTJ.git
cd entreprises_remote_WTTJ


Lancer le scraper :
python3 scrape_remote.py


Le script génèrera un fichier CSV postes_it_data_remote.csv contenant les résultats filtrés.


Configuration

Vous pouvez modifier le nombre de pages à scraper en changeant START_PAGE et END_PAGE dans scrape_remote.py.

Les mots-clés pour le filtrage des jobs se trouvent dans les listes :

KEYWORDS_JUNIOR

KEYWORDS_EXPERIENCE

KEYWORDS_ITDATA

KEYWORDS_REMOTE

Option --headless dans Chrome pour exécuter le scraper sans interface graphique.

Remarques

Le scraping utilise Selenium avec un délai aléatoire entre les pages pour limiter les risques de blocage.

Si le script est interrompu (Ctrl+C), les résultats partiels seront sauvegardés.

Compatible uniquement avec les offres disponibles sur le site France de Welcome To The Jungle.

Licence

Projet open-source, libre d'utilisation et de modification.