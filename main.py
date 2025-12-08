import argparse
from conversoes import ConversorTemperatura, ConversorComprimento, ConversorPeso
import datetime

def main():
    parser = argparse.ArgumentParser(
        description="Conversor de unidades CLI - Temperatura, Comprimento e Peso",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest="comando", help="Comandos disponíveis")
    
    # TEMPERATURA
    temp_parser = subparsers.add_parser("temperatura", help="Converter temperatura")
    temp_parser.add_argument("valor", type=float, help="Valor a converter")
    temp_parser.add_argument("de", help="Unidade origem (C, K, F, Ra, Re, N, De, Ro)")
    temp_parser.add_argument("para", help="Unidade destino")
    temp_parser.add_argument("--salvar", action="store_true", help="Salvar no histórico")
    
    # COMPRIMENTO
    comp_parser = subparsers.add_parser("comprimento", help="Converter comprimento")
    comp_parser.add_argument("valor", type=float, help="Valor a converter")
    comp_parser.add_argument("de", help="Unidade origem (m, km, cm, in, ft, mi, etc)")
    comp_parser.add_argument("para", help="Unidade destino")
    comp_parser.add_argument("--salvar", action="store_true", help="Salvar no histórico")
    
    # PESO
    peso_parser = subparsers.add_parser("peso", help="Converter peso/massa")
    peso_parser.add_argument("valor", type=float, help="Valor a converter")
    peso_parser.add_argument("de", help="Unidade origem (g, kg, lb, oz, etc)")
    peso_parser.add_argument("para", help="Unidade destino")
    peso_parser.add_argument("--salvar", action="store_true", help="Salvar no histórico")
    
    # UNIDADES
    units_parser = subparsers.add_parser("unidades", help="Listar unidades")
    units_parser.add_argument("tipo", choices=["temperatura", "comprimento", "peso"])
    
    args = parser.parse_args()
    
    # Inicializa conversores
    conv_temp = ConversorTemperatura()
    conv_comp = ConversorComprimento()
    conv_peso = ConversorPeso()
    
    try:
        if args.comando == "temperatura":
            resultado = conv_temp.converter(args.valor, args.de, args.para)
            print(f"{args.valor} {args.de.upper()} = {resultado:.6f} {args.para.upper()}")

        elif args.comando == "comprimento":
            resultado = conv_comp.converter(args.valor, args.de, args.para)
            print(f"{args.valor} {args.de.upper()} = {resultado:.6f} {args.para.upper()}")

        elif args.comando == "peso":
            resultado = conv_peso.converter(args.valor, args.de, args.para)
            print(f"{args.valor} {args.de.upper()} = {resultado:.6f} {args.para.upper()}")

        elif args.comando == "unidades":
            if args.tipo == "temperatura":
                conv = conv_temp
            elif args.tipo == "comprimento":
                conv = conv_comp
            else:
                conv = conv_peso
            
            print(f"\nUnidades de {args.tipo}:")
            for unidade in sorted(conv.unidades()):
                if hasattr(conv, 'NOMES'):
                    print(f"{unidade:5} - {conv.NOMES.get(unidade, '')}")
                else:
                    print(f"{unidade}")
            print()
        
        else:
            parser.print_help()
    
    except ValueError as e:
        print(f"Erro: {e}")
        return 1
    except Exception as e:
        print(f"Erro inesperado: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
