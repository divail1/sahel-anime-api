# Déploiement de l’API Sahel Anime sur Render

## Préparation incluse
- CORS autorise `https://earnest-sawine-82b6c9.netlify.app`.
- Serveur de production Waitress et point d’entrée WSGI `wsgi:app`.
- Contrôle de santé `/api/status`.
- Le démarrage ne lance plus le contrôle Git interactif ni la recherche du domaine distant au moment de l’import.

## Déploiement
1. Décompressez l’archive et envoyez le contenu du dossier dans un dépôt GitHub.
2. Dans Render, créez un **Web Service** à partir de ce dépôt.
3. Paramètres : Build Command `pip install -r requirements.txt` ; Start Command `waitress-serve --host=0.0.0.0 --port=$PORT wsgi:app`.
4. Après le déploiement, testez `https://VOTRE-SERVICE.onrender.com/api/status`. Résultat attendu : `{"API Status":"Online"}`.

## Limites à connaître
- Cette archive prépare le déploiement, mais ne prouve pas que tous les scrapers/résolveurs fonctionneront sur Render. Il faut tester les dépendances natives et les appels aux sites sources sur le service réel.
- Le catalogue est écrit dans `src/data/json/AnimeInfo.json`. Le système de fichiers Render peut être éphémère : prévoyez un stockage persistant ou la régénération du catalogue après redémarrage/redéploiement.
- Certains sites tiers peuvent bloquer les requêtes provenant de Render ou changer leur fonctionnement.
- L’API extrait des informations et liens depuis un site tiers ; cela ne donne pas automatiquement le droit de republier ou diffuser les épisodes. Vérifiez les droits de diffusion avant toute mise en ligne sur Sahel Anime.
- Si le domaine Netlify change, mettez à jour `ALLOWED_ORIGINS` dans `src/api.py`.
