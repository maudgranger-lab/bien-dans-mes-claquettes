"""Contrôles de bdmc.duckdb : vides par indicateur et par édition, modalités, codes non documentés."""
import sys

import duckdb

sys.stdout.reconfigure(encoding="utf-8")  # console Windows en cp1252
con = duckdb.connect(sys.argv[1], read_only=True)
cols = [c for (c,) in con.execute(
    "SELECT column_name FROM duckdb_columns() WHERE table_name = 'harmonise' AND column_name NOT IN ('edition', 'id_eleve')"
).fetchall()]

print("== Vides par édition (n2022=2481, n2025=2411)")
for c in cols:
    v = con.execute(f"SELECT edition, count(*) FILTER (WHERE {c} IS NULL) FROM harmonise GROUP BY 1 ORDER BY 1").fetchall()
    print(f"  {c:32s} " + "  ".join(f"{e}:{n}" for e, n in v))

print("\n== Modalités (2022 | 2025)")
for c in cols:
    rows = con.execute(f"""
        SELECT {c}::VARCHAR, count(*) FILTER (WHERE edition = 2022), count(*) FILTER (WHERE edition = 2025)
        FROM harmonise GROUP BY 1 ORDER BY 1 NULLS LAST""").fetchall()
    if len(rows) <= 12:
        print(f"  {c}: " + " ; ".join(f"{v} ({a}|{b})" for v, a, b in rows))

print("\n== Codes non documentés (choix multiples 2025)")
for q, lib, n in con.execute("""
        SELECT question, libelle, count(*) FROM choix_multiple_2025 WHERE libelle LIKE '%non documenté%'
        GROUP BY ALL ORDER BY 1, 2""").fetchall():
    print(f"  {q}: {lib} → {n}")

print("\n== Correspondance ODD")
colonnes = {
    "harmonise": {r[0] for r in con.execute("DESCRIBE harmonise").fetchall()},
    "reponse_2025": {r[0] for r in con.execute("DESCRIBE reponse_2025").fetchall()},
}
lignes = con.execute("SELECT indicateur, source FROM correspondance_odd").fetchall()
inconnus = [i for i, s in lignes if not any(c == i or (i == "SM1" and c.startswith("SM1")) for c in colonnes[s])]
print(f"  {len(lignes)} rattachements, {len(inconnus)} indicateur(s) inconnu(s) : {inconnus}")
