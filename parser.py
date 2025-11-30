# parser da obsact (gera ast e código python)

import ply.yacc as yacc
from lexer import tokens, build_lexer


# --------------------------
# programa
# --------------------------

def p_program(p):
    "program : devices commands"
    p[0] = {"devices": p[1], "commands": p[2]}


# --------------------------
# devices
# --------------------------

def p_devices(p):
    "devices : DISPOSITIVOS DOIS_PONTOS device_list FIMDISPOSITIVOS"
    p[0] = p[3]

def p_device_list_one(p):
    "device_list : device"
    p[0] = [p[1]]

def p_device_list_many(p):
    "device_list : device_list device"
    p[0] = p[1] + [p[2]]

def p_device_sensor(p):
    "device : ID LCOLCHETE ID RCOLCHETE"
    p[0] = {"name": p[1], "sensor": p[3]}

def p_device_only(p):
    "device : ID"
    p[0] = {"name": p[1], "sensor": None}


# --------------------------
# lista de comandos
# --------------------------

def p_commands_one(p):
    "commands : cmd"
    p[0] = [p[1]]

def p_commands_many(p):
    "commands : commands cmd"
    p[0] = p[1] + [p[2]]


# --------------------------
# def var = val;
# --------------------------

def p_cmd_def(p):
    "cmd : DEF ID IGUAL val PONTO_E_VIRGULA"
    p[0] = f"{p[2]} = {p[4]}"


# --------------------------
# comandos gerais
# --------------------------

# quando sem senao
def p_cmd_quando(p):
    "cmd : QUANDO obs DOIS_PONTOS act"
    p[0] = f"if {p[2]}:\n    {p[4]}"

# quando com senao
def p_cmd_quando_senao(p):
    "cmd : QUANDO obs DOIS_PONTOS act SENAO act"
    p[0] = f"if {p[2]}:\n    {p[4]}\nelse:\n    {p[6]}"

# comando que é só uma ação (execute, alerta, difundir)
def p_cmd_act(p):
    "cmd : act"
    p[0] = p[1]


# --------------------------
# valores simples
# --------------------------

def p_val_num(p):
    "val : NUM"
    p[0] = str(p[1])

def p_val_true(p):
    "val : TRUE"
    p[0] = "True"

def p_val_false(p):
    "val : FALSE"
    p[0] = "False"

def p_val_id(p):
    "val : ID"
    p[0] = p[1]


# --------------------------
# expressões booleanas (obs)
# --------------------------

def p_obs_single(p):
    "obs : termo"
    p[0] = p[1]

def p_obs_and(p):
    "obs : termo AND obs"
    p[0] = f"({p[1]} and {p[3]})"

def p_termo(p):
    "termo : ID OPLOGIC val"
    p[0] = f"{p[1]} {p[2]} {p[3]}"


# --------------------------
# execute ligar/desligar em X;
# --------------------------

def p_act_execute(p):
    "act : EXECUTE action EM ID PONTO_E_VIRGULA"
    p[0] = f'{p[2]}("{p[4]}")'

def p_action_ligar(p):
    "action : LIGAR"
    p[0] = "ligar"

def p_action_desligar(p):
    "action : DESLIGAR"
    p[0] = "desligar"


# --------------------------
# alerta
# --------------------------

def p_act_alerta(p):
    "act : ALERTA PARA ID DOIS_PONTOS MSG PONTO_E_VIRGULA"
    p[0] = f'alerta("{p[3]}", {p[5]})'

def p_act_alerta_var(p):
    "act : ALERTA PARA ID DOIS_PONTOS MSG VIRGULA ID PONTO_E_VIRGULA"
    p[0] = f'alerta_com_var("{p[3]}", {p[5]}, {p[7]})'


# --------------------------
# lista para difundir
# --------------------------

def p_id_list_one(p):
    "id_list : ID"
    p[0] = [p[1]]

def p_id_list_many(p):
    "id_list : ID VIRGULA id_list"
    p[0] = [p[1]] + p[3]


# --------------------------
# difundir
# --------------------------

def p_act_difundir(p):
    "act : DIFUNDIR DOIS_PONTOS MSG SETA LCOLCHETE id_list RCOLCHETE PONTO_E_VIRGULA"
    lista = ", ".join(f'"{d}"' for d in p[6])
    p[0] = f'for _dev in [{lista}]:\n    alerta(_dev, {p[3]})'

def p_act_difundir_var(p):
    "act : DIFUNDIR DOIS_PONTOS MSG ID SETA LCOLCHETE id_list RCOLCHETE PONTO_E_VIRGULA"
    lista = ", ".join(f'"{d}"' for d in p[7])
    p[0] = f'for _dev in [{lista}]:\n    alerta_com_var(_dev, {p[3]}, {p[4]})'


# --------------------------
# erro sintático
# --------------------------

def p_error(p):
    print("erro de sintaxe:", p)


# --------------------------
# construir parser
# --------------------------

def build_parser():
    return yacc.yacc()


# --------------------------
# teste rápido
# --------------------------

if __name__ == "__main__":
    data = '''
dispositivos:
    Termometro[temperatura]
    Monitor
fimdispositivos

def temperatura = 40;

quando temperatura > 30 : execute ligar em Termometro;

alerta para Termometro: "Temperatura alta!";
alerta para Termometro: "Temperatura em", temperatura;

difundir: "Temperatura alta!" -> [Monitor, Termometro];
difundir: "Temperatura em " temperatura -> [Monitor, Termometro];
'''
    lexer = build_lexer()
    parser = build_parser()
    res = parser.parse(data, lexer=lexer)
    print(res)
