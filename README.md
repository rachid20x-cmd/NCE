# 📊 Google Sheets Manager

Script Python complet pour gérer vos feuilles Google Sheets avec toutes les opérations CRUD (Créer, Lire, Modifier, Supprimer).

## 🎯 Fonctionnalités

✅ **Lecture de données**
- Lire toutes les données d'une feuille
- Lire une plage spécifique de cellules
- Lire une cellule individuelle
- Convertir en DataFrame pandas

✅ **Ajout de données**
- Ajouter une ou plusieurs lignes
- Insérer des lignes à des positions spécifiques

✅ **Modification de données**
- Mettre à jour des cellules individuelles
- Mettre à jour des plages entières
- Modifier des lignes complètes

✅ **Suppression de données**
- Supprimer une ou plusieurs lignes
- Effacer le contenu d'une plage

✅ **Recherche et filtrage**
- Rechercher une valeur spécifique
- Trouver toutes les occurrences

✅ **Calculs et formules**
- Calculer des sommes (SUM)
- Calculer des moyennes (AVERAGE)
- Ajouter des formules personnalisées

✅ **Formatage**
- Texte en gras
- Couleurs de fond
- Formatage personnalisé avancé

## 📋 Prérequis

- Python 3.7+
- Un compte Google Cloud avec l'API Google Sheets activée
- Un fichier `credentials.json` (voir instructions ci-dessous)

## 🚀 Installation

### 1. Cloner le projet

```bash
cd NCE
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Configurer Google Cloud

#### Étape A : Créer un projet Google Cloud

1. Allez sur [Google Cloud Console](https://console.cloud.google.com/)
2. Créez un nouveau projet ou sélectionnez un projet existant
3. Notez le nom de votre projet

#### Étape B : Activer l'API Google Sheets

1. Dans la console Google Cloud, allez dans **APIs & Services** > **Library**
2. Recherchez "Google Sheets API"
3. Cliquez sur "Enable" (Activer)

#### Étape C : Créer les credentials OAuth 2.0

1. Allez dans **APIs & Services** > **Credentials**
2. Cliquez sur **+ CREATE CREDENTIALS** > **OAuth client ID**
3. Si demandé, configurez l'écran de consentement OAuth :
   - Type d'utilisateur : **External**
   - Informations de l'application : remplissez les champs requis
   - Scopes : ajoutez `https://www.googleapis.com/auth/spreadsheets`
   - Test users : ajoutez votre adresse email
4. Pour le type d'application, choisissez **Desktop app**
5. Donnez-lui un nom (ex: "Google Sheets Manager")
6. Cliquez sur **CREATE**
7. **Téléchargez le fichier JSON** et renommez-le en `credentials.json`
8. **Placez `credentials.json` dans le dossier NCE**

### 4. Configuration

Le fichier `config.py` contient déjà l'ID de votre feuille Google Sheets :

```python
SPREADSHEET_ID = "10qSFU5PoZG9d2riEdi4h93vwI-etTft221m7l2MdVDw"
```

Si vous voulez utiliser une autre feuille, modifiez simplement cette valeur.

## 📖 Utilisation

### Première exécution

La première fois que vous exécutez le script, une fenêtre de navigateur s'ouvrira pour vous demander l'autorisation d'accéder à votre Google Sheets. Une fois autorisé, un fichier `token.pickle` sera créé et vous n'aurez plus besoin de vous authentifier.

### Exemples d'utilisation

#### Exemple 1 : Lecture de données

```python
from google_sheets_manager import GoogleSheetsManager
from config import SPREADSHEET_ID

manager = GoogleSheetsManager(SPREADSHEET_ID)

# Lire toutes les données
df = manager.read_all_data()
print(df)

# Lire une plage spécifique
data = manager.read_range("A1:C10")
print(data)

# Lire une cellule
value = manager.read_cell(2, 1)
print(value)
```

#### Exemple 2 : Ajouter des données

```python
# Ajouter une ligne
manager.add_row(["Produit A", 150, "2024-01-01"])

# Ajouter plusieurs lignes
rows = [
    ["Produit B", 200, "2024-01-02"],
    ["Produit C", 180, "2024-01-03"]
]
manager.add_rows(rows)

# Insérer une ligne à la position 3
manager.insert_row(["Produit D", 220, "2024-01-04"], 3)
```

#### Exemple 3 : Modifier des données

```python
# Modifier une cellule
manager.update_cell(2, 2, "Nouvelle valeur")

# Modifier une plage
manager.update_range("A2:C2", [["Val1", "Val2", "Val3"]])

# Modifier une ligne entière
manager.update_row(3, ["Valeur 1", "Valeur 2", "Valeur 3"])
```

#### Exemple 4 : Supprimer des données

```python
# Supprimer une ligne
manager.delete_row(5)

# Supprimer plusieurs lignes
manager.delete_rows(10, 15)

# Effacer une plage (garde les cellules mais efface le contenu)
manager.clear_range("A1:C5")
```

#### Exemple 5 : Recherche

