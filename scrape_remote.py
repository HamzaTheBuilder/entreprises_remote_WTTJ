"""
Scraper Welcome To The Jungle
Recherche toutes les offres IT/Data junior, expérience ≤1 an, full remote / télétravail total
"""

import time
import random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException

# ----------------------
# Configuration Selenium
# ----------------------
chrome_options = Options()
chrome_options.add_argument("--headless")  # Exécution sans fenêtre
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=chrome_options)

# ----------------------
# Paramètres du scraping
# ----------------------
BASE_URL = "https://www.welcometothejungle.com/fr/companies?page={page}&query="
START_PAGE = 1
END_PAGE = 34
RESULTS = []

# Mots-clés pour filtrer les jobs
KEYWORDS_JUNIOR = ["junior", "débutant", "entry level"]
KEYWORDS_EXPERIENCE = ["0 an", "0-1 an", "moins d'1 an", "1 an"]
KEYWORDS_ITDATA = [
    "data", "analyst", "scientist", "engineer", "IT", "informatique",
    "developer", "dev", "support", "consultant", "operations", "ml", "machine learning", "dpo"
]
KEYWORDS_REMOTE = ["remote", "télétravail", "full remote", "télétravail total", "100% remote", "full télétravail"]

# ----------------------
# Fonctions
# ----------------------
def extract_companies():
    """Récupère les entreprises sur la page actuelle"""
    companies = []
    try:
        cards = driver.find_elements(By.CSS_SELECTOR, "a[data-testid='company-card']")
        for card in cards:
            name = card.text.strip()
            url = card.get_attribute("href")
            if name and url:
                companies.append({"name": name, "url": url})
    except Exception:
        pass
    return companies

def extract_jobs(company):
    """Récupère les jobs d'une entreprise et filtre selon les critères"""
    jobs_matching = []
    try:
        driver.get(company["url"] + "/jobs")
        time.sleep(random.uniform(2, 4))  # Délai pour charger la page

        job_cards = driver.find_elements(By.CSS_SELECTOR, "a[data-testid='job-card']")
        for job in job_cards:
            text = job.text.lower()
            title = job.text.split("\n")[0].strip() if job.text else ""

            is_junior = any(k in text for k in KEYWORDS_JUNIOR)
            is_exp_ok = any(k in text for k in KEYWORDS_EXPERIENCE)
            is_itdata = any(k in text for k in KEYWORDS_ITDATA)
            is_remote = any(k in text for k in KEYWORDS_REMOTE)

            if is_junior and is_exp_ok and is_itdata and is_remote:
                work_type = "Full Remote" if "remote" in text else "Télétravail Total"
                jobs_matching.append({
                    "Entreprise": company["name"],
                    "URL": company["url"],
                    "Poste": title.title(),
                    "Type de travail": work_type
                })
    except Exception:
        pass
    return jobs_matching

# ----------------------
# Scraping
# ----------------------
try:
    for page in range(START_PAGE, END_PAGE + 1):
        print(f"\n=== PAGE {page}/{END_PAGE} ===")
        driver.get(BASE_URL.format(page=page))
        time.sleep(random.uniform(2, 4))

        companies = extract_companies()
        print(f"Entreprises trouvées sur la page : {len(companies)}")

        for idx, company in enumerate(companies, 1):
            print(f"[{idx}/{len(companies)}] Analyse: {company['name']}")
            jobs = extract_jobs(company)
            if jobs:
                RESULTS.extend(jobs)
                print(f" → {len(jobs)} poste(s) ajouté(s)")
except KeyboardInterrupt:
    print("\n⚠ Interruption par l'utilisateur, sauvegarde des résultats partiels...")

finally:
    # ----------------------
    # Sauvegarde CSV
    # ----------------------
    if RESULTS:
        df = pd.DataFrame(RESULTS)
        df.to_csv("postes_it_data_remote.csv", index=False, encoding='utf-8-sig')
        print(f"\n✓ Résultats sauvegardés : postes_it_data_remote.csv ({len(RESULTS)} postes)")
    else:
        print("\n⚠ Aucun résultat trouvé")

    driver.quit()
