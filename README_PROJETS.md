# 🎬 Guide de Gestion des Projets Vidéo YouTube

## 📺 Nouvel Onglet "Projects" Ajouté !

Un nouvel onglet **"Projects"** a été ajouté au site DIVE25 pour présenter les projets XR sous forme de bannières vidéo YouTube.

---

## 📊 Onglet Excel : 11_Projets_Videos

### Structure de l'onglet

L'onglet **"11_Projets_Videos"** dans [DIVE25_Database.xlsx](DIVE25_Database.xlsx) contient :

| Colonne | Contenu | Exemple |
|---------|---------|---------|
| **TITRE** | Nom du projet | "Project XR Demo 1" |
| **DESCRIPTION** | Description courte (2-3 phrases) | "An innovative virtual reality experience..." |
| **YOUTUBE ID** | Identifiant de la vidéo YouTube | "N7L739ESJd8" |
| **URL YOUTUBE** | Lien complet YouTube | "https://www.youtube.com/watch?v=N7L739ESJd8" |
| **CATÉGORIE** | Type de projet | "VR Experience", "AR Application", "Mixed Reality" |
| **INSTRUCTIONS** | Aide pour la modification | "Modifiez l'URL YouTube ici" |

---

## 🎥 Vidéos YouTube Actuelles

### 1. Project XR Demo 1
- **YouTube ID** : `N7L739ESJd8`
- **URL** : https://www.youtube.com/watch?v=N7L739ESJd8
- **Catégorie** : VR Experience

### 2. Project XR Demo 2
- **YouTube ID** : `OEJWC2MI9eo`
- **URL** : https://www.youtube.com/watch?v=OEJWC2MI9eo
- **Catégorie** : AR Application

### 3. Project XR Demo 3
- **YouTube ID** : `GoldOsjaf3w`
- **URL** : https://www.youtube.com/watch?v=GoldOsjaf3w
- **Catégorie** : Mixed Reality

---

## ✏️ Comment Modifier les Vidéos YouTube

### Méthode 1 : Modifier via Excel (Recommandé)

1. **Ouvrir** le fichier [DIVE25_Database.xlsx](DIVE25_Database.xlsx)
2. **Aller** à l'onglet **"11_Projets_Videos"**
3. **Modifier** les lignes existantes :
   - Changez le **TITRE** du projet
   - Modifiez la **DESCRIPTION**
   - Remplacez l'**URL YOUTUBE** par une nouvelle vidéo
   - Extrayez le **YOUTUBE ID** (voir instructions ci-dessous)
   - Changez la **CATÉGORIE** si nécessaire
4. **Sauvegarder** le fichier Excel
5. **Mettre à jour** le fichier [data/content.php](data/content.php) (voir section Synchronisation)

### Méthode 2 : Modifier directement dans content.php

Ouvrir [data/content.php](data/content.php) et modifier la section `'projects'` :

```php
'projects' => [
    'videos' => [
        [
            'title' => 'Votre Nouveau Projet',
            'description' => 'Description de votre projet...',
            'youtube_id' => 'NOUVEAU_ID',
            'youtube_url' => 'https://www.youtube.com/watch?v=NOUVEAU_ID',
            'category' => 'VR Experience'
        ]
    ]
]
```

---

## 🔍 Comment Extraire le YouTube ID

### Depuis une URL YouTube

**Format classique** :
```
https://www.youtube.com/watch?v=N7L739ESJd8
                                ^^^^^^^^^^^
                              C'est le YouTube ID
```

**Format court (youtu.be)** :
```
https://youtu.be/N7L739ESJd8
                 ^^^^^^^^^^^
               C'est le YouTube ID
```

### Exemples
- URL : `https://www.youtube.com/watch?v=N7L739ESJd8` → ID : `N7L739ESJd8`
- URL : `https://www.youtube.com/watch?v=OEJWC2MI9eo` → ID : `OEJWC2MI9eo`
- URL : `https://youtu.be/GoldOsjaf3w` → ID : `GoldOsjaf3w`

---

## ➕ Ajouter une Nouvelle Vidéo

### Dans Excel :

1. Dans l'onglet **"11_Projets_Videos"**
2. **Ajouter une nouvelle ligne** sous les vidéos existantes
3. **Remplir** toutes les colonnes :
   - **TITRE** : Nom accrocheur du projet
   - **DESCRIPTION** : 2-3 phrases descriptives
   - **YOUTUBE ID** : Extraire de l'URL (voir ci-dessus)
   - **URL YOUTUBE** : URL complète de la vidéo
   - **CATÉGORIE** : Choisir parmi :
     - "VR Experience"
     - "AR Application"
     - "Mixed Reality"
     - "360° Video"
     - "Computer Vision"
     - "Digital Twin"

### Dans content.php :

Ajouter un nouveau bloc dans le tableau `'videos'` :

```php
[
    'title' => 'Mon Nouveau Projet XR',
    'description' => 'Description complète du projet avec détails techniques et objectifs.',
    'youtube_id' => 'VOTRE_YOUTUBE_ID',
    'youtube_url' => 'https://www.youtube.com/watch?v=VOTRE_YOUTUBE_ID',
    'category' => 'VR Experience'
]
```

---

