#include <stdio.h>
#include <stdlib.h>
#include <errno.h>

static int leer_entero(const char *texto, long long *valor) {
    char *fin;
    const char *p = texto;
    if (*p == '+' || *p == '-') ++p;
    if (*p < '0' || *p > '9') return 0;
    while (*p >= '0' && *p <= '9') ++p;
    if (*p) return 0;
    errno = 0;
    long long n = strtoll(texto, &fin, 10);
    if (errno || *fin || n < -1000000 || n > 1000000) return 0;
    *valor = n;
    return 1;
}

int main(int argc, char **argv) {
    long long a, b;
    if (argc != 3 || !leer_entero(argv[1], &a) || !leer_entero(argv[2], &b)) {
        fputs("Uso: calculadora A B (enteros entre -1000000 y 1000000)\n", stderr);
        return 2;
    }
    printf("Suma: %lld\nResta: %lld\nMultiplicación: %lld\n", a+b, a-b, a*b);
    if (b == 0) puts("División: no definida");
    else printf("División: %.6g\n", (double)a / (double)b);
    return 0;
}
