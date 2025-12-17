"""
Google Sheets Manager - Script pour gérer votre feuille Google Sheets
Permet d'ajouter, modifier, supprimer des lignes et effectuer des calculs
"""

import gspread
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import os
import pickle
import pandas as pd
from typing import List, Dict, Any, Optional


class GoogleSheetsManager:
    """Gestionnaire pour les opérations sur Google Sheets"""

    # Scopes nécessaires pour lire et écrire dans Google Sheets
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

    def __init__(self, spreadsheet_id: str, credentials_file: str = 'credentials.json'):
        """
        Initialise le gestionnaire Google Sheets

        Args:
            spreadsheet_id: L'ID de la feuille Google Sheets
            credentials_file: Le chemin vers le fichier credentials.json
        """
        self.spreadsheet_id = spreadsheet_id
        self.credentials_file = credentials_file
        self.client = None
        self.spreadsheet = None
        self._authenticate()

    def _authenticate(self):
        """Authentifie l'utilisateur avec Google Sheets API"""
        creds = None

        # Le fichier token.pickle stocke les tokens d'accès et de rafraîchissement
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                creds = pickle.load(token)

        # Si les credentials n'existent pas ou sont invalides, on demande une nouvelle connexion
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, self.SCOPES)
                creds = flow.run_local_server(port=0)

            # Sauvegarde les credentials pour la prochaine exécution
            with open('token.pickle', 'wb') as token:
                pickle.dump(creds, token)

        # Autorise le client gspread
        self.client = gspread.authorize(creds)
        self.spreadsheet = self.client.open_by_key(self.spreadsheet_id)
        print(f"✅ Connecté à la feuille: {self.spreadsheet.title}")

    def get_worksheet(self, worksheet_name: Optional[str] = None, worksheet_index: int = 0):
        """
        Récupère une feuille de calcul spécifique

        Args:
            worksheet_name: Nom de la feuille (optionnel)
            worksheet_index: Index de la feuille si le nom n'est pas fourni (défaut: 0)

        Returns:
            L'objet worksheet
        """
        if worksheet_name:
            return self.spreadsheet.worksheet(worksheet_name)
        else:
            return self.spreadsheet.get_worksheet(worksheet_index)

    def list_worksheets(self) -> List[str]:
        """Liste toutes les feuilles du classeur"""
        worksheets = self.spreadsheet.worksheets()
        names = [ws.title for ws in worksheets]
        print(f"📋 Feuilles disponibles: {', '.join(names)}")
        return names

    # ==================== LECTURE DE DONNÉES ====================

    def read_all_data(self, worksheet_name: Optional[str] = None) -> pd.DataFrame:
        """
        Lit toutes les données d'une feuille et les retourne en DataFrame

        Args:
            worksheet_name: Nom de la feuille (optionnel)

        Returns:
            DataFrame pandas avec les données
        """
        worksheet = self.get_worksheet(worksheet_name)
        data = worksheet.get_all_records()
        df = pd.DataFrame(data)
        print(f"📊 Données lues: {len(df)} lignes, {len(df.columns)} colonnes")
        return df

    def read_range(self, range_name: str, worksheet_name: Optional[str] = None) -> List[List]:
        """
        Lit une plage spécifique de cellules

        Args:
            range_name: Plage en notation A1 (ex: 'A1:C10')
            worksheet_name: Nom de la feuille (optionnel)

        Returns:
            Liste de listes avec les valeurs
        """
        worksheet = self.get_worksheet(worksheet_name)
        values = worksheet.get(range_name)
        print(f"📖 Plage '{range_name}' lue: {len(values)} lignes")
        return values

    def read_cell(self, row: int, col: int, worksheet_name: Optional[str] = None) -> Any:
        """
        Lit une cellule spécifique

        Args:
            row: Numéro de ligne (commence à 1)
            col: Numéro de colonne (commence à 1)
            worksheet_name: Nom de la feuille (optionnel)

        Returns:
            Valeur de la cellule
        """
        worksheet = self.get_worksheet(worksheet_name)
        value = worksheet.cell(row, col).value
        print(f"🔍 Cellule ({row}, {col}): {value}")
        return value

    # ==================== AJOUT DE DONNÉES ====================

    def add_row(self, values: List[Any], worksheet_name: Optional[str] = None):
        """
        Ajoute une nouvelle ligne à la fin de la feuille

        Args:
            values: Liste de valeurs à ajouter
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.append_row(values)
        print(f"✅ Ligne ajoutée: {values}")

    def add_rows(self, rows: List[List[Any]], worksheet_name: Optional[str] = None):
        """
        Ajoute plusieurs lignes à la fin de la feuille

        Args:
            rows: Liste de listes de valeurs à ajouter
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.append_rows(rows)
        print(f"✅ {len(rows)} lignes ajoutées")

    def insert_row(self, values: List[Any], index: int, worksheet_name: Optional[str] = None):
        """
        Insère une ligne à un index spécifique

        Args:
            values: Liste de valeurs à insérer
            index: Position d'insertion (commence à 1)
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.insert_row(values, index)
        print(f"✅ Ligne insérée à la position {index}: {values}")

    # ==================== MODIFICATION DE DONNÉES ====================

    def update_cell(self, row: int, col: int, value: Any, worksheet_name: Optional[str] = None):
        """
        Met à jour une cellule spécifique

        Args:
            row: Numéro de ligne (commence à 1)
            col: Numéro de colonne (commence à 1)
            value: Nouvelle valeur
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.update_cell(row, col, value)
        print(f"✅ Cellule ({row}, {col}) mise à jour: {value}")

    def update_range(self, range_name: str, values: List[List[Any]], worksheet_name: Optional[str] = None):
        """
        Met à jour une plage de cellules

        Args:
            range_name: Plage en notation A1 (ex: 'A1:C10')
            values: Liste de listes avec les nouvelles valeurs
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.update(range_name, values)
        print(f"✅ Plage '{range_name}' mise à jour")

    def update_row(self, row_index: int, values: List[Any], worksheet_name: Optional[str] = None):
        """
        Met à jour une ligne entière

        Args:
            row_index: Numéro de la ligne (commence à 1)
            values: Liste de nouvelles valeurs
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        num_cols = len(values)
        range_name = f"A{row_index}:{chr(64 + num_cols)}{row_index}"
        worksheet.update(range_name, [values])
        print(f"✅ Ligne {row_index} mise à jour: {values}")

    # ==================== SUPPRESSION DE DONNÉES ====================

    def delete_row(self, row_index: int, worksheet_name: Optional[str] = None):
        """
        Supprime une ligne

        Args:
            row_index: Numéro de la ligne à supprimer (commence à 1)
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.delete_rows(row_index)
        print(f"🗑️  Ligne {row_index} supprimée")

    def delete_rows(self, start_index: int, end_index: int, worksheet_name: Optional[str] = None):
        """
        Supprime plusieurs lignes

        Args:
            start_index: Index de début (inclus, commence à 1)
            end_index: Index de fin (inclus)
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.delete_rows(start_index, end_index)
        print(f"🗑️  Lignes {start_index} à {end_index} supprimées")

    def clear_range(self, range_name: str, worksheet_name: Optional[str] = None):
        """
        Efface le contenu d'une plage de cellules

        Args:
            range_name: Plage en notation A1 (ex: 'A1:C10')
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.batch_clear([range_name])
        print(f"🗑️  Plage '{range_name}' effacée")

    # ==================== RECHERCHE ET FILTRAGE ====================

    def find_cell(self, query: str, worksheet_name: Optional[str] = None):
        """
        Recherche une cellule contenant une valeur spécifique

        Args:
            query: Texte à rechercher
            worksheet_name: Nom de la feuille (optionnel)

        Returns:
            L'objet Cell trouvé ou None
        """
        worksheet = self.get_worksheet(worksheet_name)
        cell = worksheet.find(query)
        if cell:
            print(f"🔍 Trouvé '{query}' à la position ({cell.row}, {cell.col})")
            return cell
        else:
            print(f"❌ '{query}' non trouvé")
            return None

    def find_all_cells(self, query: str, worksheet_name: Optional[str] = None):
        """
        Recherche toutes les cellules contenant une valeur spécifique

        Args:
            query: Texte à rechercher
            worksheet_name: Nom de la feuille (optionnel)

        Returns:
            Liste des objets Cell trouvés
        """
        worksheet = self.get_worksheet(worksheet_name)
        cells = worksheet.findall(query)
        print(f"🔍 {len(cells)} cellule(s) trouvée(s) contenant '{query}'")
        return cells

    # ==================== CALCULS ET FORMULES ====================

    def set_formula(self, row: int, col: int, formula: str, worksheet_name: Optional[str] = None):
        """
        Définit une formule dans une cellule

        Args:
            row: Numéro de ligne (commence à 1)
            col: Numéro de colonne (commence à 1)
            formula: Formule à appliquer (ex: '=SUM(A1:A10)')
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.update_cell(row, col, formula)
        print(f"✅ Formule ajoutée en ({row}, {col}): {formula}")

    def calculate_sum(self, column: str, start_row: int, end_row: int,
                     result_row: int, worksheet_name: Optional[str] = None):
        """
        Calcule la somme d'une colonne et place le résultat

        Args:
            column: Lettre de la colonne (ex: 'A')
            start_row: Ligne de début
            end_row: Ligne de fin
            result_row: Ligne où placer le résultat
            worksheet_name: Nom de la feuille (optionnel)
        """
        formula = f"=SUM({column}{start_row}:{column}{end_row})"
        worksheet = self.get_worksheet(worksheet_name)
        col_index = ord(column.upper()) - 64
        self.set_formula(result_row, col_index, formula, worksheet_name)

    def calculate_average(self, column: str, start_row: int, end_row: int,
                         result_row: int, worksheet_name: Optional[str] = None):
        """
        Calcule la moyenne d'une colonne et place le résultat

        Args:
            column: Lettre de la colonne (ex: 'A')
            start_row: Ligne de début
            end_row: Ligne de fin
            result_row: Ligne où placer le résultat
            worksheet_name: Nom de la feuille (optionnel)
        """
        formula = f"=AVERAGE({column}{start_row}:{column}{end_row})"
        worksheet = self.get_worksheet(worksheet_name)
        col_index = ord(column.upper()) - 64
        self.set_formula(result_row, col_index, formula, worksheet_name)

    # ==================== FORMATAGE ====================

    def format_cells(self, range_name: str, format_dict: Dict, worksheet_name: Optional[str] = None):
        """
        Formate une plage de cellules

        Args:
            range_name: Plage en notation A1 (ex: 'A1:C10')
            format_dict: Dictionnaire de formatage (voir documentation gspread)
            worksheet_name: Nom de la feuille (optionnel)
        """
        worksheet = self.get_worksheet(worksheet_name)
        worksheet.format(range_name, format_dict)
        print(f"✨ Plage '{range_name}' formatée")

    def set_bold(self, range_name: str, worksheet_name: Optional[str] = None):
        """Met le texte en gras"""
        format_dict = {"textFormat": {"bold": True}}
        self.format_cells(range_name, format_dict, worksheet_name)

    def set_background_color(self, range_name: str, red: float, green: float, blue: float,
                            worksheet_name: Optional[str] = None):
        """
        Définit la couleur de fond (valeurs RGB entre 0 et 1)

        Args:
            range_name: Plage en notation A1
            red: Composante rouge (0-1)
            green: Composante verte (0-1)
            blue: Composante bleue (0-1)
            worksheet_name: Nom de la feuille (optionnel)
        """
        format_dict = {
            "backgroundColor": {
                "red": red,
                "green": green,
                "blue": blue
            }
        }
        self.format_cells(range_name, format_dict, worksheet_name)


def main():
    """Exemple d'utilisation"""

    # ID de votre feuille Google Sheets (extrait de l'URL)
    SPREADSHEET_ID = "10qSFU5PoZG9d2riEdi4h93vwI-etTft221m7l2MdVDw"

    # Créer le gestionnaire
    manager = GoogleSheetsManager(SPREADSHEET_ID)

    # Lister les feuilles disponibles
    manager.list_worksheets()

    # ===== EXEMPLES D'UTILISATION =====

    # 1. Lire toutes les données
    # df = manager.read_all_data()
    # print(df.head())

    # 2. Ajouter une ligne
    # manager.add_row(["Valeur1", "Valeur2", "Valeur3"])

    # 3. Modifier une cellule
    # manager.update_cell(2, 1, "Nouvelle valeur")

    # 4. Supprimer une ligne
    # manager.delete_row(5)

    # 5. Calculer une somme
    # manager.calculate_sum("B", 2, 10, 11)

    # 6. Rechercher une valeur
    # cell = manager.find_cell("Texte à rechercher")

    print("\n✅ Script terminé avec succès!")


if __name__ == "__main__":
    main()
