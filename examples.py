"""
Exemples d'utilisation du Google Sheets Manager
Décommentez les exemples que vous souhaitez exécuter
"""

from google_sheets_manager import GoogleSheetsManager
from config import SPREADSHEET_ID


def exemple_lecture():
    """Exemples de lecture de données"""
    print("\n" + "="*50)
    print("📖 EXEMPLES DE LECTURE")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Lire toutes les données de la première feuille
    print("\n1. Lecture de toutes les données:")
    df = manager.read_all_data()
    print(df.head())

    # Lire une plage spécifique
    print("\n2. Lecture d'une plage spécifique (A1:C10):")
    data = manager.read_range("A1:C10")
    for row in data:
        print(row)

    # Lire une cellule spécifique
    print("\n3. Lecture d'une cellule (ligne 2, colonne 1):")
    value = manager.read_cell(2, 1)
    print(f"Valeur: {value}")


def exemple_ajout():
    """Exemples d'ajout de données"""
    print("\n" + "="*50)
    print("➕ EXEMPLES D'AJOUT")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Ajouter une seule ligne
    print("\n1. Ajout d'une ligne:")
    manager.add_row(["Nouvelle ligne", 100, "2024-01-01"])

    # Ajouter plusieurs lignes
    print("\n2. Ajout de plusieurs lignes:")
    rows = [
        ["Ligne 1", 200, "2024-01-02"],
        ["Ligne 2", 300, "2024-01-03"],
        ["Ligne 3", 400, "2024-01-04"]
    ]
    manager.add_rows(rows)

    # Insérer une ligne à une position spécifique
    print("\n3. Insertion d'une ligne à la position 3:")
    manager.insert_row(["Ligne insérée", 150, "2024-01-01"], 3)


def exemple_modification():
    """Exemples de modification de données"""
    print("\n" + "="*50)
    print("✏️  EXEMPLES DE MODIFICATION")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Modifier une cellule
    print("\n1. Modification d'une cellule (ligne 2, colonne 2):")
    manager.update_cell(2, 2, "Valeur modifiée")

    # Modifier une plage
    print("\n2. Modification d'une plage (A2:C2):")
    manager.update_range("A2:C2", [["Valeur A", "Valeur B", "Valeur C"]])

    # Modifier une ligne entière
    print("\n3. Modification de la ligne 3:")
    manager.update_row(3, ["Nouvelle valeur 1", "Nouvelle valeur 2", "Nouvelle valeur 3"])


def exemple_suppression():
    """Exemples de suppression de données"""
    print("\n" + "="*50)
    print("🗑️  EXEMPLES DE SUPPRESSION")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Supprimer une ligne
    print("\n1. Suppression de la ligne 5:")
    manager.delete_row(5)

    # Supprimer plusieurs lignes
    print("\n2. Suppression des lignes 10 à 15:")
    manager.delete_rows(10, 15)

    # Effacer une plage sans supprimer les cellules
    print("\n3. Effacer le contenu de la plage A1:C5:")
    manager.clear_range("A1:C5")


def exemple_recherche():
    """Exemples de recherche"""
    print("\n" + "="*50)
    print("🔍 EXEMPLES DE RECHERCHE")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Rechercher une valeur
    print("\n1. Recherche d'une valeur spécifique:")
    cell = manager.find_cell("Texte à rechercher")
    if cell:
        print(f"Trouvé à la ligne {cell.row}, colonne {cell.col}")

    # Rechercher toutes les occurrences
    print("\n2. Recherche de toutes les occurrences:")
    cells = manager.find_all_cells("Texte")
    for cell in cells:
        print(f"Trouvé à ({cell.row}, {cell.col})")


def exemple_calculs():
    """Exemples de calculs"""
    print("\n" + "="*50)
    print("🧮 EXEMPLES DE CALCULS")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Calculer une somme
    print("\n1. Calcul de la somme de la colonne B (lignes 2 à 10):")
    manager.calculate_sum("B", 2, 10, 11)
    print("Formule =SUM(B2:B10) ajoutée en B11")

    # Calculer une moyenne
    print("\n2. Calcul de la moyenne de la colonne C (lignes 2 à 10):")
    manager.calculate_average("C", 2, 10, 11)
    print("Formule =AVERAGE(C2:C10) ajoutée en C11")

    # Ajouter une formule personnalisée
    print("\n3. Ajout d'une formule personnalisée:")
    manager.set_formula(12, 2, "=B11*2")
    print("Formule =B11*2 ajoutée en B12")


def exemple_formatage():
    """Exemples de formatage"""
    print("\n" + "="*50)
    print("✨ EXEMPLES DE FORMATAGE")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Mettre en gras
    print("\n1. Mise en gras de la première ligne (A1:Z1):")
    manager.set_bold("A1:Z1")

    # Changer la couleur de fond
    print("\n2. Changement de couleur de fond (A1:C1) en bleu clair:")
    manager.set_background_color("A1:C1", 0.8, 0.9, 1.0)

    # Formatage personnalisé
    print("\n3. Formatage personnalisé:")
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


def exemple_complet():
    """Exemple complet d'un workflow typique"""
    print("\n" + "="*50)
    print("🚀 EXEMPLE COMPLET - WORKFLOW")
    print("="*50)

    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # 1. Lire les données existantes
    print("\n1. Lecture des données existantes...")
    df = manager.read_all_data()
    print(f"   Nombre de lignes: {len(df)}")

    # 2. Ajouter de nouvelles données
    print("\n2. Ajout de nouvelles données...")
    nouvelles_donnees = [
        ["Produit A", 150, 5],
        ["Produit B", 200, 3],
        ["Produit C", 180, 7]
    ]
    manager.add_rows(nouvelles_donnees)

    # 3. Calculer le total
    print("\n3. Calcul du total...")
    derniere_ligne = len(df) + len(nouvelles_donnees) + 2
    manager.calculate_sum("B", 2, derniere_ligne - 1, derniere_ligne)

    # 4. Formater les résultats
    print("\n4. Formatage des résultats...")
    manager.set_bold(f"A{derniere_ligne}:C{derniere_ligne}")
    manager.set_background_color(f"A{derniere_ligne}:C{derniere_ligne}", 1.0, 1.0, 0.8)

    print("\n✅ Workflow terminé avec succès!")


if __name__ == "__main__":
    print("🔧 Exemples d'utilisation du Google Sheets Manager")
    print("Décommentez la fonction que vous souhaitez exécuter:\n")

    # Décommentez l'exemple que vous voulez exécuter:

    # exemple_lecture()
    # exemple_ajout()
    # exemple_modification()
    # exemple_suppression()
    # exemple_recherche()
    # exemple_calculs()
    # exemple_formatage()
    # exemple_complet()

    print("\n⚠️  Aucun exemple n'est actuellement actif.")
    print("Décommentez une fonction dans le code pour l'exécuter.")
