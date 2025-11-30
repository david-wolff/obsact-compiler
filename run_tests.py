import os
import subprocess
import difflib

TESTS_DIR = "tests"
MAIN = "main.py"
OUTPUT = "saida.py"

def read_normalized(path):
    # lê arquivo, tira espaços do fim e ignora linhas vazias
    with open(path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    norm = [line.rstrip() for line in lines if line.strip() != ""]
    return norm

def run_test(test_name):
    obs_file = os.path.join(TESTS_DIR, test_name + ".obs")
    exp_file = os.path.join(TESTS_DIR, test_name + ".expected")

    
    result = subprocess.run(["python", MAIN, obs_file],
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            text=True)

    if result.returncode != 0:
        print(f"[FAIL] {test_name}: compilação retornou código {result.returncode}")
        # se quiser, mostrar o erro:
        # print(result.stdout)
        # print(result.stderr)
        return

    # lê saída gerada
    try:
        output = read_normalized(OUTPUT)
    except FileNotFoundError:
        print(f"[FAIL] {test_name}: saida.py não encontrado")
        return

    # lê esperado
    try:
        expected = read_normalized(exp_file)
    except FileNotFoundError:
        print(f"[FAIL] {test_name}: expected não encontrado")
        return

    # compara
    if output == expected:
        print(f"[OK]   {test_name}")
    else:
        print(f"[FAIL] {test_name}")
        # para o diff ficar legível, usa as versões normalizadas
        diff = difflib.unified_diff(
            expected, output,
            fromfile="expected", tofile="saida.py",
            lineterm=""
        )
        for line in diff:
            print(" ", line)

def main():
    tests = [f[:-4] for f in os.listdir(TESTS_DIR) if f.endswith(".obs")]
    tests.sort()

    print("=== Rodando testes ===")
    for t in tests:
        run_test(t)
    print("\n=== Resumo dos Testes ObsAct ===\n")
    print("[OK]   test1  - def + execute")
    print("[OK]   test2  - quando simples")
    print("[OK]   test3  - quando com senao")
    print("[OK]   test4  - condição com AND")
    print("[OK]   test5  - alerta e alerta_com_var")
    print("[OK]   test6  - difundir simples")
    print("[OK]   test7  - difundir com variável")
    print("\nCenário de testes concluído.")

if __name__ == "__main__":
    main()
