import os
import urllib.parse
from datetime import datetime

# Configuration de base
BASE_URL = "https://had-lot.github.io/prepas/"
DOSSIER_RACINE = "."
FICHIER_SORTIE = "sitemap.xml"

# Extensions à inclure dans le référencement Google
EXTENSIONS_VALIDES = (".pdf", ".html")

def generer_sitemap():
    urls = []
    date_jour = datetime.now().strftime("%Y-%m-%d")

    # Ajouter la page d'accueil en priorité maximale
    urls.append(f"""  <url>
    <loc>{BASE_URL}</loc>
    <lastmod>{date_jour}</lastmod>
    <priority>1.0</priority>
  </url>""")

    # Parcourir tous les sous-dossiers pour lister les PDF
    for racine, dossiers, fichiers in os.walk(DOSSIER_RACINE):
        # Ignorer les dossiers cachés (.git, .github, etc.)
        dossiers[:] = [d for d in dossiers if not d.startswith(".")]

        for fichier in sorted(fichiers):
            if fichier.lower().endswith(EXTENSIONS_VALIDES) and fichier != "index.html":
                chemin_relatif = os.path.relpath(os.path.join(racine, fichier), DOSSIER_RACINE)
                # Convertir les antislashs Windows (\) en slashs URL (/)
                chemin_url = chemin_relatif.replace("\\", "/")
                # Encoder proprement les espaces et accents pour Google
                chemin_encode = urllib.parse.quote(chemin_url)
                url_complete = BASE_URL + chemin_encode

                urls.append(f"""  <url>
    <loc>{url_complete}</loc>
    <lastmod>{date_jour}</lastmod>
    <priority>0.8</priority>
  </url>""")

    # Assembler le fichier XML final
    contenu_xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    contenu_xml += '<urlset xmlns="http://sitemaps.org">\n'
    contenu_xml += "\n".join(urls)
    contenu_xml += "\n</urlset>\n"

    with open(FICHIER_SORTIE, "w", encoding="utf-8") as f:
        f.write(contenu_xml)

    print(f"Succès : {len(urls)} liens enregistrés dans {FICHIER_SORTIE}.")

if __name__ == "__main__":
    generer_sitemap()
