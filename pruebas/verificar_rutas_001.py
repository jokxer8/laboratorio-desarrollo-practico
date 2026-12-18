"""Comprueba las interfaces de consola de las prácticas 000 y 001."""
import argparse
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "lenguajes"
CASOS = (
    (("10", "4"), ("14", "6", "40", "2.5")),
    (("10", "0"), ("10", "10", "0", "no definida")),
    (("-3", "+02"), ("-1", "-5", "-6", "-1.5")),
    (("1000000", "1000000"), ("2000000", "0", "1000000000000", "1")),
    (("abc", "4"), None),
    (("1000001", "4"), None),
    (("3",), None),
)


def ejecutar(comando, args=()):
    return subprocess.run([*comando, *args], capture_output=True, encoding="utf-8", timeout=25)


def comprobar(ruta, saludo, calculadora):
    r = ejecutar(saludo)
    assert (r.returncode, r.stdout.strip(), r.stderr) == (0, "Hola, mundo!", ""), r
    for args, resultado in CASOS:
        r = ejecutar(calculadora, args)
        if resultado is None:
            assert r.returncode == 2 and not r.stdout and "Uso:" in r.stderr, (args, r)
        else:
            nombres = ("Suma", "Resta", "Multiplicación", "División")
            esperado = [f"{k}: {v}" for k, v in zip(nombres, resultado)]
            assert r.returncode == 0 and not r.stderr and r.stdout.splitlines() == esperado, (args, r)
    print(f"{ruta}: 8/8 comprobaciones aprobadas.")


def probar(ruta):
    with tempfile.TemporaryDirectory() as tmp:
        comandos = []
        for ejercicio in ("01-hola-mundo", "02-calculadora"):
            carpeta = ROOT / ruta / ejercicio
            if ruta == "powershell":
                comandos.append(["pwsh", "-NoLogo", "-NoProfile", "-NonInteractive", "-File", str(carpeta / "main.ps1")])
                continue
            salida = Path(tmp) / ejercicio
            subprocess.run(["dotnet", "build", str(carpeta), "-c", "Release", "-o", str(salida), "-warnaserror"], check=True, timeout=120)
            configuracion, = salida.glob("*.runtimeconfig.json")
            dll = salida / (configuracion.name.removesuffix(".runtimeconfig.json") + ".dll")
            comandos.append(["dotnet", str(dll)])
        comprobar(ruta, *comandos)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ruta", choices=("csharp", "powershell"))
    probar(parser.parse_args().ruta)
