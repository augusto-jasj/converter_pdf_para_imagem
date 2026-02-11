
import os
from pathlib import Path
from PIL import Image
import fitz  # PyMuPDF


class ConversorPDF:
    def __init__(self, dpi=200):
        """
        Inicializa o conversor
        
        Args:
            dpi: Resolução das imagens (padrão: 200 DPI)
        """
        self.dpi = dpi
        
    def converter(self, caminho_pdf, pasta_saida=None, formatos=['png', 'jpg']):
        """
        Converte um PDF em imagens
        
        Args:
            caminho_pdf: Caminho do arquivo PDF
            pasta_saida: Pasta para salvar imagens (cria automaticamente se não existir)
            formatos: Lista de formatos ['png', 'jpg', 'ambos']
        
        Returns:
            dict com status da conversão
        """
        try:
            # Validar arquivo PDF
            caminho_pdf = Path(caminho_pdf)
            if not caminho_pdf.exists():
                return {'sucesso': False, 'erro': f'Arquivo não encontrado: {caminho_pdf}'}
            
            if caminho_pdf.suffix.lower() != '.pdf':
                return {'sucesso': False, 'erro': 'O arquivo deve ser um PDF'}
            
            # Criar pasta de saída
            if pasta_saida is None:
                pasta_saida = caminho_pdf.parent / f"{caminho_pdf.stem}_imagens"
            else:
                pasta_saida = Path(pasta_saida)
            
            pasta_saida.mkdir(parents=True, exist_ok=True)
            
            # Converter PDF em imagens usando PyMuPDF
            print(f"Convertendo: {caminho_pdf.name}...")
            
            # Abrir o PDF
            pdf_document = fitz.open(str(caminho_pdf))
            
            if len(pdf_document) == 0:
                return {'sucesso': False, 'erro': 'PDF vazio ou inválido'}
            
            total_paginas = len(pdf_document)
            
            # Calcular zoom baseado no DPI desejado
            # DPI padrão é 72, então fazemos (dpi / 72)
            zoom = self.dpi / 72.0
            
            # Salvar imagens
            nome_base = caminho_pdf.stem
            arquivos_criados = []
            
            for i, pagina in enumerate(pdf_document, 1):
                numero_pagina = f"{i:03d}"
                
                # Renderizar página como imagem
                pix = pagina.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
                imagem = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                
                if 'png' in formatos or formatos == ['png', 'jpg']:
                    caminho_png = pasta_saida / f"{nome_base}_pagina_{numero_pagina}.png"
                    imagem.save(str(caminho_png), 'PNG')
                    arquivos_criados.append(str(caminho_png))
                    print(f"  ✓ Salvo: {caminho_png.name}")
                
                if 'jpg' in formatos or formatos == ['png', 'jpg']:
                    caminho_jpg = pasta_saida / f"{nome_base}_pagina_{numero_pagina}.jpg"
                    imagem.save(str(caminho_jpg), 'JPEG', quality=95)
                    arquivos_criados.append(str(caminho_jpg))
                    print(f"  ✓ Salvo: {caminho_jpg.name}")
            
            pdf_document.close()
            
            return {
                'sucesso': True,
                'pdf': str(caminho_pdf),
                'pasta_saida': str(pasta_saida),
                'total_paginas': total_paginas,
                'arquivos_criados': arquivos_criados
            }
        
        except Exception as e:
            return {'sucesso': False, 'erro': str(e)}


def converter_em_lote(pasta_pdf, pasta_saida_base=None, dpi=200, formatos=['png', 'jpg']):
    """
    Converte múltiplos PDFs em uma pasta
    
    Args:
        pasta_pdf: Pasta contendo os PDFs
        pasta_saida_base: Pasta base para salvar as imagens
        dpi: Resolução das imagens
        formatos: Formatos de saída
        
    Returns:
        Lista de resultados
    """
    pasta_pdf = Path(pasta_pdf)
    resultados = []
    
    if not pasta_pdf.is_dir():
        print(f"Pasta não encontrada: {pasta_pdf}")
        return resultados
    
    conversor = ConversorPDF(dpi)
    
    # Encontrar todos os PDFs
    pdfs = list(pasta_pdf.glob('*.pdf'))
    
    if not pdfs:
        print(f"Nenhum arquivo PDF encontrado em: {pasta_pdf}")
        return resultados
    
    print(f"\nEncontrados {len(pdfs)} arquivo(s) PDF\n")
    
    for pdf in pdfs:
        pasta_saida = None
        if pasta_saida_base:
            pasta_saida = Path(pasta_saida_base) / pdf.stem
        
        resultado = conversor.converter(pdf, pasta_saida, formatos)
        resultados.append(resultado)
        
        if resultado['sucesso']:
            print(f"✓ {pdf.name} convertido com sucesso\n")
        else:
            print(f"✗ Erro ao processar {pdf.name}: {resultado['erro']}\n")
    
    return resultados


if __name__ == '__main__':
    
    print("=== Conversor de PDF para Imagem ===\n")
    
   
    
    print("Use a CLI ou a interface gráfica para converter arquivos.")
