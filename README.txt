Ce qui est déjà fait :

• La structure principale de l'application web est prête avec une barre de navigation en haut comportant 7 onglets (Accueil, Définition, Biographie, Utilité, Processus, Test, À propos).
• Le design de la page d'accueil est terminé.
• Algorithme Dijkstra-Moore (Partie 1 et 2).
• la partie utilité terminée 

Comment lancer l'app ?

- Installer les bibliothèques avec le terminal (cmd) :
pip install streamlit streamlit-option-menu base64

- Lancer l'app :
Ouvrez le terminal dans le dossier du projet et tapez :
streamlit run app.py

Si ça ne fonctionne pas essayez de taper :
python -m streamlit run app.py

- Pour arrêter l'app, utilisez : Ctrl + C

Remarque : pour éviter de relancer l'app à chaque modification, essayez :
streamlit run app.py --server.runOnSave true
ou
python -m streamlit run app.py --server.runOnSave true

Ce qu'il reste à faire :

ihssan el amini:
•Remplir le contenu d'onglets  : Utilité (terminé )

Le reste :
• Remplir le contenu des autres onglets
• ...
