"""Exporte la table harmonisée (Parquet) et la table de comparabilité (CSV) à côté de bdmc.duckdb."""
import sys
from pathlib import Path

import duckdb

db = Path(sys.argv[1])
con = duckdb.connect(str(db), read_only=True)
out = db.parent.as_posix()
con.execute(f"COPY harmonise TO '{out}/harmonise.parquet' (FORMAT parquet)")
con.execute(f"COPY comparabilite TO '{out}/comparabilite.csv' (HEADER)")
print("ok")
