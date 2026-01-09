# 🔄 Guide de Synchronisation Automatique Excel → Site Web

## ✨ Système Complet de Gestion depuis Excel

Toutes les données du site DIVE25 sont maintenant **centralisées dans Excel** et peuvent être modifiées facilement, puis synchronisées automatiquement vers le site web !

---

## 📊 Fichier Principal : DIVE25_Database.xlsx

### 🎯 Un seul fichier pour TOUT gérer !

| Onglet | Données | Synchronisé vers |
|--------|---------|------------------|
| 1_Configuration | Logos, réseaux sociaux, YouTube, menus | `_config.json` |
| 2_À_Propos | Descriptions, lieu, axes | `_about.json` |
| 3_Association_VirtualVinci | Association étudiante | `data/content.php` |
| 4_Recherche | Vision & Immersion | `data/content.php` |
| 5_Événements | Immersive Space, timeline | `data/content.php` |
| 6_Matériel | Inventaire, investissements | `data/content.php` |
| 7_Prestataires_XR | Partenaires XR | `data/content.php` |
| 8_Speakers | Intervenants | `_speakers.json` |
| 9_Ressources | Téléchargements | `data/content.php` |
| 10_Notes_Importantes | Consignes | Documentation |
| **11_Projets_Videos** | **🎥 Vidéos YouTube** | **`data/content.php`** |

---

## 🎥 Focus sur l'Onglet Projets Vidéos YouTube

### Structure de l'Onglet 11_Projets_Videos

```
Ligne 1-4 : Informations générales (titre, intro)
Ligne 8   : En-têtes des colonnes
Lignes 9-11 : LES 3 VIDÉOS YOUTUBE (modifiables)
Ligne 12  : Ligne vide pour ajouter de nouvelles vidéos
Ligne 14+ : Instructions
```

### Colonnes Disponibles

| Colonne | Nom | Exemple | Obligatoire |
|---------|-----|---------|-------------|
| A | **TITRE** | "Project XR Demo 1" | ✅ Oui |
| B | **DESCRIPTION** | "An innovative VR experience..." | ✅ Oui |
| C | **YOUTUBE ID** | "N7L739ESJd8" | ✅ Oui |
| D | **URL YOUTUBE** | "https://www.youtube.com/watch?v=N7L739ESJd8" | ✅ Oui |
| E | **CATÉGORIE** | "VR Experience" | ⚠️ Optionnel |
| F | **NOTES** | "Vidéo 1" | ❌ Non |

---

## 🔄 Comment Ça Marche

### Workflow Complet

```
┌─────────────────────────────────────────┐
│  1. MODIFIER L'EXCEL                    │
│     DIVE25_Database.xlsx                │
│     Onglet: 11_Projets_Videos           │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  2. LANCER LE SCRIPT DE SYNC            │
│     python3 sync_excel_to_site.py       │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  3. LE SCRIPT SYNCHRONISE AUTO          │
│     ✓ Lit l'Excel                       │
│     ✓ Met à jour _config.json           │
│     ✓ Met à jour _about.json            │
│     ✓ Met à jour data/content.php       │
│     ✓ Met à jour _speakers.json         │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  4. RAFRAÎCHIR LE NAVIGATEUR            │
│     http://localhost:8000/projects.php  │
│     ✅ Vidéos mises à jour !            │
└─────────────────────────────────────────┘
```

---

## ✏️ Modifier les Vidéos YouTube

### Étape 1 : Ouvrir l'Excel

```bash
open DIVE25_Database.xlsx
```

### Étape 2 : Aller à l'onglet "11_Projets_Videos"

Cliquez sur l'onglet en bas de la feuille

### Étape 3 : Modifier les Vidéos (Lignes 9-11)

#### Exemple : Changer la Vidéo 1

**Avant** (Ligne 9):
| TITRE | DESCRIPTION | YOUTUBE ID | URL YOUTUBE | CATÉGORIE |
|-------|-------------|------------|-------------|-----------|
| Project XR Demo 1 | An innovative... | N7L739ESJd8 | https://www.youtube.com/watch?v=N7L739ESJd8 | VR Experience |

**Après** (modifier directement):
| TITRE | DESCRIPTION | YOUTUBE ID | URL YOUTUBE | CATÉGORIE |
|-------|-------------|------------|-------------|-----------|
| **Formation Chirurgie VR** | **Simulation immersive...** | **abc123xyz** | **https://www.youtube.com/watch?v=abc123xyz** | VR Experience |

