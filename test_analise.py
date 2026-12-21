import unittest
import csv
from analisar import BASE, analisar


class Testes(unittest.TestCase):
    def setUp(self):
        with (BASE/'eventos.csv').open(encoding='utf8') as f:
            self.dados = list(csv.DictReader(f))
        self.grupo = self.dados[2:6]

    def test_amostra(self):
        self.assertEqual([a[3] for a in analisar(self.dados)],
                         ['03, 04, 05','03, 04, 05, 06','07, 08, 09','10, 11, 12'])

    def test_ordem(self):
        self.assertEqual(analisar(self.dados[::-1]), analisar(self.dados))

    def test_limite_inclusivo(self):
        self.grupo[2]['hora']='08:15:00'
        self.assertEqual(len(analisar(self.grupo[:3])),1)

    def test_expiracao(self):
        self.grupo[2]['hora']='08:15:01'
        self.assertFalse(analisar(self.grupo[:3]))

    def test_separa_origens(self):
        self.grupo[1]['origem']='P9'
        self.assertFalse(analisar(self.grupo))

    def test_sucesso_outra_conta(self):
        self.grupo[3]['conta']='C8'
        self.assertEqual(len(analisar(self.grupo)),1)

    def test_duplicata(self):
        with self.assertRaises(ValueError):
            analisar(self.grupo*2)
