import os
import urllib.parse
from datetime import datetime

# Configuration de base
BASE_URL = "https://had-lot.github.io/prepas/"
DOSSIER_RACINE = "."
FICHIER_SITEMAP = "sitemap.xml"
FICHIER_ROBOTS = "robots.txt"

# Extensions à inclure dans le référencement Google
EXTENSIONS_VALIDES = (".pdf", ".html")


def generer_sitemap_et_robots():
    urls = []
    date_jour = datetime.now().strftime("%Y-%m-%d")

    # 1. Page d'accueil en priorité maximale
    urls.append(f"""  <url>
    <loc>{BASE_URL}</loc>
    <lastmod>{date_jour}</lastmod>
    <priority>1.0</priority>
  </url>""")

    # 2. Parcours de tous les sous-dossiers pour lister les PDF et pages HTML
    for racine, dossiers, fichiers in os.walk(DOSSIER_RACINE):
        dossiers[:] = [d for d in dossiers if not d.startswith(".")]

        for fichier in sorted(fichiers):
            if fichier.lower().endswith(EXTENSIONS_VALIDES) and fichier != "index.html":
                chemin_relatif = os.path.relpath(os.path.join(racine, fichier), DOSSIER_RACINE)
                chemin_url = chemin_relatif.replace("\\", "/")
                chemin_encode = urllib.parse.quote(chemin_url)
                url_complete = BASE_URL + chemin_encode

                urls.append(f"""  <url>
    <loc>{url_complete}</loc>
    <lastmod>{date_jour}</lastmod>
    <priority>0.8</priority>
  </url>""")

        # 3. Écriture du sitemap.xml avec le bon xmlns officiel
    contenu_xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    contenu_xml += '<urlset xmlns="http://sitemaps.org">\n'
    contenu_xml += "\n".join(urls)
    contenu_xml += "\n</urlset>\n"


    with open(FICHIER_SITEMAP, "w", encoding="utf-8") as f:
        f.write(contenu_xml)

    # 4. Création du robots.txt pour guider le robot Google
    contenu_robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}{FICHIER_SITEMAP}\n"
    with open(FICHIER_ROBOTS, "w", encoding="utf-8") as f:
        f.write(contenu_robots)

    print(f"Succès : {len(urls)} liens enregistrés dans {FICHIER_SITEMAP} et {FICHIER_ROBOTS} généré.")


if __name__ == "__main__":
    generer_sitemap_et_robots()
