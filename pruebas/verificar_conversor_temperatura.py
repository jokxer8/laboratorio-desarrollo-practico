"""Pruebas del conversor 002 a través de su interfaz de consola."""
from decimal import Decimal
from pathlib import Path
import os
import subprocess
import tempfile

RAIZ = Path(__file__).resolve().parents[1]
PROYECTO = RAIZ / "lenguajes/csharp/03-conversor-temperatura/ConversorTemperatura.csproj"

VALIDOS = (
    (("0", "C", "F"), "32 F"),
    (("0", "C", "K"), "273.15 K"),
    (("32", "F", "C"), "0 C"),
    (("32", "F", "K"), "273.15 K"),
    (("273.15", "K", "C"), "0 C"),
    (("273.15", "K", "F"), "32 F"),
    (("-40", "c", "f"), "-40 F"),
    (("-273.15", "C", "K"), "0 K"),
    (("-459.67", "F", "K"), "0 K"),
    (("0", "K", "F"), "-459.67 F"),
    (("37.125", "c", "C"), "37.125 C"),
)
INVALIDOS = (
    (("-273.1501", "C", "C"), "cero absoluto"),
    (("-459.6701", "F", "C"), "cero absoluto"),
    (("-0.0001", "K", "F"), "cero absoluto"),
    (("NaN", "C", "F"), "finito"),
    (("Infinity", "C", "F"), "finito"),
    (("37,5", "C", "K"), "punto"),
    (("1e40", "K", "C"), "representable"),
    (("79228162514264337593543950335", "K", "F"), "rango"),
    (("0", "Z", "K"), "Uso"),
    (("0", "K"), "Uso"),
)

with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(
        ["dotnet", "build", str(PROYECTO), "-c", "Release", "-o", tmp],
        check=True, timeout=180,
    )
    dll = Path(tmp) / "ConversorTemperatura.dll"
    entorno = dict(os.environ, LANG="fr_FR.UTF-8", LC_ALL="fr_FR.UTF-8")

    def ejecutar(args):
        return subprocess.run(
            ["dotnet", str(dll), *args], capture_output=True,
            encoding="utf-8", timeout=10, env=entorno,
        )

    for args, salida in VALIDOS:
        r = ejecutar(args)
        assert r.returncode == 0 and not r.stderr and r.stdout.strip() == salida, (args, r)

    for args, mensaje in INVALIDOS:
        r = ejecutar(args)
        assert r.returncode == 2 and not r.stdout and mensaje in r.stderr, (args, r)

    # 70 °F tiene decimales periódicos en Celsius; comprobar precisión, no texto exacto.
    ida = ejecutar(("70", "F", "C"))
    assert ida.returncode == 0 and not ida.stderr, ida
    numero, unidad = ida.stdout.split()
    assert unidad == "C", ida
    vuelta = ejecutar((numero, "C", "F"))
    assert vuelta.returncode == 0 and not vuelta.stderr, vuelta
    numero, unidad = vuelta.stdout.split()
    assert unidad == "F" and abs(Decimal(numero) - Decimal(70)) < Decimal("0.000001"), vuelta

print(f"Conversor 002: {len(VALIDOS) + len(INVALIDOS) + 1} comprobaciones aprobadas.")