### Étape 4 : Sauvegarder l'Excel

Appuyez sur `Cmd+S` (Mac) ou `Ctrl+S` (Windows)

### Étape 5 : Lancer la Synchronisation

```bash
python3 sync_excel_to_site.py
```

Ou avec l'environnement virtuel :
```bash
source .venv/bin/activate
python3 sync_excel_to_site.py
```

### Étape 6 : Vérifier le Site

Ouvrez : http://localhost:8000/projects.php

Rafraîchissez la page (`Cmd+R` ou `F5`)

✅ Vos vidéos sont mises à jour !

---

## ➕ Ajouter une Nouvelle Vidéo

### Méthode Simple

1. **Dans l'Excel**, allez à la **ligne 12** (ligne vide)
2. **Remplissez** toutes les colonnes :
   - Colonne A (TITRE) : "Mon Nouveau Projet"
   - Colonne B (DESCRIPTION) : "Description..."
   - Colonne C (YOUTUBE ID) : "xyz789"
   - Colonne D (URL) : "https://www.youtube.com/watch?v=xyz789"
   - Colonne E (CATÉGORIE) : "VR Experience"
3. **Sauvegardez** l'Excel
4. **Lancez** : `python3 sync_excel_to_site.py`
5. **Rafraîchissez** le site

---

## 🔍 Extraire le YouTube ID

### Formats d'URL YouTube

**Format 1 : URL classique**
```
https://www.youtube.com/watch?v=N7L739ESJd8
                                ^^^^^^^^^^^
                              YouTube ID
```

**Format 2 : URL courte**
```
https://youtu.be/N7L739ESJd8
                 ^^^^^^^^^^^
               YouTube ID
```

### Exemples

| URL Complète | YouTube ID |
|--------------|------------|
| `https://www.youtube.com/watch?v=N7L739ESJd8` | `N7L739ESJd8` |
| `https://www.youtube.com/watch?v=OEJWC2MI9eo` | `OEJWC2MI9eo` |
| `https://youtu.be/GoldOsjaf3w` | `GoldOsjaf3w` |

---

## 🎨 Catégories Disponibles

Utilisez ces catégories dans la colonne E :

| Catégorie | Description |
|-----------|-------------|
| **VR Experience** | Expériences de réalité virtuelle |
| **AR Application** | Applications de réalité augmentée |
| **Mixed Reality** | Réalité mixte |
| **360° Video** | Vidéos panoramiques |
| **Computer Vision** | Vision par ordinateur |
| **Digital Twin** | Jumeaux numériques |

---

## 🔧 Script de Synchronisation

### Fichier : `sync_excel_to_site.py`

#### Ce que fait le script :

1. ✅ **Lit** `DIVE25_Database.xlsx`
2. ✅ **Extrait** les données de chaque onglet
3. ✅ **Met à jour** automatiquement :
   - `_config.json`
   - `_about.json`
   - `data/content.php`
   - `_speakers.json`
4. ✅ **Affiche** un rapport de synchronisation

#### Commandes disponibles :

```bash
# Synchronisation simple
python3 sync_excel_to_site.py

# Avec environnement virtuel
source .venv/bin/activate
python3 sync_excel_to_site.py

# Rendre le script exécutable
chmod +x sync_excel_to_site.py
./sync_excel_to_site.py
```

---

## 📋 Exemple Complet

### Scénario : Remplacer les 3 vidéos

#### 1. Ouvrir l'Excel

```bash
open DIVE25_Database.xlsx
```

#### 2. Aller à l'onglet "11_Projets_Videos"

#### 3. Modifier les lignes 9, 10, 11

**Nouvelles vidéos** :

| Ligne | TITRE | YOUTUBE ID | URL |
|-------|-------|------------|-----|
| 9 | Formation VR Médecine | `abc123` | `https://www.youtube.com/watch?v=abc123` |
| 10 | Navigation AR Campus | `def456` | `https://www.youtube.com/watch?v=def456` |
| 11 | Collaboration MR | `ghi789` | `https://www.youtube.com/watch?v=ghi789` |

#### 4. Sauvegarder (`Cmd+S`)

#### 5. Synchroniser

```bash
python3 sync_excel_to_site.py
```

