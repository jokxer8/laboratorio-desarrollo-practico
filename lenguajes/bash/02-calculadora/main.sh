#!/usr/bin/env bash
leer_entero() {
    [[ $1 =~ ^[+-]?[0-9]+$ ]] || return 1
    local texto=${1#[+-]} signo=1
    [[ $1 == -* ]] && signo=-1
    while [[ ${#texto} -gt 1 && $texto == 0* ]]; do texto=${texto#0}; done
    (( ${#texto} <= 7 && 10#$texto <= 1000000 )) || return 1
    printf '%s' "$((signo * 10#$texto))"
}

if [[ $# != 2 ]] || ! a=$(leer_entero "$1") || ! b=$(leer_entero "$2"); then
    printf '%s\n' 'Uso: bash main.sh A B (enteros entre -1000000 y 1000000)' >&2
    exit 2
fi

printf 'Suma: %s\nResta: %s\nMultiplicación: %s\n' "$((a+b))" "$((a-b))" "$((a*b))"
if (( b == 0 )); then
    printf '%s\n' 'División: no definida'
else
    LC_ALL=C awk -v a="$a" -v b="$b" 'BEGIN {printf "División: %.6g\n", a/b}'
fi
