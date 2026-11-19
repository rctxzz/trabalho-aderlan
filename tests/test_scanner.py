import itertools
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from scanner import (
    DELTA_ID,
    DELTA_NUM,
    FINAIS_NUM,
    Diagnostico,
    Tipo,
    Token,
    analisar,
    classe,
)


RAIZ = Path(__file__).resolve().parents[1]


class TestScanner(unittest.TestCase):
    def assertTokens(self, texto, esperado):
        tokens = []
        for evento in analisar(texto):
            self.assertIsInstance(evento, Token)
            tokens.append((evento.tipo, evento.lexema))
        self.assertEqual(tokens, esperado)

    def test_entrada_vazia(self):
        self.assertTokens("", [])

    def test_apenas_espacamento(self):
        self.assertTokens("  \r\n\t\n \r ", [])

    def test_palavras_reservadas(self):
        reservadas = ["item", "entrada", "saida", "preco"]
        self.assertTokens(
            " ".join(reservadas),
            [(Tipo.PALAVRA_RESERVADA, palavra) for palavra in reservadas],
        )

    def test_identificadores_simples(self):
        self.assertTokens(
            "cadeira Mesa ITEM",
            [(Tipo.IDENTIFICADOR, lexema) for lexema in ("cadeira", "Mesa", "ITEM")],
        )

    def test_identificadores_com_underscore_e_digitos(self):
        self.assertTokens(
            "mesa_02 _produto estoque10 _",
            [(Tipo.IDENTIFICADOR, lexema) for lexema in ("mesa_02", "_produto", "estoque10", "_")],
        )

    def test_prefixo_de_reservada(self):
        self.assertTokens(
            "entrada_extra entrada12 precofinal",
            [(Tipo.IDENTIFICADOR, lexema) for lexema in ("entrada_extra", "entrada12", "precofinal")],
        )

    def test_inteiros(self):
        self.assertTokens(
            "0 12 250 007",
            [(Tipo.INTEIRO, lexema) for lexema in ("0", "12", "250", "007")],
        )

    def test_decimais(self):
        self.assertTokens(
            "12 12.50 10.5 399.90 0.75",
            [(Tipo.INTEIRO, "12")]
            + [(Tipo.DECIMAL, lexema) for lexema in ("12.50", "10.5", "399.90", "0.75")],
        )

    def test_operadores(self):
        self.assertTokens(
            "+-*/=", [(Tipo.OPERADOR_ARITMETICO, c) for c in "+-*/"] + [(Tipo.ATRIBUICAO, "=")],
        )

    def test_sinal_e_token_independente(self):
        self.assertTokens("-12", [(Tipo.OPERADOR_ARITMETICO, "-"), (Tipo.INTEIRO, "12")])

    def test_varios_comandos_sem_espacos(self):
        self.assertTokens(
            "item a=12;preco b=3.50;",
            [
                (Tipo.PALAVRA_RESERVADA, "item"), (Tipo.IDENTIFICADOR, "a"),
                (Tipo.ATRIBUICAO, "="), (Tipo.INTEIRO, "12"), (Tipo.DELIMITADOR, ";"),
                (Tipo.PALAVRA_RESERVADA, "preco"), (Tipo.IDENTIFICADOR, "b"),
                (Tipo.ATRIBUICAO, "="), (Tipo.DECIMAL, "3.50"), (Tipo.DELIMITADOR, ";"),
            ],
        )

    def test_posicoes_do_exemplo(self):
        self.assertEqual(
            list(analisar("entrada cadeira = 5;")),
            [
                Token(Tipo.PALAVRA_RESERVADA, "entrada", 1, 1),
                Token(Tipo.IDENTIFICADOR, "cadeira", 1, 9),
                Token(Tipo.ATRIBUICAO, "=", 1, 17),
                Token(Tipo.INTEIRO, "5", 1, 19),
                Token(Tipo.DELIMITADOR, ";", 1, 20),
            ],
        )

    def test_posicoes_em_varias_linhas(self):
        self.assertEqual(
            list(analisar("a\r\n\t 5\n\r;\r_")),
            [
                Token(Tipo.IDENTIFICADOR, "a", 1, 1),
                Token(Tipo.INTEIRO, "5", 2, 3),
                Token(Tipo.DELIMITADOR, ";", 4, 1),
                Token(Tipo.IDENTIFICADOR, "_", 5, 1),
            ],
        )

    def test_caracteres_invalidos_e_recuperacao(self):
        self.assertEqual(
            list(analisar("@ação ٢\u00a0a")),
            [
                Diagnostico("caractere inválido '@'", 1, 1),
                Token(Tipo.IDENTIFICADOR, "a", 1, 2),
                Diagnostico("caractere inválido 'ç'", 1, 3),
                Diagnostico("caractere inválido 'ã'", 1, 4),
                Token(Tipo.IDENTIFICADOR, "o", 1, 5),
                Diagnostico("caractere inválido '٢'", 1, 7),
                Diagnostico("caractere inválido '\\xa0'", 1, 8),
                Token(Tipo.IDENTIFICADOR, "a", 1, 9),
            ],
        )

    def test_ponto_ao_final_da_entrada(self):
        self.assertEqual(
            list(analisar("12.")),
            [Diagnostico("número decimal incompleto '12.': esperado dígito após o ponto", 1, 1)],
        )

    def test_decimal_incompleto_seguido_de_outros_tokens(self):
        self.assertEqual(
            list(analisar("12.;\n4.a")),
            [
                Diagnostico("número decimal incompleto '12.': esperado dígito após o ponto", 1, 1),
                Token(Tipo.DELIMITADOR, ";", 1, 4),
                Diagnostico("número decimal incompleto '4.': esperado dígito após o ponto", 2, 1),
                Token(Tipo.IDENTIFICADOR, "a", 2, 3),
            ],
        )

    def test_ponto_isolado_e_segundo_ponto(self):
        self.assertEqual(
            list(analisar(".5 12.50.7")),
            [
                Diagnostico("caractere inválido '.'", 1, 1),
                Token(Tipo.INTEIRO, "5", 1, 2),
                Token(Tipo.DECIMAL, "12.50", 1, 4),
                Diagnostico("caractere inválido '.'", 1, 9),
                Token(Tipo.INTEIRO, "7", 1, 10),
            ],
        )

    def test_tokens_validos_sem_formar_comando(self):
        self.assertTokens(
            "item = 12abc",
            [
                (Tipo.PALAVRA_RESERVADA, "item"), (Tipo.ATRIBUICAO, "="),
                (Tipo.INTEIRO, "12"), (Tipo.IDENTIFICADOR, "abc"),
            ],
        )

    def test_afds_comparados_com_expressoes_regulares(self):
        def estado_final(delta, estado, classes):
            for simbolo in classes:
                estado = delta[estado][simbolo]
            return estado

        identificador = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")
        inteiro = re.compile(r"[0-9]+")
        decimal = re.compile(r"[0-9]+\.[0-9]+")
        for tamanho in range(6):
            for caracteres in itertools.product("aZ_09.@é", repeat=tamanho):
                lexema = "".join(caracteres)
                classes = [classe(c) for c in lexema]
                aceita_id = estado_final(DELTA_ID, "s0", classes) == "s1"
                tipo_num = FINAIS_NUM.get(estado_final(DELTA_NUM, "q0", classes))
                self.assertEqual(aceita_id, bool(identificador.fullmatch(lexema)), lexema)
                self.assertEqual(tipo_num == Tipo.INTEIRO, bool(inteiro.fullmatch(lexema)), lexema)
                self.assertEqual(tipo_num == Tipo.DECIMAL, bool(decimal.fullmatch(lexema)), lexema)


