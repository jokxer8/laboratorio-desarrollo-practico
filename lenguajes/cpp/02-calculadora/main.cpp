#include <charconv>
#include <iostream>
#include <string_view>
#include <system_error>

bool leer_entero(std::string_view texto, long long& valor) {
    if (!texto.empty() && texto.front() == '+') {
        texto.remove_prefix(1);
        if (texto.empty() || texto.front() < '0' || texto.front() > '9') return false;
    }
    if (texto.empty()) return false;
    const auto fin = texto.data() + texto.size();
    const auto resultado = std::from_chars(texto.data(), fin, valor);
    return resultado.ec == std::errc{} && resultado.ptr == fin
        && valor >= -1000000 && valor <= 1000000;
}

int main(int argc, char** argv) {
    long long a, b;
    if (argc != 3 || !leer_entero(argv[1], a) || !leer_entero(argv[2], b)) {
        std::cerr << "Uso: calculadora A B (enteros entre -1000000 y 1000000)\n";
        return 2;
    }
    std::cout << "Suma: " << a+b << "\nResta: " << a-b
              << "\nMultiplicación: " << a*b << '\n';
    if (b == 0) std::cout << "División: no definida\n";
    else std::cout << "División: " << static_cast<double>(a) / b << '\n';
}
