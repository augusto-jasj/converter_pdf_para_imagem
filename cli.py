
import argparse
from pathlib import Path
from converter_pdf import ConversorPDF, converter_em_lote


def main():
    parser = argparse.ArgumentParser(
        description="Converter arquivos PDF em imagens PNG e/ou JPG",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:

  # Converter um PDF específico
  python cli.py documento.pdf
  
  # Converter com formato específico
  python cli.py documento.pdf --formato png
  
  # Converter em alta resolução
  python cli.py documento.pdf --dpi 300
  
  # Converter todos os PDFs de uma pasta
  python cli.py --pasta ./meus_pdfs --formato png jpg
  
  # Converter para pasta específica
  python cli.py documento.pdf --output ./imagens
        """
    )
    
    parser.add_argument('arquivo', nargs='?', help='Arquivo PDF para converter')
    parser.add_argument('--pasta', help='Pasta contendo PDFs para converter em lote')
    parser.add_argument('--output', '-o', help='Pasta de saída para as imagens')
    parser.add_argument('--dpi', type=int, default=200, help='Resolução em DPI (padrão: 200)')
    parser.add_argument('--formato', '-f', nargs='+', choices=['png', 'jpg'], 
                       default=['png', 'jpg'],
                       help='Formato(s) de saída (padrão: png jpg)')
    
    args = parser.parse_args()
    
    # Validar argumentos
    if not args.arquivo and not args.pasta:
        parser.print_help()
        return
    
    # Converter arquivo único
    if args.arquivo:
        print("=== Conversor de PDF para Imagem ===\n")
        conversor = ConversorPDF(dpi=args.dpi)
        resultado = conversor.converter(args.arquivo, args.output, args.formato)
        
        if resultado['sucesso']:
            print(f"\n✓ Conversão concluída com sucesso!")
            print(f"  Páginas: {resultado['total_paginas']}")
            print(f"  Imagens: {len(resultado['arquivos_criados'])}")
            print(f"  Pasta: {resultado['pasta_saida']}")
        else:
            print(f"\n✗ Erro: {resultado['erro']}")
    
    # Converter em lote
    elif args.pasta:
        print("=== Conversor em Lote ===\n")
        resultados = converter_em_lote(args.pasta, args.output, args.dpi, args.formato)
        
        # Resumo
        print("\n=== Resumo ===")
        sucessos = sum(1 for r in resultados if r['sucesso'])
        falhas = len(resultados) - sucessos
        print(f"Total: {len(resultados)} | Sucesso: {sucessos} | Falhas: {falhas}")


if __name__ == '__main__':
    main()
