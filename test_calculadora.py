import unittest
from calculadora import Calculadora

class TestCalculadora(unittest.TestCase):
    def setUp(self):
        self.calc = Calculadora()
    def test_somar(self):
        self.assertEqual(self.calc.somar(10, 5), 15)

    def test_subtrair(self):
        self.assertEqual(self.calc.subtrair(10, 5), 5)

    def test_multiplicar(self):
        self.assertEqual(self.calc.multiplicar(10, 5), 50)

    def test_dividir(self):
        self.assertEqual(self.calc.dividir(10, 2), 5)
        with self.assertRaises(ValueError):
            self.calc.dividir(10, 0)
    def test_avaliar_expressao_sucesso(self):
        self.assertEqual(self.calc.avaliar_expressao("2+3*5"), 17)
        self.assertEqual(self.calc.avaliar_expressao("10/2+5"), 10)
        self.assertEqual(self.calc.avaliar_expressao("5.5+4.5"), 10.0)

    def test_avaliar_expressao_operacoes_unarias(self):
        self.assertEqual(self.calc.avaliar_expressao("-2+3"), 1)
        self.assertEqual(self.calc.avaliar_expressao("-5-5"), -10)
        self.assertEqual(self.calc.avaliar_expressao("10*-2"), -20)
        self.assertEqual(self.calc.avaliar_expressao("+5+5"), 10) 

    def test_avaliar_expressao_erros(self):
        with self.assertRaises(ValueError):
            self.calc.avaliar_expressao("2+")
        with self.assertRaises(ValueError):
            self.calc.avaliar_expressao("10/0")

    def test_avaliar_expressao_nao_suportada(self):
        with self.assertRaises(ValueError):
            self.calc.avaliar_expressao("2**3")
        with self.assertRaises(ValueError):
            self.calc.avaliar_expressao("x")

if __name__ == '__main__':
    unittest.main()