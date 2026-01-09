#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour créer une base de données Excel avec toutes les données du site DIVE25
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import json

# Charger les données JSON
with open('_config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

with open('_about.json', 'r', encoding='utf-8') as f:
    about = json.load(f)

with open('_speakers.json', 'r', encoding='utf-8') as f:
    speakers = json.load(f)

# Créer un nouveau classeur Excel
wb = Workbook()

# Supprimer la feuille par défaut
if 'Sheet' in wb.sheetnames:
    wb.remove(wb['Sheet'])

# Styles
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
section_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
section_font = Font(bold=True, size=11)

def format_header(ws, row_num, start_col, end_col):
    """Formater l'en-tête d'un tableau"""
    for col in range(start_col, end_col + 1):
        cell = ws.cell(row=row_num, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)

def format_section(ws, row_num, col_num, text):
    """Formater une section"""
    cell = ws.cell(row=row_num, column=col_num)
    cell.value = text
    cell.fill = section_fill
    cell.font = section_font
    cell.alignment = Alignment(horizontal='left', vertical='center')

def auto_adjust_column_width(ws):
    """Ajuster automatiquement la largeur des colonnes"""
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        for cell in column:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except:
                pass
        adjusted_width = min(max_length + 2, 60)
        ws.column_dimensions[column_letter].width = adjusted_width

# ========== ONGLET 1: CONFIGURATION GÉNÉRALE ==========
ws_config = wb.create_sheet("1_Configuration")
ws_config.append(["PARAMÈTRE", "VALEUR", "DESCRIPTION"])
format_header(ws_config, 1, 1, 3)

config_data = [
    ["Type d'événement", config.get("event_type", ""), "Type de l'initiative"],
    ["Institution", config.get("institution", ""), "Nom de l'institution"],
    ["Logo", config.get("logo", ""), "Fichier logo principal"],
    ["Logo inverse", config.get("logo-inverse", ""), "Fichier logo inverse"],
    ["Index", config.get("index", ""), "Titre court de l'événement"],
    ["Titre", config.get("title", ""), "Titre complet"],
    ["Date", config.get("when", ""), "Date de l'événement"],
    ["Date longue", config.get("when_long", ""), "Date en format long"],
    ["Contact", config.get("contact", ""), "Email de contact"],
    ["Facebook", config.get("facebook", ""), "URL Facebook"],
    ["Twitter", config.get("twitter", ""), "URL Twitter"],
    ["LinkedIn", config.get("linkedIn", ""), "URL LinkedIn"],
    ["YouTube", config.get("youtube", ""), "URL YouTube - AJOUTER: https://www.youtube.com/@DeVinciImmersiveLab"],
    ["Menu Events", config.get("menu_events", 0), "Afficher menu événements (1=oui, 0=non)"],
    ["Menu Speakers", config.get("menu_speakers", 0), "Afficher menu speakers (1=oui, 0=non)"],
    ["Menu Committee", config.get("menu_committee", 0), "Afficher menu comité (1=oui, 0=non)"],
    ["Menu Schedule", config.get("menu_schedule", 0), "Afficher menu programme (1=oui, 0=non)"],
    ["Menu Sponsors", config.get("menu_sponsors", 0), "Afficher menu sponsors (1=oui, 0=non)"],
]

for row in config_data:
    ws_config.append(row)

# Images du carrousel
ws_config.append([])
format_section(ws_config, ws_config.max_row, 1, "IMAGES DU CARROUSEL")
ws_config.append(["IMAGE", "LIEN"])
format_header(ws_config, ws_config.max_row, 1, 2)

for img in config.get("images", []):
    ws_config.append([img[0], img[1] if len(img) > 1 else ""])

auto_adjust_column_width(ws_config)

# ========== ONGLET 2: À PROPOS ==========
ws_about = wb.create_sheet("2_À_Propos")

# Verbatim
format_section(ws_about, 1, 1, "DESCRIPTION PRINCIPALE")
ws_about.append(["Contenu HTML"])
format_header(ws_about, ws_about.max_row, 1, 1)
ws_about.append([about.get("verbatim", "")])
ws_about.row_dimensions[ws_about.max_row].height = 80
ws_about.cell(ws_about.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')

# Lieu
ws_about.append([])
format_section(ws_about, ws_about.max_row, 1, "LIEU")
ws_about.append(["Contenu HTML"])
format_header(ws_about, ws_about.max_row, 1, 1)
ws_about.append([about.get("lieu", "")])
ws_about.row_dimensions[ws_about.max_row].height = 60
ws_about.cell(ws_about.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')

# Axes thématiques
ws_about.append([])
format_section(ws_about, ws_about.max_row, 1, "AXES THÉMATIQUES")
ws_about.append(["Contenu HTML"])
format_header(ws_about, ws_about.max_row, 1, 1)
ws_about.append([about.get("axis", "")])
ws_about.row_dimensions[ws_about.max_row].height = 80
ws_about.cell(ws_about.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')

# Where long
ws_about.append([])
format_section(ws_about, ws_about.max_row, 1, "LOCALISATION DÉTAILLÉE")
ws_about.append(["Contenu HTML"])
format_header(ws_about, ws_about.max_row, 1, 1)
ws_about.append([about.get("where_long", "")])
ws_about.row_dimensions[ws_about.max_row].height = 60
ws_about.cell(ws_about.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')

# Inscription
ws_about.append([])
format_section(ws_about, ws_about.max_row, 1, "INSCRIPTION")
ws_about.append(["Titre", "Contenu HTML"])
format_header(ws_about, ws_about.max_row, 1, 2)
ws_about.append([about.get("register_title", ""), about.get("register", "")])
ws_about.row_dimensions[ws_about.max_row].height = 60
ws_about.cell(ws_about.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_about)

# ========== ONGLET 3: ASSOCIATION VIRTUAL VINCI ==========
ws_asso = wb.create_sheet("3_Association_VirtualVinci")

format_section(ws_asso, 1, 1, "VIRTUAL VINCI - INFORMATIONS GÉNÉRALES")
ws_asso.append(["CHAMP", "VALEUR"])
format_header(ws_asso, ws_asso.max_row, 1, 2)

# Lecture du fichier content.php simulé
association_data = {
    "title": "Virtual Vinci student association",
    "tagline": "A student-led extension of the VR Lab to grow immersive technology talent across the campus.",
    "summary": "The association will give curious and passionate students a dedicated place to explore, practice, and showcase immersive technologies."
}

ws_asso.append(["Titre", association_data["title"]])
ws_asso.append(["Tagline", association_data["tagline"]])
ws_asso.append(["Résumé", association_data["summary"]])
ws_asso.row_dimensions[ws_asso.max_row].height = 60
ws_asso.cell(ws_asso.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

# Piliers
ws_asso.append([])
format_section(ws_asso, ws_asso.max_row, 1, "PILIERS DE L'ASSOCIATION")
ws_asso.append(["TITRE", "DESCRIPTION"])
format_header(ws_asso, ws_asso.max_row, 1, 2)

pillars = [
    ["Inclusive community", "Open to newcomers and experts alike, encouraging peer learning and mentoring."],
    ["Project incubation", "Support for exploratory and applied projects that highlight immersive storytelling."],
    ["Visibility for the Pole", "Regular demonstrations during campus events and external challenges."]
]

for pillar in pillars:
    ws_asso.append(pillar)
    ws_asso.row_dimensions[ws_asso.max_row].height = 40
    ws_asso.cell(ws_asso.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

# Actions première année
ws_asso.append([])
format_section(ws_asso, ws_asso.max_row, 1, "ACTIONS PREMIÈRE ANNÉE")
ws_asso.append(["ACTION"])
format_header(ws_asso, ws_asso.max_row, 1, 1)

actions = [
    "Launch onboarding sessions on VR fundamentals and safety",
    "Offer peer-led workshops for ESILV and IIM cohorts",
    "Coordinate representation at open days, Innovation Week, and trade shows",
    "Join national contests and hackathons focused on XR"
]

for action in actions:
    ws_asso.append([action])
    ws_asso.row_dimensions[ws_asso.max_row].height = 40
    ws_asso.cell(ws_asso.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')

# Contacts
ws_asso.append([])
format_section(ws_asso, ws_asso.max_row, 1, "CONTACTS")
ws_asso.append(["RÔLE", "PERSONNE"])
format_header(ws_asso, ws_asso.max_row, 1, 2)
ws_asso.append(["Faculty mentor", "Ahmed Azough (ESILV)"])
ws_asso.append(["VR Lab partners", "INNOPEDA, DVIC, IIM"])

auto_adjust_column_width(ws_asso)

# ========== ONGLET 4: RECHERCHE - VISION & IMMERSION ==========
ws_research = wb.create_sheet("4_Recherche")

format_section(ws_research, 1, 1, "VISION & IMMERSION - GROUPE DE RECHERCHE")
ws_research.append(["CHAMP", "VALEUR"])
format_header(ws_research, ws_research.max_row, 1, 2)

ws_research.append(["Titre", "Vision & Immersion research group"])
ws_research.append(["Introduction", "Hosted by the De Vinci Research Center, the working group explores advanced human-centred immersive experiences, computer vision, and digital twins."])
ws_research.row_dimensions[ws_research.max_row].height = 40
ws_research.cell(ws_research.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')
ws_research.append(["Contact", "Ahmed.azough@devinci.fr"])

# Piliers de recherche
ws_research.append([])
format_section(ws_research, ws_research.max_row, 1, "PILIERS DE RECHERCHE")
ws_research.append(["DOMAINE", "SUJETS"])
format_header(ws_research, ws_research.max_row, 1, 2)

research_pillars = [
    ["Immersive technologies", "Interaction design, ergonomics, feedback loops in XR | AR, VR, MR experiences | AI and metaverse technologies | Security, privacy, ethics | Immersive tools for health, education, training"],
    ["Computer vision", "Object recognition, classification, segmentation | Facial analysis and affect detection | Gesture understanding, pose estimation | Deep learning and generative AI | 3D scene understanding | Robotic vision, SLAM"],
    ["Digital twins", "Lifecycle management and interoperability | High-fidelity modelling and simulation | Data integration and real-time telemetry | Analytics dashboards | Use cases in smart cities and industry"]
]

for pillar in research_pillars:
    ws_research.append(pillar)
    ws_research.row_dimensions[ws_research.max_row].height = 80
    ws_research.cell(ws_research.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_research)

# ========== ONGLET 5: ÉVÉNEMENTS ==========
ws_events = wb.create_sheet("5_Événements")

format_section(ws_events, 1, 1, "ÉVÉNEMENT PRINCIPAL - IMMERSIVE SPACE @ DE VINCI FESTIVAL")
ws_events.append(["CHAMP", "VALEUR"])
format_header(ws_events, ws_events.max_row, 1, 2)

event_main = [
    ["Titre", "Immersive Space @ De Vinci Festival"],
    ["Tagline", "Immersive showcase during the De Vinci Festival of Learning."],
    ["Date", "Thursday 3 April 2025"],
    ["Lieu", "De Vinci Festival — Immersive Space, Paris-La Défense"],
    ["Résumé", "Virtual Vinci and the Immersive Lab curate a dedicated area within the De Vinci Festival to stage XR demonstrations, networking, and the Prix du Meilleur Projet XR."],
    ["Lien YouTube", "https://www.youtube.com/@DeVinciImmersiveLab"]
]

for row in event_main:
    ws_events.append(row)
    if len(row[1]) > 100:
        ws_events.row_dimensions[ws_events.max_row].height = 40
        ws_events.cell(ws_events.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

# Highlights
ws_events.append([])
format_section(ws_events, ws_events.max_row, 1, "HIGHLIGHTS DE L'ÉVÉNEMENT")
ws_events.append(["HIGHLIGHT"])
format_header(ws_events, ws_events.max_row, 1, 1)

highlights = [
    "Live demos and hands-on experiences in VR, AR, XR, 360° media, haptics, and mixed reality.",
    "17 UX projects, 3 PR, 1 AS, 4 Virtual Vinci, and cross-school showcases.",
    "Expert feedback sessions with academic and industry partners.",
    "Immersive welcome space with curated stands."
]

for highlight in highlights:
    ws_events.append([highlight])
    ws_events.row_dimensions[ws_events.max_row].height = 40
    ws_events.cell(ws_events.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')

# Timeline
ws_events.append([])
format_section(ws_events, ws_events.max_row, 1, "TIMELINE DE L'ÉVÉNEMENT")
ws_events.append(["ÉTAPE", "DATE LIMITE", "NOTE"])
format_header(ws_events, ws_events.max_row, 1, 3)

timeline = [
    ["Intent to participate", "7 March 2025", "Confirm attendance with the Immersive Lab team."],
    ["Registration form submission", "7 March 2025", "Submit festival form with Immersive Lab mention."],
    ["Immersive Space setup", "2 April 2025", "Finalize stand logistics, banners, and equipment."],
    ["Immersive Space live day", "3 April 2025", "Deliver demos, meet partners, and attend award ceremony."]
]

for step in timeline:
    ws_events.append(step)
    ws_events.row_dimensions[ws_events.max_row].height = 30
    ws_events.cell(ws_events.max_row, 3).alignment = Alignment(wrap_text=True, vertical='top')

# Contacts
ws_events.append([])
format_section(ws_events, ws_events.max_row, 1, "CONTACTS")
ws_events.append(["RÔLE", "CONTACT"])
format_header(ws_events, ws_events.max_row, 1, 2)
ws_events.append(["Immersive Lab coordination", "Ahmed Azough — Ahmed.azough@devinci.fr"])
ws_events.append(["Operations & welcome desk", "Virtual Vinci association board"])

# Prix du Meilleur Projet XR
ws_events.append([])
format_section(ws_events, ws_events.max_row, 1, "PRIX DU MEILLEUR PROJET XR")
ws_events.append(["CHAMP", "VALEUR"])
format_header(ws_events, ws_events.max_row, 1, 2)
ws_events.append(["Titre", "Prix du Meilleur Projet XR"])
ws_events.append(["Description", "A jury of academics and professionals recognises excellence, creativity, and innovation in immersive technologies."])
ws_events.row_dimensions[ws_events.max_row].height = 40
ws_events.cell(ws_events.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_events)

# ========== ONGLET 6: MATÉRIEL ==========
ws_hardware = wb.create_sheet("6_Matériel")

format_section(ws_hardware, 1, 1, "INVENTAIRE DU MATÉRIEL IMMERSIF ACTUEL")
ws_hardware.append(["ÉQUIPEMENT", "QUANTITÉ", "ENTITÉ", "CONTACT"])
format_header(ws_hardware, ws_hardware.max_row, 1, 4)

inventory = [
    ["Microsoft HoloLens", 3, "ESILV", "Ahmed Azough"],
    ["Microsoft HoloLens", 2, "DVIC", "Clement Duhart"],
    ["Meta Oculus Go", 5, "INNOPEDA", "Nathalie Battu"],
    ["Meta Quest 3 (128 GB)", 10, "INNOPEDA", "Nathalie Battu"],
    ["Meta Link Cable", 3, "INNOPEDA", "Nathalie Battu"],
    ["Meta Quest 1", 10, "IIM", "Thomas Nicolet"],
    ["Meta Quest 2", 3, "", ""],
    ["HTC Vive", 1, "", ""],
    ["Oculus Rift", 1, "", ""]
]

for item in inventory:
    ws_hardware.append(item)

# Investissements prioritaires
ws_hardware.append([])
format_section(ws_hardware, ws_hardware.max_row, 1, "INVESTISSEMENTS PRIORITAIRES")
ws_hardware.append(["ARTICLE", "PRIORITÉ", "QTÉ", "COÛT UNITAIRE (€)", "COÛT TOTAL (€)", "LIEN"])
format_header(ws_hardware, ws_hardware.max_row, 1, 6)

upgrades = [
    ["Apple Vision Pro", "Medium", 1, 3500, 3500, "https://fr.shopping.rakuten.com/mfp/10452998/apple-vision-pro"],
    ["Magic Leap 2 Dev Pro", "High", 2, 5574, 11148, "https://www.synergiz.com/produit/magic-leap-2-developer-pro-edition/"],
    ["Intel RealSense Depth Camera D457", "Medium", 3, 499, 1497, "https://store.intelrealsense.com/buy-intel-realsense-depth-camera-d457.html"],
    ["Matterport Pro3 Performance Kit", "High", 1, 6295, 6295, "https://matterport.com/fr/pro3"],
    ["DJI Mavic 3E RTK Enterprise", "High", 1, 4839.4, 4839.4, "https://boutique.dji-paris.com/"],
    ["HTC Vive Tracker 3.0", "Medium", 5, 150, 750, "https://www.vive.com/fr/accessory/tracker3/"],
    ["bHaptics TactSuit X40 bundle", "High", 1, 1600, 1600, "https://www.bhaptics.com/shop"],
    ["Shining 3D EinScan HX", "High", 1, 11998, 11998, "https://www.makershop.fr/"],
    ["Meta Quest 3 - 128 GB", "High", 6, 546, 3276, "https://www.matts-digital.fr/"],
    ["VR Mobile Case (6 Meta Quest 3)", "High", 1, 5280, 5280, "https://www.matts-digital.fr/"]
]

for upgrade in upgrades:
    ws_hardware.append(upgrade)

ws_hardware.append([])
ws_hardware.append(["", "", "", "BUDGET PROJETÉ:", 61347, ""])
ws_hardware.cell(ws_hardware.max_row, 4).font = Font(bold=True)
ws_hardware.cell(ws_hardware.max_row, 5).font = Font(bold=True)

auto_adjust_column_width(ws_hardware)

# ========== ONGLET 7: PRESTATAIRES XR ==========
ws_vendors = wb.create_sheet("7_Prestataires_XR")

format_section(ws_vendors, 1, 1, "ÉCOSYSTÈME XR & PARTENAIRES")
ws_vendors.append(["NOM", "OFFRE", "THÈMES", "TECHNOLOGIE", "AVANTAGES", "LIMITES", "LIEN"])
format_header(ws_vendors, ws_vendors.max_row, 1, 7)

vendors = [
    ["Speedernet Sphere", "Authoring suite for VR, 360 video", "Immersive learning, rapid content authoring", "3D, 360 video, Storyline integration", "Full license, training support, Moodle compatible", "Limited 3D templates, local install needs IT coordination", "https://speedernet-sphere.com/education/"],
    ["iStaging", "Metaverse and virtual showroom creator", "Virtual campuses, retail, training", "Cloud authoring for VR, AR, web", "Fast deployment of branded virtual spaces", "Technical scope to be confirmed", "https://www.istaging.com/"],
    ["i-Oasis", "XR catalogue for professional training", "Technology, robotics, ecological transition", "VR and AR training content on demand", "Turnkey learning experiences", "Pricing details pending", "https://i-oasis.fr"],
    ["Antilogy", "XR training and advisory services", "Inclusive leadership, neurodiversity", "VR facilitated workshops", "Strong experiential learning design", "Catalog overview required", "https://www.antilogy.fr/"],
    ["Reality Academy", "Corporate XR academy", "Management, inclusivity, safety", "Library of VR modules", "Ready-to-use library for quick deployments", "Needs curriculum alignment", "https://realityacademy.fr/"],
    ["Pitchboy", "Conversational simulation platform", "Soft skills, customer success", "XR and AI-driven dialogue scenarios", "Real-time feedback on interpersonal skills", "Requires content customisation", "https://pitchboy.com/"],
    ["Serious Factory", "Authoring tools and custom simulations", "Serious games, soft skills, onboarding", "Virtual Training Suite and 3D scenarios", "High customisation capabilities", "Production effort per scenario", "https://www.seriousfactory.com/"],
    ["6Freedom", "XR design studio", "Industry, healthcare, luxury projects", "Advanced XR design and development", "Hands-on design support from experts", "Project-based, budget per brief", "https://6freedom.studio/"]
]

for vendor in vendors:
    ws_vendors.append(vendor)
    ws_vendors.row_dimensions[ws_vendors.max_row].height = 40
    for col in range(1, 8):
        ws_vendors.cell(ws_vendors.max_row, col).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_vendors)

# ========== ONGLET 8: SPEAKERS ==========
ws_speakers = wb.create_sheet("8_Speakers")

format_section(ws_speakers, 1, 1, "LISTE DES INTERVENANTS")
ws_speakers.append(["NOM", "TITRE", "ÉTABLISSEMENT", "PHOTO", "LIEN", "BIO"])
format_header(ws_speakers, ws_speakers.max_row, 1, 6)

for speaker in speakers:
    ws_speakers.append([
        speaker.get("nom", ""),
        speaker.get("titre", ""),
        speaker.get("etablissement", ""),
        speaker.get("photo", ""),
        speaker.get("lien", ""),
        speaker.get("bio", "")
    ])
    ws_speakers.row_dimensions[ws_speakers.max_row].height = 40
    ws_speakers.cell(ws_speakers.max_row, 6).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_speakers)

# ========== ONGLET 9: RESSOURCES & TÉLÉCHARGEMENTS ==========
ws_downloads = wb.create_sheet("9_Ressources")

format_section(ws_downloads, 1, 1, "DOCUMENTATION & TÉLÉCHARGEMENTS")
ws_downloads.append(["LIBELLÉ", "DESCRIPTION", "CHEMIN"])
format_header(ws_downloads, ws_downloads.max_row, 1, 3)

downloads = [
    ["Call for projects – DIVE 25", "Official CFP detailing expectations", "downloads/cfp-dive25.pdf"],
    ["Immersive Space brief", "Operational checklist for stands", "downloads/immersive-space-brief.docx"],
    ["Attestation – Prix du Meilleur Projet XR", "Certificate template", "downloads/attestation-prix-projet-xr.docx"],
    ["Poster – Immersive Space", "Printable poster to brand the zone", "downloads/immersive-space-poster.pdf"],
    ["Livre blanc: technologies immersives responsables", "Best practices reference", "downloads/livre-blanc-immersive-tech.pdf"],
    ["Barometre des usages 2023", "Usage insights", "downloads/barometre-usages-2023.pdf"],
    ["Devis equipements ESILV", "Cost breakdown for hardware", "downloads/devis-esilv1.pdf"],
    ["Inventaire casques VR (xlsx)", "VR headsets list", "downloads/inventory-headsets-2023.xlsx"],
    ["Liste prestataires XR (xlsx)", "XR vendors contact sheet", "downloads/prestataires-xr.xlsx"],
    ["Virtual Vinci - Project charter", "Association charter", "downloads/virtual-vinci-asso-formulaire.docx"],
    ["Virtual Vinci - Year-one planning", "Planning document", "downloads/virtual-vinci-asso-planning.png"],
    ["Vision & Immersion brief (pdf)", "Research group brief", "downloads/vision-immersion.pdf"],
    ["Vision & Immersion brief (docx)", "Research group brief", "downloads/vision-immersion.docx"]
]

for download in downloads:
    ws_downloads.append(download)
    ws_downloads.row_dimensions[ws_downloads.max_row].height = 30
    ws_downloads.cell(ws_downloads.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_downloads)

# ========== ONGLET 10: NOTES IMPORTANTES ==========
ws_notes = wb.create_sheet("10_Notes_Importantes")

format_section(ws_notes, 1, 1, "NOTES IMPORTANTES POUR LE SITE")
ws_notes.append(["SUJET", "NOTE"])
format_header(ws_notes, ws_notes.max_row, 1, 2)

notes = [
    ["YouTube Link", "Ajouter le lien YouTube https://www.youtube.com/@DeVinciImmersiveLab dans l'onglet événements"],
    ["Distinction DIVE vs Immersive Lab", "DIVE ≠ Immersive Lab - Bien faire la distinction dans le contenu"],
    ["VR LAB", "ENLEVER le terme 'VR LAB' (c'est l'ancien nom) - Utiliser 'Immersive Lab' à la place"],
    ["Parties du site", "4 parties principales: Enseignement, Recherche, Projets, Événements"],
    ["Panels événements", "Créer des panels successifs pour les différents événements dans l'onglet événements"],
    ["Structure", "Ce fichier Excel centralise TOUTES les données du site pour faciliter les modifications"],
    ["Mise à jour", "Modifier ce fichier Excel, puis mettre à jour les fichiers JSON et PHP correspondants"]
]

for note in notes:
    ws_notes.append(note)
    ws_notes.row_dimensions[ws_notes.max_row].height = 40
    ws_notes.cell(ws_notes.max_row, 2).alignment = Alignment(wrap_text=True, vertical='top')

auto_adjust_column_width(ws_notes)

# Sauvegarder le fichier
output_file = "DIVE25_Database.xlsx"
wb.save(output_file)
print(f"✅ Fichier Excel créé avec succès : {output_file}")
print(f"📊 Nombre d'onglets créés : {len(wb.sheetnames)}")
print(f"📝 Onglets : {', '.join(wb.sheetnames)}")