class TestTerminal(unittest.TestCase):
    @staticmethod
    def executar(arquivo):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(RAIZ / "scanner.py"), str(arquivo)],
            cwd=RAIZ,
            capture_output=True,
            encoding="utf-8",
            timeout=10,
            check=False,
        )

    def test_arquivo_vazio_e_arquivo_de_espacos(self):
        with tempfile.TemporaryDirectory() as diretorio:
            arquivo = Path(diretorio) / "sem_tokens.lote"
            for conteudo in (b"", b" \t\r\n   "):
                with self.subTest(conteudo=conteudo):
                    arquivo.write_bytes(conteudo)
                    resultado = self.executar(arquivo)
                    self.assertEqual((resultado.returncode, resultado.stdout, resultado.stderr), (0, "", ""))

    def test_exemplo_valido(self):
        resultado = self.executar(RAIZ / "exemplos" / "valido.lote")
        linhas = resultado.stdout.splitlines()
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stderr, "")
        self.assertEqual(len(linhas), 27)
        self.assertIn("DECIMAL             | 399.90 | linha 4 | coluna 17", linhas)
        self.assertTrue(linhas[-1].endswith("| ; | linha 5 | coluna 21"))

    def test_exemplo_invalido(self):
        resultado = self.executar(RAIZ / "exemplos" / "invalido.lote")
        diagnosticos = resultado.stderr.splitlines()
        self.assertEqual(resultado.returncode, 1)
        self.assertEqual(len(diagnosticos), 2)
        self.assertIn("decimal incompleto '12.'", diagnosticos[0])
        self.assertTrue(diagnosticos[0].endswith("linha 1 | coluna 16"))
        self.assertIn("inválido '@'", diagnosticos[1])
        self.assertTrue(diagnosticos[1].endswith("linha 2 | coluna 16"))
        self.assertIn("| 5 | linha 2 | coluna 17", resultado.stdout)
        self.assertNotIn("| 12 |", resultado.stdout)

    def test_extensao_incorreta(self):
        resultado = self.executar("programa.txt")
        self.assertEqual(resultado.returncode, 2)
        self.assertIn("extensão .lote", resultado.stderr)

    def test_arquivo_inexistente_ou_utf8_invalido(self):
        with tempfile.TemporaryDirectory() as diretorio:
            arquivo = Path(diretorio) / "entrada.lote"
            resultado = self.executar(arquivo)
            self.assertEqual(resultado.returncode, 2)
            self.assertIn("falha de leitura", resultado.stderr)
            arquivo.write_bytes(b"\xff")
            resultado = self.executar(arquivo)
            self.assertEqual(resultado.returncode, 2)
            self.assertIn("UTF-8", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
