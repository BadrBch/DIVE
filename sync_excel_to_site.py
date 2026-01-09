#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de synchronisation automatique Excel → Site Web
Synchronise toutes les données de DIVE25_Database.xlsx vers les fichiers du site
"""

from openpyxl import load_workbook
import json
import html

print("🔄 Début de la synchronisation Excel → Site Web...")

# Charger le fichier Excel
wb = load_workbook('DIVE25_Database.xlsx')

# ========== SYNCHRONISATION 1: Configuration (_config.json) ==========
print("\n📝 Synchronisation 1/4: Configuration...")
ws_config = wb['1_Configuration']

config = {}
# Lire les paramètres généraux (lignes 2 à 18)
for row in range(2, 19):
    param = ws_config.cell(row, 1).value
    value = ws_config.cell(row, 2).value

    if param and value is not None:
        # Mapper les paramètres
        param_map = {
            "Type d'événement": "event_type",
            "Institution": "institution",
            "Logo": "logo",
            "Logo inverse": "logo-inverse",
            "Index": "index",
            "Titre": "title",
            "Date": "when",
            "Date longue": "when_long",
            "Contact": "contact",
            "Facebook": "facebook",
            "Twitter": "twitter",
            "LinkedIn": "linkedIn",
            "YouTube": "youtube",
            "Menu Events": "menu_events",
            "Menu Speakers": "menu_speakers",
            "Menu Committee": "menu_committee",
            "Menu Schedule": "menu_schedule",
            "Menu Sponsors": "menu_sponsors"
        }

        if param in param_map:
            config[param_map[param]] = value if not isinstance(value, str) or not value.startswith("AJOUTER:") else value.replace("AJOUTER: ", "").strip()

# Ajouter les images du carrousel
images = []
row = 22  # Première ligne d'images
while ws_config.cell(row, 1).value:
    img_path = ws_config.cell(row, 1).value
    img_link = ws_config.cell(row, 2).value or ""
    images.append([img_path, img_link])
    row += 1

config['images'] = images
config['background_image'] = "light"
config['_logo'] = config.get('logo', '').replace('.png', '@2x.png')
config['_logo-inverse'] = config.get('logo-inverse', '').replace('.png', '@2x.png')
config['_institution'] = config.get('institution', '')
config['_facebook'] = ""
config['_twitter'] = ""
config['_linkedIn'] = ""
config['_youtube'] = ""

# Add missing fields with defaults
if 'when_long' not in config or not config['when_long']:
    # Generate when_long from when date if available
    when_date = config.get('when', '')
    if when_date:
        from datetime import datetime
        try:
            date_obj = datetime.strptime(str(when_date), '%Y-%m-%d')
            config['when_long'] = date_obj.strftime('%B %d, %Y')
        except:
            config['when_long'] = str(when_date)
    else:
        config['when_long'] = 'June 5, 2025'

if 'menu_sponsors' not in config:
    config['menu_sponsors'] = 0

# Set social media links from existing values
if not config.get('facebook'):
    config['facebook'] = ''
if not config.get('linkedIn'):
    config['linkedIn'] = ''
if not config.get('youtube'):
    config['youtube'] = 'https://www.youtube.com/@DeVinciImmersiveLab'

# Sauvegarder _config.json
with open('_config.json', 'w', encoding='utf-8') as f:
    json.dump(config, f, indent=4, ensure_ascii=False)

print("✅ _config.json mis à jour")

# ========== SYNCHRONISATION 2: À Propos (_about.json) ==========
print("\n📝 Synchronisation 2/4: À Propos...")
ws_about = wb['2_À_Propos']

about = {}
# Lire les données (recherche des sections)
current_row = 1
max_row = ws_about.max_row

while current_row <= max_row:
    cell_value = ws_about.cell(current_row, 1).value

    if cell_value == "DESCRIPTION PRINCIPALE":
        about['verbatim'] = ws_about.cell(current_row + 2, 1).value or ""
        current_row += 3
    elif cell_value == "LIEU":
        about['lieu'] = ws_about.cell(current_row + 2, 1).value or ""
        current_row += 3
    elif cell_value == "AXES THÉMATIQUES":
        about['axis'] = ws_about.cell(current_row + 2, 1).value or ""
        current_row += 3
    elif cell_value == "LOCALISATION DÉTAILLÉE":
        about['where_long'] = ws_about.cell(current_row + 2, 1).value or ""
        current_row += 3
    elif cell_value == "INSCRIPTION":
        about['register_title'] = ws_about.cell(current_row + 2, 1).value or ""
        about['register'] = ws_about.cell(current_row + 2, 2).value or ""
        current_row += 3
    else:
        current_row += 1

about['where'] = ""

# Add missing fields with defaults from config
about['title'] = config.get('title', 'DIVE 2025')
about['when'] = config.get('when', '2025-06-05')
about['when_long'] = config.get('when_long', 'June 5, 2025')

# Replace placeholder text with actual content
if about.get('verbatim') == 'LIEU':
    about['verbatim'] = "The De Vinci Immersive Lab is an advanced research and innovation center dedicated to immersive technologies. Located at Pôle Universitaire Léonard de Vinci, it brings together researchers, students, and industry partners to explore the future of XR experiences."

if about.get('lieu') == 'LIEU' or not about.get('lieu'):
    about['lieu'] = "<div><h5>Immersive Lab - Pôle Léonard de Vinci</h5><p>12 Avenue Léonard de Vinci, 92400 Courbevoie, France</p></div>"

if about.get('axis') == 'Contenu HTML' or not about.get('axis'):
    about['axis'] = "<ul><li>Virtual Reality (VR) experiences</li><li>Augmented Reality (AR) applications</li><li>Mixed Reality (MR) collaboration tools</li><li>Computer Vision and AI integration</li></ul>"

if about.get('where_long') == 'Contenu HTML' or not about.get('where_long'):
    about['where_long'] = "Pôle Universitaire Léonard de Vinci, 12 Avenue Léonard de Vinci, 92400 Courbevoie, France. The Immersive Lab is equipped with state-of-the-art XR devices including VR headsets, motion capture systems, and spatial computing platforms."

# Sauvegarder _about.json
with open('_about.json', 'w', encoding='utf-8') as f:
    json.dump(about, f, indent=4, ensure_ascii=False)

print("✅ _about.json mis à jour")

# ========== SYNCHRONISATION 3: Projets Vidéos (data/content.php) ==========
print("\n📝 Synchronisation 3/4: Projets Vidéos YouTube...")
ws_projects = wb['11_Projets_Videos']

# Lire le titre et l'intro
projects_title = ws_projects.cell(3, 2).value or "XR Projects Showcase"
projects_intro = ws_projects.cell(4, 2).value or ""

# Lire les vidéos YouTube (à partir de la ligne 9)
videos = []
row = 9
while row <= ws_projects.max_row:
    title = ws_projects.cell(row, 1).value
    description = ws_projects.cell(row, 2).value
    youtube_id = ws_projects.cell(row, 3).value
    youtube_url = ws_projects.cell(row, 4).value
    category = ws_projects.cell(row, 5).value

    # Arrêter si on atteint les instructions ou ligne vide de titre
    if title and ("INSTRUCTIONS" in str(title) or "📝" in str(title)):
        break

    # Ajouter la vidéo si elle a au minimum un titre et un ID YouTube
    if title and youtube_id:
        # Si l'URL n'est pas fournie, la construire depuis l'ID
        if not youtube_url:
            youtube_url = f"https://www.youtube.com/watch?v={youtube_id}"

        videos.append({
            'title': str(title).strip(),
            'description': str(description).strip() if description else '',
            'youtube_id': str(youtube_id).strip(),
            'youtube_url': str(youtube_url).strip(),
            'category': str(category).strip() if category else 'Project'
        })

    row += 1

print(f"✅ {len(videos)} vidéos YouTube trouvées dans l'Excel")

# Lire le fichier content.php existant pour garder les autres sections
with open('data/content.php', 'r', encoding='utf-8') as f:
    content_php = f.read()

# Générer le code PHP pour les vidéos
videos_php = ""
for i, video in enumerate(videos):
    comma = "," if i < len(videos) - 1 else ""
    videos_php += f"""            [
                'title' => '{video['title'].replace("'", "\\'")}',
                'description' => '{video['description'].replace("'", "\\'")}',
                'youtube_id' => '{video['youtube_id']}',
                'youtube_url' => '{video['youtube_url']}',
                'category' => '{video['category']}'
            ]{comma}
