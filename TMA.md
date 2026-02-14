# Fichier de Tierce Maintenance Applicative (TMA)

### Lien git pour accéder au projet 

https://github.com/Alexandre-Ke/Exam_TMA_Qual_Dev

## Types de maintenance

### Corrective

Il faudrait mettre en place une gestion de la configuration et de journalisation des actions réalisé par une personne qui utilise l'application.

Il faudra faire attention en cas de fichier corrompu `tasks.json` qui pourrait altérer la sauvegarde des tâches.

### Evolutive

On peut envisager d'améliorer l'application, ici elle ne représente qu'une simple todo list dans un terminal avec des fonctionnalités primaires. 

On pourrait :

- Mettre en place une meilleure interface, avec du web par exemple pour un meilleure confort de l'application.

- Ajouter de nouvelles commandes comme la suppression et l'édition de tâche

- Mettre en place une base de donné et non pas un simple fichier JSON

### Préventive

Revoir toute l'application, que ce soit les `tests` et la partie `app` pour s'assurer que tout fonctionne correctement.

On pourrait : 

- Ajouter une validation des inputs des utilisateurs pour confirmer chaque actions

- Mieux tester les cas limites comme l'utilisation de caractères spéciaux, nombre très conséquent de tâches, données non valides dans le fichier `tasks.json`, etc.

- Vérifier que le format JSON reste valide au fur et à mesure de l'avancement de l'application.

- Améliorer la gestion d'erreurs avec des messages plus explicites pour une meilleures compréhension des développeurs et des utilisateurs.


Attention, il s'agit d'une application développé en `Python`, donc il va falloir apprendre se langage si jamais vous ne le connaissais pas encore.

### Processus de traitement d'un incident

Il y'a quelques messages d'erreurs qui sont mis dans l'application pour avertir d'un problème à l'utilisateur mais il va falloir que ça soit améliorer comme dit pour la maintenance de l'application.

### Gestion des démandes d'évolution

Prévoir de modifier l'application en fonction des demandes des différents utilisateurs et des points clés développés dans la partie maintenance de la TMA.