```python
# Rechercher une valeur
cell = manager.find_cell("Texte à rechercher")
if cell:
    print(f"Trouvé à ({cell.row}, {cell.col})")

# Trouver toutes les occurrences
cells = manager.find_all_cells("Texte")
for cell in cells:
    print(f"({cell.row}, {cell.col})")
```

#### Exemple 6 : Calculs

```python
# Calculer une somme
manager.calculate_sum("B", 2, 10, 11)  # Somme de B2:B10 dans B11

# Calculer une moyenne
manager.calculate_average("C", 2, 10, 11)  # Moyenne de C2:C10 dans C11

# Formule personnalisée
manager.set_formula(12, 2, "=B11*2")
```

#### Exemple 7 : Formatage

```python
# Mettre en gras
manager.set_bold("A1:Z1")

# Changer la couleur de fond (RGB entre 0 et 1)
manager.set_background_color("A1:C1", 0.8, 0.9, 1.0)  # Bleu clair

# Formatage personnalisé
format_dict = {
    "backgroundColor": {"red": 1.0, "green": 0.9, "blue": 0.9},
    "textFormat": {
        "bold": True,
        "fontSize": 12,
        "foregroundColor": {"red": 0.8, "green": 0.0, "blue": 0.0}
    },
    "horizontalAlignment": "CENTER"
}
manager.format_cells("A2:C2", format_dict)
```

### Fichier d'exemples complets

Consultez le fichier `examples.py` qui contient de nombreux exemples commentés. Décommentez simplement les fonctions que vous voulez tester :

```bash
python examples.py
```

## 📁 Structure du projet

```
NCE/
├── google_sheets_manager.py   # Script principal avec toutes les fonctions
├── config.py                   # Configuration (ID de la feuille)
├── examples.py                 # Exemples d'utilisation
├── requirements.txt            # Dépendances Python
├── credentials.json            # ⚠️ Vos credentials OAuth (à créer)
├── token.pickle               # 🔒 Token d'authentification (auto-généré)
├── .gitignore                 # Ignore les fichiers sensibles
└── README.md                  # Ce fichier
```

## 🔒 Sécurité

⚠️ **IMPORTANT** : Les fichiers `credentials.json` et `token.pickle` contiennent des informations sensibles.

- Ne les partagez JAMAIS publiquement
- Ne les committez JAMAIS dans Git (déjà dans .gitignore)
- Gardez-les en sécurité sur votre machine locale

## 🆘 Dépannage

### Erreur : "credentials.json not found"
→ Assurez-vous d'avoir téléchargé le fichier credentials.json depuis Google Cloud Console et de l'avoir placé dans le dossier NCE.

### Erreur : "Permission denied"
→ Vérifiez que vous avez partagé votre Google Sheet avec l'email du compte Google que vous utilisez pour l'authentification.

### Erreur : "API not enabled"
→ Assurez-vous d'avoir activé l'API Google Sheets dans votre projet Google Cloud.

### Le navigateur ne s'ouvre pas
→ Si vous êtes sur un serveur distant, vous devrez copier l'URL affichée dans le terminal et l'ouvrir manuellement dans un navigateur.

## 📚 Documentation

- [Documentation gspread](https://docs.gspread.org/)
- [Google Sheets API](https://developers.google.com/sheets/api)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

## 🎓 API Reference rapide

### Initialisation
```python
manager = GoogleSheetsManager(SPREADSHEET_ID)
```

### Lecture
- `read_all_data(worksheet_name=None)` → DataFrame
- `read_range(range_name, worksheet_name=None)` → List[List]
- `read_cell(row, col, worksheet_name=None)` → Any

### Écriture
- `add_row(values, worksheet_name=None)`
- `add_rows(rows, worksheet_name=None)`
- `insert_row(values, index, worksheet_name=None)`

### Modification
- `update_cell(row, col, value, worksheet_name=None)`
- `update_range(range_name, values, worksheet_name=None)`
- `update_row(row_index, values, worksheet_name=None)`

### Suppression
- `delete_row(row_index, worksheet_name=None)`
- `delete_rows(start_index, end_index, worksheet_name=None)`
- `clear_range(range_name, worksheet_name=None)`

### Recherche
- `find_cell(query, worksheet_name=None)` → Cell
- `find_all_cells(query, worksheet_name=None)` → List[Cell]

### Calculs
- `set_formula(row, col, formula, worksheet_name=None)`
- `calculate_sum(column, start_row, end_row, result_row, worksheet_name=None)`
- `calculate_average(column, start_row, end_row, result_row, worksheet_name=None)`

### Formatage
- `set_bold(range_name, worksheet_name=None)`
- `set_background_color(range_name, red, green, blue, worksheet_name=None)`
- `format_cells(range_name, format_dict, worksheet_name=None)`

## 📝 License

Ce projet est fourni tel quel pour usage personnel et éducatif.

## 👨‍💻 Support

Pour toute question ou problème, créez une issue sur le dépôt Git.

---

**Bon codage! 🚀**
