"""Construye y verifica el almacén a partir del CSV publicado."""
import csv
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent


def medida(valor, tipo):
    return None if valor == "NA" else tipo(valor)


def construir():
    with (BASE / "datos/penguins.csv").open(encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))
    dimensiones = {"especie": "species", "isla": "island", "periodo": "year"}
    with TemporaryDirectory(dir=BASE) as temporal:
        salida = Path(temporal) / "palmer.sqlite"
        conexion = sqlite3.connect(salida)
        try:
            conexion.execute("PRAGMA foreign_keys = ON")
            claves = {}
            for tabla, columna in dimensiones.items():
                valores = sorted({fila[columna] for fila in filas})
                claves[tabla] = {valor: i for i, valor in enumerate(valores, 1)}
                conexion.execute(f"CREATE TABLE dim_{tabla}(id INTEGER PRIMARY KEY, valor TEXT NOT NULL UNIQUE)")
                conexion.executemany(f"INSERT INTO dim_{tabla} VALUES (?, ?)",
                                     [(i, valor) for valor, i in claves[tabla].items()])
            conexion.execute("""CREATE TABLE hecho_medicion(
                fila_csv INTEGER PRIMARY KEY,
                especie_id INTEGER NOT NULL REFERENCES dim_especie(id),
                isla_id INTEGER NOT NULL REFERENCES dim_isla(id),
                periodo_id INTEGER NOT NULL REFERENCES dim_periodo(id),
                pico_largo_mm REAL, pico_profundidad_mm REAL,
                aleta_mm INTEGER, masa_g INTEGER, sexo TEXT)""")
            originales = []
            for numero, f in enumerate(filas, 2):
                medidas = (medida(f["bill_length_mm"], float), medida(f["bill_depth_mm"], float),
                           medida(f["flipper_length_mm"], int), medida(f["body_mass_g"], int),
                           medida(f["sex"], str))
                ids = [claves[t][f[c]] for t, c in dimensiones.items()]
                conexion.execute("INSERT INTO hecho_medicion VALUES (?,?,?,?,?,?,?,?,?)",
                                 (numero, *ids, *medidas))
                originales.append((numero, f["species"], f["island"], f["year"], *medidas))
            recuperadas = conexion.execute("""SELECT fila_csv,e.valor,i.valor,p.valor,
                pico_largo_mm,pico_profundidad_mm,aleta_mm,masa_g,sexo FROM hecho_medicion h
                JOIN dim_especie e ON e.id=h.especie_id JOIN dim_isla i ON i.id=h.isla_id
                JOIN dim_periodo p ON p.id=h.periodo_id ORDER BY fila_csv""").fetchall()
            if recuperadas != originales or len(originales) != 344:
                raise ValueError("Las observaciones no coinciden con la edición citada.")
            if conexion.execute("PRAGMA foreign_key_check").fetchall() or conexion.execute("PRAGMA integrity_check").fetchone() != ("ok",):
                raise ValueError("Falló la verificación de integridad.")
            conexion.commit()
        finally:
            conexion.close()
        salida.replace(BASE / "palmer.sqlite")
    print(f"{len(filas)} mediciones verificadas.")


if __name__ == "__main__":
    construir()
