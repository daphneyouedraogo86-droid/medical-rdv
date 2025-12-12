# RDV Santé - Prêt pour déploiement (Render / PythonAnywhere)

Ce projet Flask est prêt à être déployé sur un hébergeur gratuit comme **Render** ou **PythonAnywhere**.
Tu peux aussi l'héberger sur Railway, Vercel (backend serverless) ou un VPS.

## Contenu
- `app.py` : l'application Flask principale (configuration légère pour prod).
- `requirements.txt` : dépendances (incl. gunicorn).
- `Procfile` : commande web pour Render.
- `templates/`, `static/` : interface HTML/CSS.
- `data.db` : base vide (non incluse), SQLite auto-créée.
- `README_DEPLOY.md` : ce fichier.

## Option A — Déployer sur Render (recommandé, gratuit)
1. Crée un compte sur https://render.com (ou connecte-toi avec GitHub).
2. Crée un nouveau **Web Service**.
3. Choisis **Connect a repository** → si tu n'as pas de repo GitHub, crée-en (tu peux le faire depuis ton téléphone via l'app GitHub ou via le site).
   - Nomme le repo `rdv-sante` et push les fichiers (ou téléverse le ZIP et extrais sur GitHub).
4. Dans Render, sélectionne ton repo `rdv-sante`.
5. Build command: `pip install -r requirements.txt`
   Start command: `gunicorn app:app`
6. Laisse Render déployer. Il te donne une URL du type `https://your-service.onrender.com`.
7. Partage cette URL — ton site sera accessible depuis un téléphone.

## Option B — Déployer sur PythonAnywhere (si tu veux faire tout depuis le navigateur)
1. Crée un compte gratuit sur https://www.pythonanywhere.com
2. Dans "Files", upload le dossier zippé (ou téléverse les fichiers un par un).
3. Dans "Web", crée une nouvelle Web app → Choisis "Manual configuration" → Python 3.10+.
4. Modifie le WSGI file pour importer `app` depuis `app.py` :
   ```
   from app import app as application
   ```
5. Installe les dépendances dans une console Bash:
   ```
   pip3 install --user -r requirements.txt
   ```
6. Reload the web app. PythonAnywhere fournit une URL `yourusername.pythonanywhere.com`.

## Remarques
- Ceci utilise SQLite (fichier `data.db`) : pour un vrai usage multi-utilisateurs en prod, pense à PostgreSQL ou MySQL.
- Pour email notifications ou sécurité, il faudra ajouter des configurations (je peux t'aider).
- Je **ne peux pas héberger** le site pour toi, mais je te fournis tout prêt à déployer.

## Besoin d'aide ?
Dis-moi si tu veux que :
- Je crée un repo GitHub complet pour toi (je te fournis les fichiers à coller) ;
- Je génère une version avec Docker ;
- J'ajoute espace médecin + espace patient + authentification.
