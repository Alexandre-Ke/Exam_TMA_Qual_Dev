### Documentation Rapide sur la Todo list

L'application est une todo list très basique en python qui permet d'ajouter des tâches, de les lister et de les marquer comme terminée.

# Lancement de l'application

Le lancement de l'application se fait grâce au fichier main qui se lance grâce à l'une de ces commandes (en fonction de votre variable d'environnement python) :

pyhon3 main.py
python main.py

# Execution des tests

Le lancement des tests se fait grâce à la commande : 

python3 -m unittest tests.test_todo_list -v
python -m unittest tests.test_todo_list -v

# Structure du projet

Le dossier `tests` comporte le fichier `test_todo_list.py` qui permet de lancer 2 tests unitaires sur l'applicaiton (1 cas nominal et 1 cas d'erreur).

Le dossier `app` comporte le fichier `todo_list.py` représentant les fonctionnalités de l'application liés à une Todo List (Ajouter / Lister / Marquer comme terminée / Quitter l'application avec une sauvegarde automatique dans un fichier JSON).

Le fichier `tasks.json` sert au stockage des données.

Le fichier `main` permet de lancer l'application.