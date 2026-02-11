

from converter_pdf import ConversorPDF, converter_em_lote
from pathlib import Path


def exemplo_basico():
    """Converte um PDF com as configurações padrão"""
    print("Exemplo 1: Conversão Básica\n")
    
    conversor = ConversorPDF(dpi=200)
    resultado = conversor.converter('documento.pdf')
    
    if resultado['sucesso']:
        print(f"✓ Total de imagens: {len(resultado['arquivos_criados'])}")
        print(f"Pasta: {resultado['pasta_saida']}")
    else:
        print(f"Erro: {resultado['erro']}")




def exemplo_personalizado():
    """Converte com DPI alto e apenas PNG"""
    print("\nExemplo 2: Conversão Personalizada\n")
    
    conversor = ConversorPDF(dpi=300)  # Alta resolução
    resultado = conversor.converter(
        'documento.pdf',
        pasta_saida='./imagens_hd',
        formatos=['png']  # Apenas PNG
    )
    
    if resultado['sucesso']:
        print(f"✓ Imagens salvas em: {resultado['pasta_saida']}")




def exemplo_lote():
    """Converte todos os PDFs de uma pasta"""
    print("\nExemplo 3: Conversão em Lote\n")
    
    resultados = converter_em_lote(
        pasta_pdf='./meus_pdfs',
        pasta_saida_base='./imagens',
        dpi=200,
        formatos=['png', 'jpg']
    )
    
    sucessos = sum(1 for r in resultados if r['sucesso'])
    print(f"\n✓ {sucessos}/{len(resultados)} arquivos convertidos com sucesso")




def exemplo_verificacao():
    """Converte e verifica o resultado"""
    print("\nExemplo 4: Com Verificação Detalhada\n")
    
    conversor = ConversorPDF(dpi=200)
    resultado = conversor.converter('documento.pdf')
    
    if resultado['sucesso']:
        print(f"Arquivo original: {resultado['pdf']}")
        print(f"Páginas convertidas: {resultado['total_paginas']}")
        print(f"Total de imagens: {len(resultado['arquivos_criados'])}")
        print(f"Pasta de saída: {resultado['pasta_saida']}")
        print("\nArquivos criados:")
        for arquivo in resultado['arquivos_criados']:
            tamanho = Path(arquivo).stat().st_size / 1024  # KB
            print(f"  - {Path(arquivo).name} ({tamanho:.1f} KB)")
    else:
        print(f"Erro: {resultado['erro']}")


def exemplo_multiplos():
    """Converte múltiplos PDFs com configurações diferentes"""
    print("\nExemplo 5: Múltiplos PDFs com Configurações Diferentes\n")
    
    pdfs = ['documento1.pdf', 'documento2.pdf', 'documento3.pdf']
    
    for pdf in pdfs:
        print(f"Convertendo {pdf}...")
        conversor = ConversorPDF(dpi=200)
        resultado = conversor.converter(pdf)
        
        if resultado['sucesso']:
            print(f"  ✓ {resultado['total_paginas']} páginas convertidas\n")
        else:
            print(f"  ✗ Erro: {resultado['erro']}\n")



def exemplo_tratamento_erros():
    """Demonstra como tratar erros"""
    print("\nExemplo 6: Tratamento de Erros\n")
    
    conversor = ConversorPDF(dpi=200)
    
    arquivos = [
        'existe.pdf',
        'nao_existe.pdf',
        'corrupto.pdf'
    ]
    
    for arquivo in arquivos:
        resultado = conversor.converter(arquivo)
        
        if not resultado['sucesso']:
            print(f"❌ {arquivo}: {resultado['erro']}")
        else:
            print(f"✓ {arquivo}: {resultado['total_paginas']} páginas")



def exemplo_diferentes_dpis():
    """Compara conversão com diferentes resoluções"""
    print("\nExemplo 7: Comparando Diferentes DPIs\n")
    
    dpis = [100, 150, 200, 300]
    
    for dpi in dpis:
        conversor = ConversorPDF(dpi=dpi)
        resultado = conversor.converter(
            'documento.pdf',
            pasta_saida=f'./imagens_dpi{dpi}',
            formatos=['png']
        )
        
        if resultado['sucesso']:
            # Calcular tamanho total
            tamanho_total = 0
            for arquivo in resultado['arquivos_criados']:
                tamanho_total += Path(arquivo).stat().st_size
            
            tamanho_mb = tamanho_total / (1024 * 1024)
            print(f"DPI {dpi:3d}: {resultado['total_paginas']} páginas, {tamanho_mb:.2f} MB")




def exemplo_formatos():
    """Compara tamanho de arquivo entre PNG e JPG"""
    print("\nExemplo 8: Comparando PNG vs JPG\n")
    
    conversor = ConversorPDF(dpi=200)
    
    # Salvar em PNG
    resultado_png = conversor.converter(
        'documento.pdf',
        pasta_saida='./imagens_png',
        formatos=['png']
    )
    
    # Salvar em JPG
    resultado_jpg = conversor.converter(
        'documento.pdf',
        pasta_saida='./imagens_jpg',
        formatos=['jpg']
    )
    
    if resultado_png['sucesso'] and resultado_jpg['sucesso']:
        tamanho_png = sum(Path(f).stat().st_size for f in resultado_png['arquivos_criados']) / (1024 * 1024)
        tamanho_jpg = sum(Path(f).stat().st_size for f in resultado_jpg['arquivos_criados']) / (1024 * 1024)
        
        print(f"PNG: {tamanho_png:.2f} MB")
        print(f"JPG: {tamanho_jpg:.2f} MB")
        print(f"Economia com JPG: {(1 - tamanho_jpg/tamanho_png)*100:.1f}%")


# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("EXEMPLOS DE USO - Conversor de PDF para Imagem")
    print("=" * 70)
    print()
    
    print("\n" + "=" * 70)
    print("Para executar um exemplo, descomente em __main__")
    print("=" * 70)