**Résultat** :
```
✅ 3 vidéos YouTube trouvées dans l'Excel
✅ data/content.php mis à jour avec les vidéos YouTube

🎥 Vidéos YouTube synchronisées :
   1. Formation VR Médecine → https://www.youtube.com/watch?v=abc123
   2. Navigation AR Campus → https://www.youtube.com/watch?v=def456
   3. Collaboration MR → https://www.youtube.com/watch?v=ghi789
```

#### 6. Voir le résultat

```
http://localhost:8000/projects.php
```

---

## ⚠️ Points Importants

### ✅ À FAIRE

1. **Toujours sauvegarder** l'Excel avant de synchroniser
2. **Vérifier les YouTube IDs** (pas d'espaces, pas de caractères spéciaux)
3. **Tester les URLs** YouTube dans un navigateur avant
4. **Lancer le script** après chaque modification
5. **Rafraîchir** le navigateur pour voir les changements

### ❌ À NE PAS FAIRE

1. ❌ Ne PAS modifier directement `data/content.php` (sera écrasé)
2. ❌ Ne PAS modifier les en-têtes de l'Excel (lignes 1-8)
3. ❌ Ne PAS supprimer l'onglet "11_Projets_Videos"
4. ❌ Ne PAS oublier de synchroniser après modification
5. ❌ Ne PAS utiliser des vidéos YouTube privées

---

## 🐛 Dépannage

### Problème : Le script ne trouve pas les vidéos

**Solution** :
- Vérifiez que vous êtes sur l'onglet "11_Projets_Videos"
- Les vidéos doivent être aux lignes 9, 10, 11
- Vérifiez que les colonnes TITRE, YOUTUBE ID, et URL sont remplies

### Problème : Les vidéos ne s'affichent pas sur le site

**Solution** :
1. Lancez le script : `python3 sync_excel_to_site.py`
2. Vérifiez que "✅ data/content.php mis à jour" apparaît
3. Rafraîchissez le navigateur (`Cmd+R`)
4. Videz le cache (`Cmd+Shift+R`)

### Problème : Erreur Python

**Solution** :
```bash
# Activer l'environnement virtuel
source .venv/bin/activate

# Réinstaller les dépendances si besoin
pip install openpyxl
```

---

## 📊 Fichiers du Système

| Fichier | Rôle |
|---------|------|
| `DIVE25_Database.xlsx` | Base de données Excel (TOUTES les données) |
| `sync_excel_to_site.py` | Script de synchronisation automatique |
| `_config.json` | Configuration (généré depuis Excel) |
| `_about.json` | À propos (généré depuis Excel) |
| `data/content.php` | Contenu du site (généré depuis Excel) |
| `_speakers.json` | Speakers (généré depuis Excel) |
| `projects.php` | Page d'affichage des projets |

---

## 🚀 Workflow Recommandé

### Modifications Quotidiennes

```bash
# 1. Modifier l'Excel
open DIVE25_Database.xlsx

# 2. Synchroniser
python3 sync_excel_to_site.py

# 3. Vérifier
open http://localhost:8000/projects.php
```

### Ajout de Vidéos en Masse

```bash
# 1. Ajouter plusieurs vidéos dans l'Excel (lignes 12, 13, 14...)
# 2. Sauvegarder
# 3. Synchroniser UNE SEULE FOIS
python3 sync_excel_to_site.py

# 4. Toutes les vidéos sont ajoutées d'un coup !
```

---

## 💡 Conseils

1. **Backup** : Faites une copie de `DIVE25_Database.xlsx` régulièrement
2. **Test** : Testez les URLs YouTube avant de les ajouter
3. **Catégories** : Utilisez toujours les mêmes catégories pour la cohérence
4. **Descriptions** : Gardez les descriptions courtes (2-3 phrases max)
5. **Ordre** : L'ordre des vidéos dans l'Excel = ordre sur le site

---

## 📞 Support

Pour toute question :
- **Email** : [Ahmed.azough@devinci.fr](mailto:Ahmed.azough@devinci.fr)
- **Documentation** : README_BASE_DONNEES.md
- **Documentation Projets** : README_PROJETS.md

---

*Document créé le : 10 Novembre 2025*
*Dernière mise à jour : 10 Novembre 2025*
*Version : 2.0 - Synchronisation Automatique*
