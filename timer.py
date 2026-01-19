import sys
import subprocess
import os
from time import perf_counter

class Style:
    """
    @brief Configuração Visual da Interface.
    """

    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"  # Cor da saída do programa
    GREEN = "\033[92m" # Sucesso
    YELLOW = "\033[93m"
    RED = "\033[91m"   # Erro
    RESET = "\033[0m"
    BOLD = "\033[1m"

    BORDER = '='
    BORDER_VERT = '|'
    CORNER = '+'
    PREFIX = "│ " # Prefixo para cada linha de saída
    WIDTH = 40

    # Métodos de Visualização
    @staticmethod
    def print_header(
        cmd_name: str
    ) -> None:
        print(f"{Style.HEADER}{Style.CORNER}{Style.BORDER * Style.WIDTH}{Style.CORNER}{Style.RESET}")
        print(f"{Style.HEADER}{Style.BORDER_VERT} Target: {Style.CYAN}{cmd_name}{Style.RESET}")
        print(f"{Style.HEADER}{Style.CORNER}{Style.BORDER * Style.WIDTH}{Style.CORNER}{Style.RESET}\n")

    @staticmethod
    def print_footer(
        duration: float,
        code: int
    ) -> None:
        
        print(f"{Style.HEADER}{Style.CORNER}{Style.BORDER * Style.WIDTH}{Style.CORNER}{Style.RESET}")
        print(f"{Style.HEADER}{Style.BORDER_VERT} {Style.BOLD}{Style.YELLOW}{duration:.6f}s{Style.RESET}")
        print(f"{Style.HEADER}{Style.CORNER}{Style.BORDER * Style.WIDTH}{Style.CORNER}{Style.RESET}")

class CommandBuilder:
    """
    @brief Construção da lógica modular de comandos para o terminal.
    """

    @staticmethod
    def build(
        target_path: str,
        args: list[str]
    ) -> list:
        """
        @brief Construirá a linha de comando genérica para execução no terminal.
        """

        strategies_dict = {
	        ".py": CommandBuilder._run_python,
	        # ".cpp": CommandBuilder._compile_and_run_cpp # Possibilidade para o futuro
	    }

        builder_function = strategies_dict.get(
            target_path[target_path.rfind('.'):] if '.' in target_path else '',
            CommandBuilder._run_binary # Caso não tenha extensão, deduziremos que é binário.
        )

        return builder_function(target_path, args)

    @staticmethod
    def _run_python(
        target_path: str,
        args: list[str]
    ) -> list[str]:
        """
        @brief Invocará o interpretador Python atual para rodar o script
        """
        if not os.path.exists(target_path):
            raise FileNotFoundError

        return [sys.executable, target_path, *args]


    @staticmethod
    def _run_binary(
        target_path: str,
        args: list[str]
    ) -> list[str]:
        """
        @brief Executará o arquivo do jeito linux de ser
        """
        if not os.path.exists(target_path):
            raise FileNotFoundError

        return [f"./{target_path}", *args]


def main(
    list_command: list[str]
) -> None:
    """
    @brief Responsável por lidar com a execução do programa alvo.
    """

    cmd_str = ' '.join(list_command)
    Style.print_header(cmd_str)

    start_time = perf_counter()
    return_code = 1
    output_acumulado = ""
    end_time = start_time

    try:
        process = subprocess.Popen(
            list_command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,     # Decodifica bytes para string automaticamente
        )

        # Bloqueia o script aqui, lendo tudo para a RAM silenciosamente e muito rápido.
        # O processo filho não fica esperando o 'print' do Python.
        stdout_data, _ = process.communicate()

        output_acumulado = stdout_data

        process.wait()
        return_code = process.returncode

        end_time = perf_counter()

    except FileNotFoundError:
        print(f"{Style.RED}{Style.PREFIX}[ERRO] O executável/script '{list_command[0]}' não foi encontrado.{Style.RESET}")
        print(f"{Style.RED}{Style.PREFIX}Verifique o nome do arquivo ou permissões.{Style.RESET}")
    except PermissionError:
        print(f"{Style.RED}{Style.PREFIX}[ERRO] Sem permissão para executar '{list_command[0]}'.{Style.RESET}")
        print(f"{Style.RED}{Style.PREFIX}Tente: chmod +x {list_command[0]}{Style.RESET}")
    except KeyboardInterrupt:
        print(f"\n{Style.YELLOW}{Style.PREFIX}[INTERROMPIDO] Cancelado pelo usuário.{Style.RESET}")
    except Exception as e:
        print(f"{Style.RED}{Style.PREFIX}[ERRO INESPERADO] {e}{Style.RESET}")

    if output_acumulado:
        lines = output_acumulado.splitlines()
        for line in lines:
            print(f"{Style.CYAN}{Style.PREFIX}{Style.RESET}{line}")

    Style.print_footer(end_time - start_time, return_code)

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print(f"{Style.RED}Uso: python timer.py <programa> [argumentos...]{Style.RESET}")
        print(f"Exemplo 1: python timer.py script.py arg1")
        print(f"Exemplo 2: python timer.py ./meu_binario")
        sys.exit(1)

    target_program = sys.argv[1]
    target_args = sys.argv[2:]

    main(
        CommandBuilder.build(target_program, target_args)
    )