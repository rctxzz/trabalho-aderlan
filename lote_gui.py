"""Janela de demonstração do scanner LOTE."""

from pathlib import Path
import tkinter as tk
from tkinter import font, messagebox, ttk

import scanner


FUNDO = "#F4F6F9"
BRANCO = "#FFFFFF"
MARINHO = "#17243B"
AZUL = "#315D86"
CINZA = "#48586A"
BORDA = "#D8E1EB"
VERDE = "#2B625B"
VERMELHO = "#8C392F"
EXEMPLO_VALIDO = Path(__file__).with_name("exemplos") / "valido.lote"


class Aplicacao:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        raiz.title("LOTE — Analisador Léxico")
        raiz.configure(background=FUNDO)
        raiz.geometry(
            f"{min(1120, raiz.winfo_screenwidth() - 32)}x"
            f"{min(710, raiz.winfo_screenheight() - 95)}"
        )
        raiz.columnconfigure(0, weight=1)
        raiz.rowconfigure(1, weight=1)

        for nome in ("TkDefaultFont", "TkTextFont"):
            font.nametofont(nome).configure(family="Segoe UI", size=10)
        estilo = ttk.Style(raiz)
        estilo.theme_use("clam")
        estilo.configure("TFrame", background=FUNDO)
        estilo.configure("TButton", padding=(10, 6), foreground=MARINHO, background=BRANCO,
                         bordercolor=BORDA, lightcolor=BRANCO, darkcolor=BRANCO)
        estilo.map("TButton", background=[("pressed", BORDA), ("active", "#E8F1F8")])
        estilo.configure("Analisar.TButton", background=AZUL, foreground=BRANCO)
        estilo.map("Analisar.TButton", background=[("pressed", MARINHO), ("active", "#234A70")])
        estilo.configure("TScrollbar", background="#E6EDF4", troughcolor=FUNDO,
                         bordercolor=BORDA, lightcolor="#E6EDF4", darkcolor="#E6EDF4", arrowcolor=CINZA)
        estilo.configure("Treeview", background=BRANCO, fieldbackground=BRANCO,
                         foreground=MARINHO, bordercolor=BORDA,
                         rowheight=font.nametofont("TkDefaultFont").metrics("linespace") + 8)
        estilo.configure("Treeview.Heading", background="#E8F1F8", foreground=MARINHO,
                         bordercolor=BORDA, lightcolor="#E8F1F8", darkcolor="#E8F1F8",
                         font=("Segoe UI", 10, "bold"), padding=(5, 4))
        estilo.map("Treeview", background=[("selected", AZUL)], foreground=[("selected", BRANCO)])

        cabecalho = tk.Frame(raiz, background=MARINHO, padx=20, pady=12)
        cabecalho.grid(row=0, column=0, sticky="ew")
        tk.Label(cabecalho, text="LOTE — Analisador Léxico", bg=MARINHO, fg=BRANCO,
                 font=("Segoe UI", 20, "bold")).pack(anchor="w")
        tk.Label(cabecalho, text="Mini-Linguagem de Controle de Estoque",
                 bg=MARINHO, fg="#D9E7F3").pack(anchor="w")

        corpo = ttk.Frame(raiz, padding=(16, 12))
        corpo.grid(row=1, column=0, sticky="nsew")
        corpo.rowconfigure(0, weight=1)
        corpo.columnconfigure(0, weight=2, minsize=306)
        corpo.columnconfigure(1, weight=3, minsize=410)
        entrada = ttk.Frame(corpo)
        entrada.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        entrada.columnconfigure(0, weight=1)
        entrada.rowconfigure(1, weight=1)
        self.titulo(entrada, "Código de entrada").grid(row=0, column=0, sticky="w", pady=(0, 6))

        painel_editor = ttk.Frame(entrada)
        painel_editor.grid(row=1, column=0, sticky="nsew")
        self.editor = tk.Text(painel_editor, wrap="none", undo=True, width=1, height=1,
                              font=("Consolas", 12), padx=10, pady=9, bg=BRANCO, fg=MARINHO,
                              insertbackground=MARINHO, relief="flat", highlightthickness=1,
                              highlightbackground=BORDA, highlightcolor=AZUL)
        self.com_rolagem(painel_editor, self.editor)

        acoes = ttk.Frame(entrada)
        acoes.grid(row=2, column=0, sticky="ew", pady=(8, 10))
        ttk.Button(acoes, text="Analisar", command=self.analisar, style="Analisar.TButton").pack(
            side="left", padx=(0, 8)
        )
        ttk.Button(acoes, text="Limpar", command=self.limpar).pack(side="left")

        exemplos = ttk.Frame(entrada)
        exemplos.grid(row=3, column=0, sticky="ew")
        exemplos.columnconfigure((0, 1), weight=1, uniform="exemplos")
        self.titulo(exemplos, "Exemplos").grid(row=0, column=0, columnspan=2, sticky="w")
        ttk.Button(exemplos, text="Carregar exemplo válido", command=self.carregar_valido).grid(
            row=1, column=0, sticky="ew", padx=(0, 4), pady=(5, 4)
        )
        ttk.Button(exemplos, text="Carregar exemplo inválido",
                   command=lambda: self.carregar("entrada cadeira = @;")).grid(
            row=1, column=1, sticky="ew", padx=(4, 0), pady=(5, 4)
        )
        ttk.Button(exemplos, text="Decimal incompleto",
                   command=lambda: self.carregar("preco cadeira = 12.;")).grid(
            row=2, column=0, sticky="ew", padx=(0, 4)
        )
        ttk.Button(exemplos, text="Identificador entrada12",
                   command=lambda: self.carregar("entrada12 = 5;")).grid(
            row=2, column=1, sticky="ew", padx=(4, 0)
        )

        resultado = ttk.Frame(corpo)
        resultado.grid(row=0, column=1, sticky="nsew")
        resultado.columnconfigure(0, weight=1)
        resultado.rowconfigure(2, weight=2)
        resultado.rowconfigure(4, weight=1)
        resumo = tk.Frame(resultado, bg="#E8F1F8", padx=10, pady=7)
        resumo.grid(row=0, column=0, sticky="ew")
        self.contagem = tk.Label(resumo, bg="#E8F1F8", fg=MARINHO, font=("Segoe UI", 11, "bold"))
        self.contagem.pack(anchor="w")
        self.estado = tk.Label(resumo, bg="#E8F1F8", fg=CINZA)
        self.estado.pack(anchor="w")

        posicoes = (("Linha", 58, False), ("Coluna", 62, False))
        self.titulo(resultado, "Tokens").grid(row=1, column=0, sticky="w", pady=(10, 5))
        self.tokens = self.tabela(resultado, 2, (("Categoria", 172, True), ("Lexema", 112, True)) + posicoes)
        self.titulo(resultado, "Diagnósticos", VERMELHO).grid(row=3, column=0, sticky="w", pady=(10, 5))
        self.diagnosticos = self.tabela(resultado, 4, (("Mensagem", 408, True),) + posicoes)
        self.diagnosticos.tag_configure("erro", foreground=VERMELHO)

        largura_botao = max(w.winfo_reqwidth() for w in exemplos.winfo_children()
                            if isinstance(w, ttk.Button))
        largura_entrada = 2 * (largura_botao + 8) + 14
        corpo.columnconfigure(0, minsize=largura_entrada)
        raiz.minsize(largura_entrada + 410 + 32, 465)

        self.reiniciar_resultado("Digite ou cole código e clique em Analisar.")
        self.editor.bind("<<Modified>>", self.entrada_alterada)
        raiz.bind("<Control-Return>", self.atalho_analisar)
        self.editor.focus_set()

    @staticmethod
    def titulo(pai, texto, cor=MARINHO):
        return tk.Label(pai, text=texto, bg=FUNDO, fg=cor, font=("Segoe UI", 11, "bold"))

    @staticmethod
    def com_rolagem(painel, widget):
        painel.columnconfigure(0, weight=1)
        painel.rowconfigure(0, weight=1)
        vertical = ttk.Scrollbar(painel, orient="vertical", command=widget.yview)
        horizontal = ttk.Scrollbar(painel, orient="horizontal", command=widget.xview)
        widget.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
        widget.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")

    def tabela(self, pai, linha, colunas):
        painel = ttk.Frame(pai)
        painel.grid(row=linha, column=0, sticky="nsew")
        nomes = tuple(nome for nome, _, _ in colunas)
        tabela = ttk.Treeview(painel, columns=nomes, show="headings", height=2, selectmode="browse")
        for nome, largura, flexivel in colunas:
            alinhamento = "w" if flexivel else "center"
            tabela.heading(nome, text=nome, anchor=alinhamento)
            minimo = {"Categoria": 151, "Lexema": 82, "Mensagem": 172}.get(nome, largura)
            tabela.column(nome, width=largura, minwidth=minimo, stretch=flexivel, anchor=alinhamento)
        tabela.tag_configure("alternada", background=FUNDO)
        self.com_rolagem(painel, tabela)
        return tabela

    def reiniciar_resultado(self, mensagem):
        for tabela in (self.tokens, self.diagnosticos):
            tabela.delete(*tabela.get_children())
        self.contagem.configure(text="0 tokens   ·   0 diagnósticos")
        self.estado.configure(text=mensagem, foreground=CINZA)
        self.resultado_exibido = False

    def entrada_alterada(self, _evento):
        if self.editor.edit_modified():
            self.editor.edit_modified(False)
            if self.resultado_exibido:
                self.reiniciar_resultado("Entrada alterada. Clique em Analisar.")

    def carregar(self, texto):
        self.editor.replace("1.0", "end-1c", texto)
        self.editor.edit_reset()
        self.editor.edit_modified(False)
        self.reiniciar_resultado("Exemplo carregado. Clique em Analisar.")
        self.editor.mark_set("insert", "1.0")
        self.editor.focus_set()

    def carregar_valido(self):
        try:
            self.carregar(EXEMPLO_VALIDO.read_text(encoding="utf-8").rstrip("\r\n"))
        except (OSError, UnicodeError):
            messagebox.showerror("LOTE", "Não foi possível ler exemplos/valido.lote.", parent=self.raiz)

    def limpar(self):
        self.carregar("")
        self.estado.configure(text="Digite ou cole código e clique em Analisar.")

    def atalho_analisar(self, _evento):
        self.analisar()
        return "break"

    def analisar(self):
        self.editor.edit_modified(False)
        self.reiniciar_resultado("Nenhum token na entrada.")
        tokens = erros = 0
        for item in scanner.analisar(self.editor.get("1.0", "end-1c")):
            if isinstance(item, scanner.Token):
                tags = ("alternada",) if tokens % 2 else ()
                self.tokens.insert("", "end",
                                   values=(item.tipo.value, item.lexema, item.linha, item.coluna),
                                   tags=tags)
                tokens += 1
            else:
                self.diagnosticos.insert("", "end", values=(item.mensagem, item.linha, item.coluna),
                                         tags=("erro",))
                erros += 1
        unidade_token = "token" if tokens == 1 else "tokens"
        unidade_erro = "diagnóstico" if erros == 1 else "diagnósticos"
        self.contagem.configure(text=f"{tokens} {unidade_token}   ·   {erros} {unidade_erro}")
        if erros:
            self.estado.configure(text="Análise concluída com erros léxicos.", foreground=VERMELHO)
        elif tokens:
            self.estado.configure(text="Análise concluída sem erros léxicos.", foreground=VERDE)
        self.resultado_exibido = True


if __name__ == "__main__":
    janela = tk.Tk()
    Aplicacao(janela)
    janela.mainloop()
