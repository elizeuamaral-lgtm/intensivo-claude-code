import unittest
from teste_funcionamento import soma, fatorial, fibonacci, inverter_string


class TestSoma(unittest.TestCase):
    def test_positivos(self):
        self.assertEqual(soma(3, 7), 10)

    def test_negativos(self):
        self.assertEqual(soma(-2, -3), -5)

    def test_zero(self):
        self.assertEqual(soma(0, 0), 0)


class TestFatorial(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(fatorial(0), 1)

    def test_positivo(self):
        self.assertEqual(fatorial(5), 120)

    def test_negativo_levanta_erro(self):
        with self.assertRaises(ValueError):
            fatorial(-1)


class TestFibonacci(unittest.TestCase):
    def test_vazio(self):
        self.assertEqual(fibonacci(0), [])

    def test_primeiro(self):
        self.assertEqual(fibonacci(1), [0])

    def test_sequencia(self):
        self.assertEqual(fibonacci(8), [0, 1, 1, 2, 3, 5, 8, 13])


class TestInverterString(unittest.TestCase):
    def test_simples(self):
        self.assertEqual(inverter_string("claude"), "edualc")

    def test_palindromo(self):
        self.assertEqual(inverter_string("radar"), "radar")

    def test_vazio(self):
        self.assertEqual(inverter_string(""), "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
