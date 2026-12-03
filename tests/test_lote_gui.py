import unittest

import scanner


class TestAplicacao(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import tkinter as tk
            from tkinter import ttk
        except ImportError as erro:
            raise unittest.SkipTest("Tkinter não está instalado.") from erro

        from lote_gui import Aplicacao

        try:
            cls.janela = tk.Tk()
        except tk.TclError as erro:
            raise unittest.SkipTest(f"Não foi possível abrir uma janela Tk: {erro}") from erro
        cls.addClassCleanup(cls.janela.destroy)
        cls.janela.withdraw()
        cls.app = Aplicacao(cls.janela)
        cls.tipo_botao = ttk.Button

    def setUp(self):
        self.app.limpar()

    def clicar(self, texto):
        def botoes(widget):
            for filho in widget.winfo_children():
                if isinstance(filho, self.tipo_botao):
                    yield filho
                yield from botoes(filho)

        botao, = (b for b in botoes(self.janela) if b.cget("text") == texto)
        botao.invoke()
        self.janela.update()

    def verificar_resultado(self, texto):
        tokens, diagnosticos = [], []
        for evento in scanner.analisar(texto):
            if isinstance(evento, scanner.Token):
                tokens.append((evento.tipo.value, evento.lexema, str(evento.linha), str(evento.coluna)))
            else:
                diagnosticos.append((evento.mensagem, str(evento.linha), str(evento.coluna)))

        def linhas(tabela):
            return [tuple(str(v) for v in tabela.item(iid, "values")) for iid in tabela.get_children()]

        self.assertEqual(linhas(self.app.tokens), tokens)
        self.assertEqual(linhas(self.app.diagnosticos), diagnosticos)
        contagem = self.app.contagem.cget("text").split("   ·   ")
        self.assertEqual([int(parte.split()[0]) for parte in contagem], [len(tokens), len(diagnosticos)])

    def test_entrada_livre_multilinha_e_recuperacao(self):
        codigo = "entrada cadeira = 5;\npreco mesa = 799.90;\npreco cadeira = 12.;\nentrada cadeira = @;"
        self.app.editor.insert("1.0", codigo)
        self.clicar("Analisar")
        self.verificar_resultado(codigo)

    def test_botoes_dos_quatro_exemplos(self):
        casos = {
            "Carregar exemplo válido": "item cadeira = 12;",
            "Carregar exemplo inválido": "entrada cadeira = @;",
            "Decimal incompleto": "preco cadeira = 12.;",
            "Identificador entrada12": "entrada12 = 5;",
        }
        for botao, inicio in casos.items():
            with self.subTest(botao=botao):
                self.clicar(botao)
                codigo = self.app.editor.get("1.0", "end-1c")
                self.assertTrue(codigo.startswith(inicio))
                self.verificar_resultado("")
                self.clicar("Analisar")
                self.verificar_resultado(codigo)

    def test_limpar_editar_e_reanalisar(self):
        self.clicar("Analisar")
        self.verificar_resultado("")
        self.app.editor.insert("1.0", "entrada12 = 5;")
        self.clicar("Analisar")
        self.verificar_resultado("entrada12 = 5;")
        self.app.editor.replace("1.0", "end-1c", "\u00a0")
        self.janela.update()
        self.verificar_resultado("")
        self.clicar("Analisar")
        self.verificar_resultado("\u00a0")
        self.clicar("Limpar")
        self.assertEqual(self.app.editor.get("1.0", "end-1c"), "")
        self.verificar_resultado("")


if __name__ == "__main__":
    unittest.main()
