import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading
from converter_pdf import ConversorPDF, converter_em_lote


class ConversorPDFGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor de PDF para Imagem")
        self.root.geometry("700x600")
        self.root.resizable(False, False)
        
        # Variáveis
        self.arquivo_selecionado = tk.StringVar()
        self.pasta_saida = tk.StringVar()
        self.formatos_selecionados = tk.BooleanVar(value=True)
        self.formato_png = tk.BooleanVar(value=True)
        self.formato_jpg = tk.BooleanVar(value=True)
        self.dpi_var = tk.IntVar(value=200)
        
        self.criar_widgets()
    
    def criar_widgets(self):
        """Cria os widgets da interface"""
        
        # Frame para seleção de arquivo
        frame_arquivo = ttk.LabelFrame(self.root, text="Arquivo PDF", padding=10)
        frame_arquivo.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(frame_arquivo, text="Selecionar PDF", command=self.selecionar_arquivo).pack(side="left", padx=5)
        ttk.Label(frame_arquivo, textvariable=self.arquivo_selecionado, foreground="blue").pack(side="left", fill="x", expand=True)
        
        # Frame para opções de conversão
        frame_opcoes = ttk.LabelFrame(self.root, text="Opções de Conversão", padding=10)
        frame_opcoes.pack(fill="x", padx=10, pady=10)
        
        # Formatos
        ttk.Label(frame_opcoes, text="Formatos de Saída:").pack(anchor="w", pady=(0, 5))
        ttk.Checkbutton(frame_opcoes, text="PNG", variable=self.formato_png).pack(anchor="w", padx=20)
        ttk.Checkbutton(frame_opcoes, text="JPG", variable=self.formato_jpg).pack(anchor="w", padx=20)
        
        # DPI
        frame_dpi = ttk.Frame(frame_opcoes)
        frame_dpi.pack(fill="x", pady=10)
        ttk.Label(frame_dpi, text="Resolução (DPI):").pack(side="left", padx=(0, 10))
        ttk.Spinbox(frame_dpi, from_=100, to=600, textvariable=self.dpi_var, width=10).pack(side="left")
        
        # Frame para pasta de saída
        frame_saida = ttk.LabelFrame(self.root, text="Pasta de Saída", padding=10)
        frame_saida.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(frame_saida, text="Selecionar Pasta", command=self.selecionar_pasta).pack(side="left", padx=5)
        ttk.Label(frame_saida, textvariable=self.pasta_saida, foreground="green").pack(side="left", fill="x", expand=True)
        
        # Frame para buttons de ação
        frame_botoes = ttk.Frame(self.root)
        frame_botoes.pack(fill="x", padx=10, pady=20)
        
        ttk.Button(frame_botoes, text="Converter", command=self.converter, width=20).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Abrir Pasta de Saída", command=self.abrir_pasta).pack(side="left", padx=5)
        
        # Area de status
        frame_status = ttk.LabelFrame(self.root, text="Status", padding=10)
        frame_status.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.text_status = tk.Text(frame_status, height=15, width=80, state="disabled")
        self.text_status.pack(fill="both", expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_status, orient="vertical", command=self.text_status.yview)
        self.text_status["yscrollcommand"] = scrollbar.set
        scrollbar.pack(side="right", fill="y")
    
    def selecionar_arquivo(self):
        """Abre diálogo para selecionar arquivo PDF"""
        arquivo = filedialog.askopenfilename(
            title="Selecione um arquivo PDF",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if arquivo:
            self.arquivo_selecionado.set(arquivo)
            self.log(f"Arquivo selecionado: {arquivo}")
    
    def selecionar_pasta(self):
        """Abre diálogo para selecionar pasta de saída"""
        pasta = filedialog.askdirectory(title="Selecione a pasta de saída")
        if pasta:
            self.pasta_saida.set(pasta)
            self.log(f"Pasta de saída: {pasta}")
    
    def log(self, mensagem):
        """Adiciona mensagem ao log"""
        self.text_status.config(state="normal")
        self.text_status.insert("end", mensagem + "\n")
        self.text_status.see("end")
        self.text_status.config(state="disabled")
        self.root.update()
    
    def converter(self):
        """Inicia a conversão em thread separada"""
        if not self.arquivo_selecionado.get():
            messagebox.showerror("Erro", "Selecione um arquivo PDF")
            return
        
        if not self.formato_png.get() and not self.formato_jpg.get():
            messagebox.showerror("Erro", "Selecione pelo menos um formato de saída")
            return
        
        # Limpar log
        self.text_status.config(state="normal")
        self.text_status.delete("1.0", "end")
        self.text_status.config(state="disabled")
        
        # Executar em thread para não travar a interface
        thread = threading.Thread(target=self._converter_thread)
        thread.daemon = True
        thread.start()
    
    def _converter_thread(self):
        """Thread de conversão"""
        try:
            arquivo = self.arquivo_selecionado.get()
            pasta_saida = self.pasta_saida.get() if self.pasta_saida.get() else None
            dpi = self.dpi_var.get()
            
            # Preparar formatos
            formatos = []
            if self.formato_png.get():
                formatos.append('png')
            if self.formato_jpg.get():
                formatos.append('jpg')
            
            self.log(f"Iniciando conversão...")
            self.log(f"Arquivo: {arquivo}")
            self.log(f"DPI: {dpi}")
            self.log(f"Formatos: {', '.join(formatos)}\n")
            
            conversor = ConversorPDF(dpi=dpi)
            resultado = conversor.converter(arquivo, pasta_saida, formatos)
            
            if resultado['sucesso']:
                self.log(f"✓ Conversão concluída com sucesso!")
                self.log(f"Total de páginas: {resultado['total_paginas']}")
                self.log(f"Arquivos criados: {len(resultado['arquivos_criados'])}")
                self.log(f"Pasta de saída: {resultado['pasta_saida']}")
                messagebox.showinfo("Sucesso", "Conversão concluída com sucesso!")
            else:
                self.log(f"✗ Erro: {resultado['erro']}")
                messagebox.showerror("Erro", f"Falha na conversão:\n{resultado['erro']}")
        
        except Exception as e:
            self.log(f"✗ Erro inesperado: {str(e)}")
            messagebox.showerror("Erro", f"Erro: {str(e)}")
    
    def abrir_pasta(self):
        """Abre a pasta de saída no explorador"""
        pasta = self.pasta_saida.get()
        if not pasta:
            
            if self.arquivo_selecionado.get():
                pasta = str(Path(self.arquivo_selecionado.get()).parent / f"{Path(self.arquivo_selecionado.get()).stem}_imagens")
            else:
                messagebox.showwarning("Aviso", "Selecione um arquivo primeiro")
                return
        
        if Path(pasta).exists():
            import os
            import platform
            
            if platform.system() == 'Windows':
                os.startfile(pasta)
            elif platform.system() == 'Darwin':  
                os.system(f'open "{pasta}"')
            else:  
                os.system(f'xdg-open "{pasta}"')
        else:
            messagebox.showwarning("Aviso", "Pasta não encontrada")


if __name__ == '__main__':
    root = tk.Tk()
    app = ConversorPDFGUI(root)
    root.mainloop()
