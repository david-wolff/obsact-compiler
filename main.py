# main do compilador obsact -> python

import sys
from lexer import build_lexer
from parser import build_parser

# cabeçalho fixo em python (funções da obsact)
HEADER_CODE = """\
def ligar(id_device):
    print(id_device + " ligado!")

def desligar(id_device):
    print(id_device + " desligado!")

def alerta(id_device, msg):
    print(id_device + " recebeu o alerta:")
    print(msg)

def alerta_com_var(id_device, msg, var):
    print(id_device + " recebeu o alerta:")
    print(msg + " " + str(var))


"""

def generate_python_code(ast):
    # ast tem "devices" e "commands"
    devices = ast.get("devices", [])
    commands = ast.get("commands", [])

    # pega nomes de sensores
    sensor_names = set()
    for dev in devices:
        sensor = dev.get("sensor")
        if sensor is not None:
            sensor_names.add(sensor)

    # inicializa sensores com 0
    init_lines = []
    for name in sorted(sensor_names):
        init_lines.append(f"{name} = 0")

    if init_lines:
        init_code = "\n# variáveis de sensores (inicializadas com 0)\n" + "\n".join(init_lines) + "\n"
    else:
        init_code = ""

    # junta comandos em python
    if commands:
        commands_code = "\n\n# comandos gerados a partir do programa obsact\n" + "\n".join(commands) + "\n"
    else:
        commands_code = ""

    # código final
    full_code = HEADER_CODE + init_code + commands_code
    return full_code

def main():
    # nome do arquivo de entrada
    if len(sys.argv) > 1:
        input_filename = sys.argv[1]
    else:
        input_filename = "entrada.obs"

    # lê o fonte obsact
    try:
        with open(input_filename, "r", encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"erro: arquivo '{input_filename}' não encontrado")
        sys.exit(1)

    lexer = build_lexer()
    parser = build_parser()

    # faz o parse
    ast = parser.parse(source, lexer=lexer)
    if ast is None:
        print("erro: não foi possível analisar o programa (ast = None)")
        sys.exit(1)

    # gera código python
    python_code = generate_python_code(ast)

    # grava saída
    output_filename = "saida.py"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(python_code)

    print("compilação concluída.")
    print(f"código python gerado em: {output_filename}")

if __name__ == "__main__":
    main()
