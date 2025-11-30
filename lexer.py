# lexer da obsact (quebra o código em tokens)

import ply.lex as lex

# tipos básicos de token
tokens = [
    "ID", "NUM", "MSG",
    "OPLOGIC", "IGUAL",
    "DOIS_PONTOS", "PONTO_E_VIRGULA", "VIRGULA",
    "LCOLCHETE", "RCOLCHETE", "SETA"
]

# palavras reservadas da linguagem
reserved = {
    "dispositivos": "DISPOSITIVOS",
    "fimdispositivos": "FIMDISPOSITIVOS",
    "def": "DEF",
    "quando": "QUANDO",
    "senao": "SENAO",
    "execute": "EXECUTE",
    "em": "EM",
    "alerta": "ALERTA",
    "para": "PARA",
    "difundir": "DIFUNDIR",
    "AND": "AND",
    "TRUE": "TRUE",
    "FALSE": "FALSE",
    "ligar": "LIGAR",
    "desligar": "DESLIGAR",
}

tokens += list(reserved.values())

# símbolos simples
t_DOIS_PONTOS = r":"
t_PONTO_E_VIRGULA = r";"
t_VIRGULA = r","
t_LCOLCHETE = r"\["
t_RCOLCHETE = r"\]"
t_IGUAL = r"="
t_SETA = r"->"

# operadores de comparação
t_OPLOGIC = r">=|<=|==|!=|>|<"

# ignorar espaços e tabs
t_ignore = " \t"

# números inteiros
def t_NUM(t):
    r"\d+"
    t.value = int(t.value)
    return t

# mensagens entre aspas
def t_MSG(t):
    r"\"([^\"\\]|\\.)*\""
    return t

# ids e reservadas
def t_ID(t):
    r"[A-Za-z][A-Za-z0-9_]*"
    if t.value in reserved:
        t.type = reserved[t.value]
    return t

# contar linhas
def t_newline(t):
    r"\n+"
    t.lexer.lineno += len(t.value)

# erro simples
def t_error(t):
    print(f"caractere ilegal '{t.value[0]}'")
    t.lexer.skip(1)

def build_lexer(**kw):
    return lex.lex(**kw)

# teste rápido
if __name__ == "__main__":
    data = '''
dispositivos:
    Termometro[temperatura]
fimdispositivos
'''
    lexer = build_lexer()
    lexer.input(data)
    for tok in lexer:
        print(tok)
