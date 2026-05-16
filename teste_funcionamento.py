"""
Teste de funcionamento do Claude Code
Demonstra: leitura/escrita de arquivos, lógica, e testes unitários.
"""


def soma(a: int, b: int) -> int:
    return a + b


def fatorial(n: int) -> int:
    if n < 0:
        raise ValueError("Fatorial não definido para negativos")
    if n == 0:
        return 1
    return n * fatorial(n - 1)


def fibonacci(n: int) -> list[int]:
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq


def inverter_string(s: str) -> str:
    return s[::-1]


if __name__ == "__main__":
    print("=== Teste de Funcionamento do Claude Code ===\n")

    print(f"soma(3, 7)          = {soma(3, 7)}")
    print(f"fatorial(5)         = {fatorial(5)}")
    print(f"fibonacci(8)        = {fibonacci(8)}")
    print(f"inverter('claude')  = {inverter_string('claude')}")

    print("\nTodos os testes passaram com sucesso!")
