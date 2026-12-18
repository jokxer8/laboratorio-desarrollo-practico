using System.Globalization;
using System.Text.RegularExpressions;

static bool LeerEntero(string texto, out long valor)
{
    valor = 0;
    return Regex.IsMatch(texto, @"\A[+-]?[0-9]+\z")
        && long.TryParse(texto, NumberStyles.AllowLeadingSign, CultureInfo.InvariantCulture, out valor)
        && valor is >= -1000000 and <= 1000000;
}

if (args.Length != 2 || !LeerEntero(args[0], out long a) || !LeerEntero(args[1], out long b))
{
    Console.Error.WriteLine("Uso: calculadora A B (enteros entre -1000000 y 1000000)");
    return 2;
}

Console.WriteLine($"Suma: {a + b}");
Console.WriteLine($"Resta: {a - b}");
Console.WriteLine($"Multiplicación: {a * b}");
Console.WriteLine(b == 0
    ? "División: no definida"
    : "División: " + ((double)a / b).ToString("G6", CultureInfo.InvariantCulture));
return 0;
