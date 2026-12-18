"""Pruebas de humo de C, C++, Bash y SQL (SQLite)."""
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent.parent / "lenguajes"
CASOS = (
    (("10", "4"), 0, ("14", "6", "40", "2.5")),
    (("10", "0"), 0, ("10", "10", "0", "no definida")),
    (("-3", "+02"), 0, ("-1", "-5", "-6", "-1.5")),
    (("1000000", "1000000"), 0, ("2000000", "0", "1000000000000", "1")),
    (("abc", "4"), 2, None),
    (("1000001", "4"), 2, None),
    (("3",), 2, None),
)

def ejecutar(cmd, *args):
    return subprocess.run([*cmd, *args], capture_output=True, encoding="utf-8", timeout=15)

def comprobar_programas(nombre, saludo, calculadora):
    r = ejecutar(saludo)
    assert r.returncode == 0 and r.stdout.strip() == "Hola, mundo!", (nombre, r)
    for args, estado, valores in CASOS:
        r = ejecutar(calculadora, *args)
        assert r.returncode == estado, (nombre, args, r)
        if valores is None:
            assert not r.stdout and "Uso:" in r.stderr, (nombre, args, r)
        else:
            esperado = [f"{k}: {v}" for k, v in zip(
                ("Suma", "Resta", "Multiplicación", "División"), valores
            )]
            assert r.stdout.splitlines() == esperado and not r.stderr, (nombre, args, r)
    print(f"{nombre}: 8/8")

with tempfile.TemporaryDirectory() as temp:
    for nombre, compilador, norma, ext in (
        ("c", "gcc", "c17", "c"), ("cpp", "g++", "c++17", "cpp"),
    ):
        if not shutil.which(compilador):
            raise SystemExit(f"Falta {compilador}")
        comandos = []
        for sub in ("01-hola-mundo", "02-calculadora"):
            programa = Path(temp) / f"{nombre}-{sub}"
            subprocess.run(
                [compilador, f"-std={norma}", "-Wall", "-Wextra", "-Werror",
                 str(ROOT / nombre / sub / f"main.{ext}"), "-o", str(programa)],
                check=True, timeout=30,
            )
            comandos.append([str(programa)])
        comprobar_programas(nombre, *comandos)

comprobar_programas(
    "bash", ["bash", str(ROOT / "bash/01-hola-mundo/main.sh")],
    ["bash", str(ROOT / "bash/02-calculadora/main.sh")],
)

with sqlite3.connect(":memory:") as db:
    hola = (ROOT / "sql/01-hola-mundo/main.sql").read_text(encoding="utf-8")
    calc = (ROOT / "sql/02-calculadora/main.sql").read_text(encoding="utf-8")
    assert db.execute(hola).fetchone() == ("Hola, mundo!",)
    assert db.execute(calc).fetchone() == (14, 6, 40, 2.5)
    assert db.execute(calc.replace("CAST(4.0", "CAST(0.0", 1)).fetchone() == (10, 10, 0, None)
print(f"SQL (SQLite {sqlite3.sqlite_version}): 3/3")