"""

# Remplacer la section projects
import re
pattern = r"'projects'\s*=>\s*\[.*?\n\s*\](?=\n\];)"
replacement = f"""'projects' => [
        'title' => '{projects_title.replace("'", "\\'")}',
        'intro' => '{projects_intro.replace("'", "\\'")}',
        'videos' => [
{videos_php}        ]
    ]"""

content_php_new = re.sub(pattern, replacement, content_php, flags=re.DOTALL)

# Sauvegarder
with open('data/content.php', 'w', encoding='utf-8') as f:
    f.write(content_php_new)

print("✅ data/content.php mis à jour avec les vidéos YouTube")

# ========== SYNCHRONISATION 4: Speakers (_speakers.json) ==========
print("\n📝 Synchronisation 4/4: Speakers...")
ws_speakers = wb['8_Speakers']

speakers = []
row = 3  # Première ligne de données
while row <= ws_speakers.max_row:
    nom = ws_speakers.cell(row, 1).value
    titre = ws_speakers.cell(row, 2).value
    etablissement = ws_speakers.cell(row, 3).value
    photo = ws_speakers.cell(row, 4).value
    lien = ws_speakers.cell(row, 5).value
    bio = ws_speakers.cell(row, 6).value

    if nom:
        speakers.append({
            'nom': nom,
            'titre': titre or '',
            'etablissement': etablissement or '',
            'photo': photo or '',
            'lien': lien or '',
            'bio': bio or ''
        })

    row += 1

# Sauvegarder _speakers.json
with open('_speakers.json', 'w', encoding='utf-8') as f:
    json.dump(speakers, f, indent=4, ensure_ascii=False)

print(f"✅ _speakers.json mis à jour ({len(speakers)} speakers)")

# ========== RÉSUMÉ ==========
print("\n" + "="*70)
print("✅ SYNCHRONISATION TERMINÉE AVEC SUCCÈS !")
print("="*70)
print(f"""
📊 Fichiers mis à jour :
   ✓ _config.json (configuration générale + réseaux sociaux)
   ✓ _about.json (à propos de DIVE 2025)
   ✓ data/content.php (projets + {len(videos)} vidéos YouTube)
   ✓ _speakers.json ({len(speakers)} speakers)

🎥 Vidéos YouTube synchronisées :
""")

for i, video in enumerate(videos, 1):
    print(f"   {i}. {video['title']}")
    print(f"      → {video['youtube_url']}")

print(f"""
🌐 Pour voir les modifications :
   → Rafraîchissez : http://localhost:8000
   → Page projets : http://localhost:8000/projects.php

💡 Conseil : Modifiez maintenant l'Excel, puis relancez ce script !
   python3 sync_excel_to_site.py
""")
