using System.Globalization;

if (args.Length != 3 || !EsUnidad(args[1]) || !EsUnidad(args[2]))
{
    return Error("Uso: <valor con punto decimal> <C|F|K> <C|F|K>.");
}

if (!decimal.TryParse(args[0], NumberStyles.Float, CultureInfo.InvariantCulture, out decimal valor))
{
    return Error("Escribe un número finito representable, con punto si tiene decimales.");
}

string origen = args[1].ToUpperInvariant();
string destino = args[2].ToUpperInvariant();
decimal minimo = origen switch
{
    "C" => -273.15m,
    "F" => -459.67m,
    _ => 0m
};

if (valor < minimo)
{
    return Error("La temperatura está por debajo del cero absoluto.");
}

try
{
    // Si las unidades son iguales, no se redondea al pasar por otra unidad.
    decimal resultado = valor;
    if (origen != destino)
    {
        decimal kelvin = origen switch
        {
            "C" => valor + 273.15m,
            "F" => (valor + 459.67m) / 1.8m,
            _ => valor
        };
        resultado = destino switch
        {
            "C" => kelvin - 273.15m,
            "F" => kelvin * 1.8m - 459.67m,
            _ => kelvin
        };
    }
    Console.WriteLine($"{resultado.ToString("G29", CultureInfo.InvariantCulture)} {destino}");
    return 0;
}
catch (OverflowException)
{
    return Error("La conversión excede el rango numérico.");
}

static bool EsUnidad(string texto) =>
    texto.Length == 1 && (texto.ToUpperInvariant() is "C" or "F" or "K");

static int Error(string mensaje)
{
    Console.Error.WriteLine(mensaje);
    return 2;
}
