"""
Fortifyy — menu interativo do laboratório de vulnerabilidades web.

Uso:
    python lab/main.py
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import textwrap
import time
from dataclasses import dataclass
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
LAB_DIR = Path(__file__).resolve().parent
VULNERABILITIES_DIR = ROOT_DIR / "vulnerabilities"

SERVER_START_GRACE_SECONDS = 0.5
SERVER_STOP_TIMEOUT_SECONDS = 5


@dataclass(frozen=True)
class Vulnerability:
    number: int
    slug: str
    name: str

    @property
    def folder_name(self) -> str:
        return f"{self.number:02d}-{self.slug}"

    @property
    def folder(self) -> Path:
        return LAB_DIR / self.folder_name

    @property
    def doc_path(self) -> Path:
        return VULNERABILITIES_DIR / f"{self.folder_name}.md"

    @property
    def vulnerable_port(self) -> int:
        return 5000 + self.number * 10

    @property
    def secure_port(self) -> int:
        return self.vulnerable_port + 1

    def is_implemented(self) -> bool:
        return (self.folder / "app_vulnerable.py").exists() and (self.folder / "app_secure.py").exists()


VULNERABILITIES = [
    Vulnerability(1, "idor", "IDOR (Insecure Direct Object Reference)"),
    Vulnerability(2, "jwt-alg-confusion", "JWT alg confusion / assinatura fraca"),
    Vulnerability(3, "mass-assignment", "Mass Assignment"),
    Vulnerability(4, "xss-stored", "XSS Stored"),
    Vulnerability(5, "sql-injection", "SQL Injection"),
    Vulnerability(6, "rate-limiting", "Rate Limiting / Brute Force / Lockout ausente"),
    Vulnerability(7, "enumeracao-usuarios", "Enumeração de usuários"),
    Vulnerability(8, "revogacao-jwt", "Revogação/Invalidação de JWT ausente"),
    Vulnerability(9, "request-tampering", "Request Tampering"),
    Vulnerability(10, "id-usuario-pelo-body", "ID do usuário pelo body"),
    Vulnerability(11, "row-level-security", "Ausência de Row Level Security"),
    Vulnerability(12, "validacao-sessao", "Falta de validação de sessão/JWT"),
    Vulnerability(13, "race-condition", "Race Condition / TOCTOU"),
    Vulnerability(14, "exposicao-dados-sensiveis", "Exposição de dados sensíveis"),
]


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def read_business_rule(vulnerability: Vulnerability) -> str:
    text = vulnerability.doc_path.read_text(encoding="utf-8")
    match = re.search(r"## Regra de negócio\n+(.*?)\n##", text, re.DOTALL)
    if match is None:
        return ""
    return match.group(1).strip().replace("**", "")


def read_curl_example(app_path: Path) -> str:
    text = app_path.read_text(encoding="utf-8")
    docstring_match = re.search(r'"""(.*?)"""', text, re.DOTALL)
    if docstring_match is None:
        return ""
    docstring = docstring_match.group(1)
    example_match = re.search(r"Exemplo de ataque.*?:\n(.*)", docstring, re.DOTALL)
    block = example_match.group(1) if example_match else docstring
    return textwrap.dedent(block).strip()


def print_main_menu() -> None:
    clear_screen()
    print("=" * 64)
    print("  FORTIFYY — Laboratório de Vulnerabilidades Web")
    print("=" * 64)
    print()
    for vulnerability in VULNERABILITIES:
        status = "pronto  " if vulnerability.is_implemented() else "em breve"
        print(f"  {vulnerability.number:>2}. [{status}] {vulnerability.name}")
    print()
    print("   0. Sair")
    print()


def prompt_choice(message: str, valid_choices: set[str]) -> str:
    while True:
        choice = input(message).strip()
        if choice in valid_choices:
            return choice
        print("Opção inválida.")


def print_vulnerability_detail(vulnerability: Vulnerability) -> None:
    clear_screen()
    print("=" * 64)
    print(f"  {vulnerability.number:02d}. {vulnerability.name}")
    print("=" * 64)
    print()

    business_rule = read_business_rule(vulnerability)
    if business_rule:
        print(textwrap.fill(business_rule, width=76))
        print()

    print(f"Servidor vulnerável: http://localhost:{vulnerability.vulnerable_port}")
    print(f"Servidor seguro:     http://localhost:{vulnerability.secure_port}")
    print()

    curl_example = read_curl_example(vulnerability.folder / "app_vulnerable.py")
    if curl_example:
        print("Exemplo de ataque:")
        print(curl_example)
        print()


def build_subprocess_env() -> dict[str, str]:
    env = os.environ.copy()
    existing_path = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(ROOT_DIR) if not existing_path else f"{ROOT_DIR}{os.pathsep}{existing_path}"
    return env


def launch_server(app_path: Path) -> subprocess.Popen:
    return subprocess.Popen([sys.executable, str(app_path)], cwd=ROOT_DIR, env=build_subprocess_env())


def stop_server(process: subprocess.Popen) -> None:
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=SERVER_STOP_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()


def warn_about_crashed_servers(processes: dict[str, subprocess.Popen]) -> None:
    for label, process in processes.items():
        if process.poll() is not None:
            print(f"Aviso: servidor {label} encerrou logo após subir (código {process.returncode}).")


def run_servers(vulnerability: Vulnerability, run_vulnerable: bool, run_secure: bool) -> None:
    processes: dict[str, subprocess.Popen] = {}
    if run_vulnerable:
        processes["vulnerável"] = launch_server(vulnerability.folder / "app_vulnerable.py")
    if run_secure:
        processes["seguro"] = launch_server(vulnerability.folder / "app_secure.py")

    time.sleep(SERVER_START_GRACE_SECONDS)
    warn_about_crashed_servers(processes)

    print()
    print("Servidor(es) no ar. Pressione ENTER para parar e voltar.")
    try:
        input()
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        for process in processes.values():
            stop_server(process)


def show_vulnerability_menu(vulnerability: Vulnerability) -> None:
    while True:
        print_vulnerability_detail(vulnerability)
        print("  1. Rodar servidor vulnerável")
        print("  2. Rodar servidor seguro")
        print("  3. Rodar os dois ao mesmo tempo")
        print("  0. Voltar")
        print()
        choice = prompt_choice("Escolha uma opção: ", {"0", "1", "2", "3"})
        if choice == "0":
            return
        run_servers(
            vulnerability,
            run_vulnerable=choice in {"1", "3"},
            run_secure=choice in {"2", "3"},
        )


def show_not_implemented_message() -> None:
    print()
    print("Este cenário ainda não foi implementado no laboratório.")
    input("Pressione ENTER para voltar.")


def main() -> None:
    vulnerabilities_by_number = {str(v.number): v for v in VULNERABILITIES}
    while True:
        print_main_menu()
        choice = prompt_choice(
            "Escolha uma vulnerabilidade (1-14) ou 0 para sair: ",
            {"0", *vulnerabilities_by_number.keys()},
        )
        if choice == "0":
            print("Até mais!")
            return

        vulnerability = vulnerabilities_by_number[choice]
        if not vulnerability.is_implemented():
            show_not_implemented_message()
            continue

        show_vulnerability_menu(vulnerability)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAté mais!")
