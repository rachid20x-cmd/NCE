# 🔧 Guide de Configuration Rapide

## ⚠️ Configuration requise avant d'exécuter les scripts

Avant de pouvoir utiliser le script pour ajouter "Rachid" à votre feuille, vous devez configurer l'authentification Google.

## 📝 Étapes de configuration (5-10 minutes)

### Étape 1 : Accéder à Google Cloud Console

1. Allez sur : **https://console.cloud.google.com/**
2. Connectez-vous avec votre compte Google
3. Sélectionnez votre projet existant (ou créez-en un nouveau si nécessaire)

### Étape 2 : Activer l'API Google Sheets

1. Dans le menu de gauche, cliquez sur **APIs & Services** > **Library**
2. Dans la barre de recherche, tapez : `Google Sheets API`
3. Cliquez sur le résultat "Google Sheets API"
4. Cliquez sur le bouton bleu **ENABLE** (Activer)

### Étape 3 : Créer les Credentials OAuth 2.0

#### 3a. Configurer l'écran de consentement (si pas déjà fait)

1. Allez dans **APIs & Services** > **OAuth consent screen**
2. Choisissez **External** comme type d'utilisateur
3. Cliquez sur **CREATE**
4. Remplissez les informations requises :
   - **App name** : "Google Sheets Manager" (ou un autre nom)
   - **User support email** : votre email
   - **Developer contact** : votre email
5. Cliquez sur **SAVE AND CONTINUE**
6. À l'étape "Scopes", cliquez simplement sur **SAVE AND CONTINUE**
7. À l'étape "Test users", ajoutez votre adresse email :
   - Cliquez sur **ADD USERS**
   - Entrez votre adresse email
   - Cliquez sur **ADD**
8. Cliquez sur **SAVE AND CONTINUE**
9. Cliquez sur **BACK TO DASHBOARD**

#### 3b. Créer les credentials

1. Allez dans **APIs & Services** > **Credentials**
2. Cliquez sur **+ CREATE CREDENTIALS** en haut
3. Sélectionnez **OAuth client ID**
4. Pour "Application type", choisissez **Desktop app**
5. Donnez un nom : "Google Sheets Manager Desktop"
6. Cliquez sur **CREATE**
7. Une fenêtre s'ouvrira avec vos credentials - cliquez sur **DOWNLOAD JSON**
8. **Renommez** le fichier téléchargé en `credentials.json`
9. **Déplacez** `credentials.json` dans le dossier `NCE`

### Étape 4 : Installer les dépendances Python

Ouvrez un terminal dans le dossier NCE et exécutez :

```bash
pip install -r requirements.txt
```

### Étape 5 : Exécuter le script

Une fois `credentials.json` en place, exécutez :

```bash
python add_rachid.py
```

La première fois :
- Une fenêtre de navigateur s'ouvrira
- Connectez-vous avec votre compte Google
- Autorisez l'application à accéder à vos Google Sheets
- Un fichier `token.pickle` sera créé automatiquement
- Vous n'aurez plus besoin de vous authentifier par la suite !

## ✅ Vérification

Pour vérifier que credentials.json est bien en place :

```bash
ls -la credentials.json
```

Si vous voyez le fichier listé, vous êtes prêt !

## 🆘 Problèmes courants

### "credentials.json not found"
→ Assurez-vous que le fichier est bien dans le dossier NCE et qu'il s'appelle exactement `credentials.json`

### "Access denied" ou "Permission denied"
→ Assurez-vous d'avoir ajouté votre email dans les "Test users" de l'écran de consentement OAuth

### "API not enabled"
→ Retournez à l'étape 2 et vérifiez que l'API Google Sheets est bien activée

## 📚 Ressources

- [Documentation Google Cloud Console](https://console.cloud.google.com/)
- [Guide OAuth 2.0](https://developers.google.com/identity/protocols/oauth2)

---

**Une fois configuré, vous pourrez modifier votre Google Sheet en une seule commande ! 🚀**