## 🔄 Synchronisation Excel ↔ content.php

Après avoir modifié l'Excel, mettez à jour [data/content.php](data/content.php) :

### Exemple de synchronisation :

**Excel (onglet 11_Projets_Videos)** :
| TITRE | YOUTUBE ID | URL YOUTUBE | CATÉGORIE |
|-------|------------|-------------|-----------|
| Projet VR Santé | abc123xyz | https://www.youtube.com/watch?v=abc123xyz | VR Experience |

**content.php** :
```php
[
    'title' => 'Projet VR Santé',
    'description' => 'Description à ajouter...',
    'youtube_id' => 'abc123xyz',
    'youtube_url' => 'https://www.youtube.com/watch?v=abc123xyz',
    'category' => 'VR Experience'
]
```

---

## 🎨 Fonctionnalités de la Page Projects

### Affichage des Vidéos

Chaque vidéo est affichée avec :
- ✅ **Bannière YouTube** avec thumbnail haute qualité
- ✅ **Bouton Play** superposé
- ✅ **Badge coloré** avec la catégorie
- ✅ **Titre** et **Description** du projet
- ✅ **Bouton "Watch on YouTube"** pour ouvrir dans un nouvel onglet

### Sections de la Page

1. **Showcase Vidéo** : Grille de bannières vidéo YouTube
2. **Call to Action** : Bouton pour soumettre de nouveaux projets
3. **Catégories** : Description des types de projets XR

---

## 📱 Responsive Design

La page s'adapte automatiquement :
- **Desktop** : 3 vidéos par ligne
- **Tablette** : 2 vidéos par ligne
- **Mobile** : 1 vidéo par ligne

---

## 🌐 Accès à la Page Projects

### URL locale :
```
http://localhost:8000/projects.php
```

### Navigation :
Le menu **"Projects"** apparaît dans la barre de navigation entre **"Schedule"** et **"Events"**

---

## 🎯 Catégories Disponibles

| Catégorie | Description | Badge |
|-----------|-------------|-------|
| **VR Experience** | Expériences de réalité virtuelle immersives | 🔵 Bleu |
| **AR Application** | Applications de réalité augmentée | 🟢 Vert |
| **Mixed Reality** | Projets de réalité mixte | 🟣 Violet |
| **360° Video** | Vidéos panoramiques à 360 degrés | 🟡 Jaune |
| **Computer Vision** | Projets de vision par ordinateur | 🟠 Orange |
| **Digital Twin** | Jumeaux numériques | 🔴 Rouge |

---

## 📝 Exemples de Projets

### VR Experience
```
Titre: "Formation Chirurgicale VR"
Description: "Simulation immersive pour la formation des chirurgiens avec retour haptique et environnements réalistes."
YouTube ID: "abc123"
Catégorie: "VR Experience"
```

### AR Application
```
Titre: "Navigation AR Campus"
Description: "Application de réalité augmentée pour guider les étudiants sur le campus avec informations contextuelles."
YouTube ID: "def456"
Catégorie: "AR Application"
```

### Mixed Reality
```
Titre: "Collaboration MR Industrielle"
Description: "Outil de collaboration à distance en réalité mixte pour la conception et maintenance industrielle."
YouTube ID: "ghi789"
Catégorie: "Mixed Reality"
```

---

## 🔧 Dépannage

### La vidéo ne s'affiche pas
1. Vérifiez que le **YouTube ID** est correct
2. Assurez-vous que la vidéo YouTube est **publique** (pas privée)
3. Testez l'URL YouTube dans un navigateur

### La thumbnail est de mauvaise qualité
- Le code tente d'abord `maxresdefault.jpg` (haute qualité)
- Si indisponible, il bascule automatiquement sur `hqdefault.jpg`

### Le bouton Play ne fonctionne pas
- Vérifiez l'URL complète dans la colonne **URL YOUTUBE**
- L'URL doit commencer par `https://www.youtube.com/watch?v=`

---

## 📊 Fichiers Modifiés

| Fichier | Modification |
|---------|--------------|
| [projects.php](projects.php) | Nouvelle page créée |
| [data/content.php](data/content.php:291-318) | Section 'projects' ajoutée |
| [part-nav.php](part-nav.php:79) | Menu "Projects" ajouté |
| [DIVE25_Database.xlsx](DIVE25_Database.xlsx) | Onglet "11_Projets_Videos" créé |

---

## 🎉 Avantages

✅ **Facile à modifier** : Toutes les vidéos dans Excel
✅ **Pas de code** : Modification sans toucher au PHP
✅ **Bannières attractives** : Thumbnails YouTube + bouton play
✅ **Responsive** : S'adapte à tous les écrans
✅ **SEO-friendly** : Liens directs vers YouTube
✅ **Extensible** : Ajoutez autant de vidéos que vous voulez

---

## 📞 Support

Pour toute question sur la gestion des projets vidéo :
- **Email** : [Ahmed.azough@devinci.fr](mailto:Ahmed.azough@devinci.fr)
- **Chaîne YouTube** : [De Vinci Immersive Lab](https://www.youtube.com/@DeVinciImmersiveLab)

---

*Document créé le : 10 Novembre 2025*
*Dernière mise à jour : 10 Novembre 2025*
