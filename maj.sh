cat << 'EOF' > maj.sh
#!/bin/bash
BASE="https://github.io"
DATE=$(date +%Y-%m-%d)

{
  echo '<?xml version="1.0" encoding="UTF-8"?>'
  echo '<urlset xmlns="http://sitemaps.org">'
  echo "  <url><loc>${BASE}</loc><lastmod>${DATE}</lastmod><priority>1.0</priority></url>"
  find . -not -path '*/.*' \( -iname "*.pdf" -o -iname "*.html" \) ! -name "index.html" | sort | while read -r f; do
    clean="${f#./}"
    encoded=$(printf '%s' "$clean" | sed 's/ /%20/g')
    echo "  <url><loc>${BASE}${encoded}</loc><lastmod>${DATE}</lastmod><priority>0.8</priority></url>"
  done
  echo '</urlset>'
} > sitemap.xml

printf "User-agent: *\nAllow: /\n\nSitemap: ${BASE}sitemap.xml\n" > robots.txt
echo "Fichiers generes avec succes !"
EOF
