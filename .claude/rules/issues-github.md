# Issues GitHub : suivi des sous-tâches

S'applique dès qu'on traite une issue du dépôt `maudgranger-lab/bien-dans-mes-claquettes`.

## Avant de commencer

- Lire l'issue et sa liste de cases : `gh issue view <n> --json body --jq .body`.
- Travailler dans l'ordre des cases quand c'est possible.

## Pendant le travail : cocher au fil de l'eau

- **Cocher une case dès que la sous-tâche est faite et vérifiée**, sans attendre la fin de l'issue : l'utilisatrice suit l'avancement sur GitHub.
- Procédure : `python -I scripts/cocher_issue.py <n> "<début du texte de la case>" ["<précision>"]`. Le script repart du corps **actuel** de l'issue (il a pu être modifié sur GitHub), coche la seule ligne concernée et republie ; il refuse si le début de texte correspond à zéro ou plusieurs cases.
- Ne cocher que ce qui a réellement été fait et vérifié (exécution, contrôle, capture). Si la sous-tâche a été faite autrement que prévu, ou seulement en partie, la cocher et ajouter à la fin de la ligne une précision en italique (`*Vérifié sur… / fait par…*`).
- Une sous-tâche abandonnée ou bloquée reste décochée, avec un commentaire sur l'issue qui explique pourquoi.
- Ne jamais modifier le texte des autres cases ni supprimer de case.

## À la fin

- Toutes les cases sont cochées : le message de commit se termine par `Closes #<n>`, l'issue se ferme au `git push`.
- Une case reste décochée : écrire `Refs #<n>` à la place et dire à l'utilisatrice ce qui manque.
- Vérifier l'état de l'issue après le push : `gh issue view <n> --json state`.
