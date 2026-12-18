function Convertir-Entero([string]$Texto) {
    [long]$valor = 0
    $formato = [System.Globalization.CultureInfo]::InvariantCulture
    $estilo = [System.Globalization.NumberStyles]::AllowLeadingSign
    if ($Texto -cnotmatch '\A[+-]?[0-9]+\z' -or
        -not [long]::TryParse($Texto, $estilo, $formato, [ref]$valor) -or
        $valor -lt -1000000 -or $valor -gt 1000000) {
        throw 'Entrada inválida'
    }
    return $valor
}

try {
    if ($args.Count -ne 2) { throw 'Se esperaban dos argumentos' }
    $a = Convertir-Entero "$($args[0])"
    $b = Convertir-Entero "$($args[1])"
} catch {
    [Console]::Error.WriteLine('Uso: pwsh -File main.ps1 A B (enteros entre -1000000 y 1000000)')
    exit 2
}

Write-Output "Suma: $($a + $b)"
Write-Output "Resta: $($a - $b)"
Write-Output "Multiplicación: $($a * $b)"
if ($b -eq 0) {
    Write-Output 'División: no definida'
} else {
    $cociente = ([double]$a / $b).ToString('G6', [System.Globalization.CultureInfo]::InvariantCulture)
    Write-Output "División: $cociente"
}
