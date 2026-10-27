---
paths:
  - "scripts/**"
  - "notebook/**"
---

# Contrôles avant de livrer

1. Reconstruire la base : `python -I scripts/build_bdmc.py data/raw data/build/bdmc.duckdb`.
2. Lancer `python -I scripts/check_bdmc.py data/build/bdmc.duckdb` et vérifier :
   - 2 481 élèves en 2022, 2 411 en 2025 ;
   - 49 indicateurs dans `comparabilite` ;
   - aucun nouveau code « non documenté » en dehors de VSC15 code 8.
3. Exécuter le notebook en local (`run_notebook.py`) : aucune cellule en erreur. Puis `check_notebook.py` sur le notebook exécuté : code masqué partout, une « Lecture » avant chaque graphique.
4. Relire `data/build/sorties.txt` : chaque chiffre cité dans un commentaire doit y figurer ou sortir d'une requête.
5. Exporter quelques figures (`export_figures.py`, une figure par processus si kaleido bloque) et les regarder : étiquettes coupées, légende sur le titre.
