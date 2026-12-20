import sqlite3
import unittest
from unittest.mock import Mock

from examples.consulta import consultar


class Consulta(unittest.TestCase):
    def test_argumentos(self):
        banco = Mock()
        consultar(banco, "D'Ávila")
        banco.execute.assert_called_once_with(
            "SELECT codigo FROM catalogo WHERE nome = ?", ("D'Ávila",)
        )

    def test_literais(self):
        banco = sqlite3.connect(":memory:")
        self.addCleanup(banco.close)
        banco.execute("CREATE TABLE catalogo (codigo INTEGER, nome TEXT)")
        nomes = ["Ana", "D'Ávila", "100%", "A_B", "ACB"]
        banco.executemany("INSERT INTO catalogo VALUES (?, ?)", enumerate(nomes))
        for codigo, nome in enumerate(nomes):
            with self.subTest(nome=nome):
                self.assertEqual(consultar(banco, nome), [(codigo,)])
        self.assertEqual(consultar(banco, "Ausente"), [])
