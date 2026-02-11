import subprocess
import sys
from pathlib import Path


def verificar_python():
    """Verifica versão do Python"""
    print("✓ Python", sys.version.split()[0], "- OK")


def verificar_modulos():
    
    modulos_necessarios = {
        'pdf2image': 'pdf2image',
        'PIL': 'Pillow',
    }
    
    modulos_ok = True
    for modulo, nome in modulos_necessarios.items():
        try:
            __import__(modulo)
            print(f"✓ {nome} - OK")
        except ImportError:
            print(f"✗ {nome} - NÃO INSTALADO")
            modulos_ok = False
    
    return modulos_ok


def verificar_poppler():
    
    try:
        resultado = subprocess.run(['pdftoppm', '-v'], capture_output=True, text=True, timeout=5)
        if resultado.returncode == 0:
            versao = resultado.stdout.split('\n')[0]
            print(f"✓ Poppler - OK ({versao})")
            return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    
    print("✗ Poppler - NÃO ENCONTRADO")
    return False


def main():
    print("=" * 50)
    print("Verificação do Ambiente")
    print("=" * 50)
    print()
    
    print("Python:")
    verificar_python()
    print()
    
    print("Módulos Python:")
    modulos_ok = verificar_modulos()
    print()
    
    print("Ferramentas:")
    poppler_ok = verificar_poppler()
    print()
    
    print("=" * 50)
    if modulos_ok and poppler_ok:
        print("✓ Ambiente pronto para usar!")
        print()
        print("Próximas etapas:")
        print("  - Interface Gráfica:     python gui.py")
        print("  - Linha de Comando:      python cli.py --help")
        print("=" * 50)
        return 0
    else:
        print("✗ Problemas encontrados!")
        print()
        if not modulos_ok:
            print("Para instalar os módulos Python:")
            print("  pip install -r requirements.txt")
            print()
        if not poppler_ok:
            print("Para instalar o Poppler:")
            print("  - Windows: choco install poppler")
            print("  - Linux: sudo apt-get install poppler-utils")
            print("  - macOS: brew install poppler")
            print()
            print("Veja INSTALACAO_POPPLER.md para mais detalhes")
        print("=" * 50)
        return 1


if __name__ == '__main__':
    sys.exit(main())
