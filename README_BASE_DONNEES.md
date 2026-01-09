# 📊 Guide d'utilisation de la Base de Données Excel - DIVE25

## 📁 Fichier principal : `DIVE25_Database.xlsx`

Ce fichier Excel centralise **TOUTES les données du site** DIVE25 pour faciliter les modifications directement depuis Excel.

---

## 🗂️ Structure de la base de données

Le fichier Excel contient **10 onglets** organisés par thématique :

### 1️⃣ **Configuration** (Onglet 1)
- Paramètres généraux du site
- Logos et branding
- Réseaux sociaux (Facebook, Twitter, LinkedIn, **YouTube**)
- Images du carrousel d'accueil
- Configuration des menus

**✅ Important** : Le lien YouTube a été ajouté : `https://www.youtube.com/@DeVinciImmersiveLab`

---

### 2️⃣ **À Propos** (Onglet 2)
- Description principale de DIVE 2025
- Informations sur le lieu (Immersive Lab)
- Axes thématiques de recherche
- Coordonnées et inscription

---

### 3️⃣ **Association Virtual Vinci** (Onglet 3)
- Présentation de l'association étudiante
- Piliers de l'association
- Actions de la première année
- Contacts et ressources

---

### 4️⃣ **Recherche** (Onglet 4)
- Groupe de recherche Vision & Immersion
- Piliers de recherche :
  - Technologies immersives
  - Vision par ordinateur
  - Jumeaux numériques

---

### 5️⃣ **Événements** (Onglet 5)
- Événement principal : Immersive Space @ De Vinci Festival
- Highlights de l'événement
- Timeline et dates clés
- Contacts
- Prix du Meilleur Projet XR
- **Lien YouTube** vers la chaîne De Vinci Immersive Lab

---

### 6️⃣ **Matériel** (Onglet 6)
- Inventaire actuel du matériel immersif
  - Microsoft HoloLens
  - Meta Quest 3, Quest 2, Quest 1
  - HTC Vive, Oculus Rift, etc.
- Investissements prioritaires
- Budget projeté : **61 347 €**

---

### 7️⃣ **Prestataires XR** (Onglet 7)
- Liste des partenaires et fournisseurs XR
- 8 prestataires répertoriés :
  - Speedernet Sphere
  - iStaging
  - i-Oasis
  - Antilogy
  - Reality Academy
  - Pitchboy
  - Serious Factory
  - 6Freedom

---

### 8️⃣ **Speakers** (Onglet 8)
- Liste des intervenants
- Informations : nom, titre, établissement, photo, lien, bio

---

### 9️⃣ **Ressources** (Onglet 9)
- Documentation et téléchargements
- 13 ressources disponibles :
  - Call for projects
  - Briefs et posters
  - Livre blanc
  - Baromètre des usages
  - Devis et inventaires

---

### 🔟 **Notes Importantes** (Onglet 10)
- Rappels et consignes essentielles
- ⚠️ **DIVE ≠ Immersive Lab** (voir distinction)
- ⚠️ **Enlever "VR LAB"** (ancien nom) → Utiliser "Immersive Lab"
- 4 parties du site : Enseignement, Recherche, Projets, Événements

---

## ✏️ Comment modifier les données ?

### Étape 1 : Ouvrir le fichier Excel
```bash
Ouvrir : DIVE25_Database.xlsx
```

### Étape 2 : Modifier les données dans les onglets
- Naviguer vers l'onglet concerné
- Modifier directement les cellules
- Les en-têtes bleus sont des titres (ne pas modifier)
- Les cellules blanches contiennent les données (modifiables)

### Étape 3 : Sauvegarder vos modifications
- Enregistrer le fichier Excel (`Ctrl+S` / `Cmd+S`)

### Étape 4 : Mettre à jour les fichiers du site
Après modification de l'Excel, il faut mettre à jour les fichiers correspondants :

#### Pour la **Configuration** :
```bash
Modifier : _config.json
```

#### Pour **À Propos** :
```bash
Modifier : _about.json (français)
Modifier : _about_en.json (anglais)
```

#### Pour **Association, Recherche, Événements, Matériel, Prestataires** :
```bash
Modifier : data/content.php
```

#### Pour **Speakers** :
```bash
Modifier : _speakers.json
```

---

## 🔄 Workflow de mise à jour

```
┌──────────────────────┐
│  1. Modifier Excel   │
│  DIVE25_Database.xlsx│
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  2. Identifier les   │
│  fichiers à modifier │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  3. Mettre à jour    │
│  JSON et PHP         │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  4. Vérifier le site │
│  dans le navigateur  │
└──────────────────────┘
```

---

## ⚠️ Points importants

