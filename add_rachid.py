"""
Script simple pour ajouter "Rachid" à la cellule A1
"""

from google_sheets_manager import GoogleSheetsManager
from config import SPREADSHEET_ID


def main():
    print("🚀 Connexion à Google Sheets...")

    try:
        # Créer le gestionnaire
        manager = GoogleSheetsManager(SPREADSHEET_ID)

        # Ajouter "Rachid" à la cellule A1 (ligne 1, colonne 1)
        print("\n✏️  Ajout de 'Rachid' à la cellule A1...")
        manager.update_cell(1, 1, "Rachid")

        print("\n✅ Succès ! 'Rachid' a été ajouté à la cellule A1")
        print(f"🔗 Voir votre feuille: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}")

    except FileNotFoundError as e:
        print("\n❌ Erreur : Le fichier credentials.json est manquant !")
        print("\n📋 Pour résoudre ce problème :")
        print("1. Allez sur https://console.cloud.google.com/")
        print("2. Sélectionnez votre projet Google Cloud")
        print("3. Activez l'API Google Sheets")
        print("4. Créez des credentials OAuth 2.0 (Type: Desktop app)")
        print("5. Téléchargez le fichier JSON et renommez-le 'credentials.json'")
        print("6. Placez credentials.json dans le dossier NCE")
        print("\n📖 Consultez le README.md pour plus de détails")

    except Exception as e:
        print(f"\n❌ Erreur : {str(e)}")
        print("\n💡 Vérifiez que :")
        print("- Vous avez installé les dépendances : pip install -r requirements.txt")
        print("- Votre fichier credentials.json est valide")
        print("- Vous avez accès à la feuille Google Sheets")


if __name__ == "__main__":
    main()
