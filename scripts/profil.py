"""Profil de chaque colonne des deux éditions : nb de modalités, non-réponses, modalités principales."""
import sys
from pathlib import Path

import duckdb

raw_db, out_path = Path(sys.argv[1]), Path(sys.argv[2])
con = duckdb.connect(str(raw_db), read_only=True)

lines = []
for table in ("b22", "b25"):
    n = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
    cols = [r[0] for r in con.execute(
        "SELECT column_name FROM duckdb_columns() WHERE table_name = ? ORDER BY column_index", [table]).fetchall()]
    lines.append(f"########## {table} ({n} lignes)")
    for i, col in enumerate(cols, 1):
        q = f'"{col.replace(chr(34), chr(34) * 2)}"'
        n_null, n_dist = con.execute(
            f"SELECT count(*) FILTER (WHERE {q} IS NULL OR trim({q}) = ''), count(DISTINCT {q}) FROM {table}").fetchone()
        top = con.execute(
            f"SELECT {q}, count(*) c FROM {table} WHERE {q} IS NOT NULL AND trim({q}) <> '' "
            f"GROUP BY 1 ORDER BY c DESC LIMIT 8").fetchall()
        tops = " ; ".join(f"{str(v)[:60]} ({c})" for v, c in top)
        lines.append(f"[{i}] {col[:110]}\n    vides={n_null} modalités={n_dist} :: {tops}")

out_path.write_text("\n".join(lines), encoding="utf-8")
print(f"{len(lines)} lignes écrites dans {out_path}")