### ✅ À FAIRE :
1. **Toujours sauvegarder** l'Excel avant de modifier les fichiers du site
2. **Vérifier les accents** et caractères spéciaux (HTML encoding)
3. **Tester** les liens (YouTube, emails, téléchargements)
4. **Respecter la distinction** DIVE vs Immersive Lab
5. **Utiliser "Immersive Lab"** au lieu de "VR Lab"

### ❌ À ÉVITER :
1. ❌ Ne pas supprimer les en-têtes bleus dans l'Excel
2. ❌ Ne pas utiliser "VR Lab" (ancien nom)
3. ❌ Ne pas confondre DIVE (événement) et Immersive Lab (lieu)
4. ❌ Ne pas oublier de synchroniser Excel → JSON/PHP

---

## 📋 Correspondance Excel ↔ Fichiers site

| Onglet Excel | Fichier(s) du site |
|--------------|-------------------|
| 1_Configuration | `_config.json` |
| 2_À_Propos | `_about.json`, `_about_en.json` |
| 3_Association_VirtualVinci | `data/content.php` (section 'association') |
| 4_Recherche | `data/content.php` (section 'research') |
| 5_Événements | `data/content.php` (section 'events'), `events.php` |
| 6_Matériel | `data/content.php` (section 'hardware') |
| 7_Prestataires_XR | `data/content.php` (section 'vendors') |
| 8_Speakers | `_speakers.json` |
| 9_Ressources | `data/content.php` (section 'downloads') |
| 10_Notes_Importantes | Documentation (pas de fichier direct) |

---

## 🎯 Sections principales du site

Le site DIVE25 est organisé en **4 parties principales** :

### 1. 📚 **Enseignement**
- Workshops et formations
- Association Virtual Vinci
- Parcours d'apprentissage immersif

### 2. 🔬 **Recherche**
- Groupe Vision & Immersion
- Piliers de recherche (XR, Computer Vision, Digital Twins)
- Publications et projets

### 3. 💼 **Projets**
- Projets étudiants
- Collaborations industrielles
- Prix du Meilleur Projet XR

### 4. 📅 **Événements**
- DIVE 2025 (événement annuel)
- Immersive Space @ Festival
- Workshops et séminaires
- Panels d'événements successifs

---

## 🎥 Lien YouTube

**Chaîne officielle** : [De Vinci Immersive Lab](https://www.youtube.com/@DeVinciImmersiveLab)

Le lien YouTube a été ajouté :
- Dans la **configuration** (`_config.json`)
- Sur la page **événements** (`events.php`)
- Avec un **bouton d'appel à l'action** visible

---

## 📞 Support et questions

Pour toute question sur la base de données ou les modifications :

**Contact principal** : Ahmed Azough
**Email** : [Ahmed.azough@devinci.fr](mailto:Ahmed.azough@devinci.fr)

**Partenaires** :
- INNOPEDA, DVIC, IIM (Immersive Lab partners)
- Virtual Vinci (association étudiante)
- Vision & Immersion (groupe de recherche)

---

## 📝 Fichiers de documentation

| Fichier | Description |
|---------|-------------|
| `DIVE25_Database.xlsx` | Base de données Excel complète |
| `README_BASE_DONNEES.md` | Ce guide (français) |
| `DISTINCTION_DIVE_IMMERSIVE_LAB.md` | Clarification DIVE vs Immersive Lab |
| `README.md` | Documentation générale du projet |

---

## 🚀 Nouveautés ajoutées

### ✨ Modifications récentes :
1. ✅ **Base de données Excel complète** créée
2. ✅ **Lien YouTube ajouté** dans la configuration et sur la page événements
3. ✅ **"VR LAB" remplacé** par "Immersive Lab" dans tous les fichiers
4. ✅ **Panels d'événements** créés sur la page événements (6 panels)
5. ✅ **Documentation** DIVE vs Immersive Lab clarifiée

### 📱 Panels d'événements (events.php)
6 nouveaux panels ont été ajoutés :
1. **Immersive Space @ De Vinci Festival** (Featured Event)
2. **VR Fundamentals & Safety Sessions** (Workshop)
3. **Vision & Immersion Research Seminars** (Seminar)
4. **Virtual Vinci Association Meetups** (Community)
5. **XR Industry Visits & Demos** (Industry)
6. **XR Hackathons & Challenges** (Competition)

---

## 🔧 Maintenance

### Fréquence de mise à jour recommandée :
- **Quotidienne** : Événements et actualités
- **Hebdomadaire** : Ressources et téléchargements
- **Mensuelle** : Matériel et inventaire
- **Trimestrielle** : Configuration et structure

### Backup :
Pensez à faire des sauvegardes régulières de :
- `DIVE25_Database.xlsx`
- Tous les fichiers `.json`
- `data/content.php`

---

*Document créé le : 10 Novembre 2025*
*Dernière mise à jour : 10 Novembre 2025*
*Version : 1.0*
