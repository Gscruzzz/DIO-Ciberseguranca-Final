#!/usr/bin/env python3
"""Gera registros fictícios para um exercício defensivo de resposta a incidentes.

O script grava somente um arquivo de texto dentro da pasta evidencias/.
Não realiza conexões de rede nem altera configurações do sistema.
"""

from pathlib import Path

LOG_ENTRIES = [
    "2026-12-20T09:12:01-03:00 srv-lab-01 sshd[2101]: Failed password for invalid user suporte from 192.168.56.20 port 51001 ssh2",
    "2026-12-20T09:12:08-03:00 srv-lab-01 sshd[2103]: Failed password for invalid user suporte from 192.168.56.20 port 51002 ssh2",
    "2026-12-20T09:12:15-03:00 srv-lab-01 sshd[2105]: Failed password for invalid user admin from 192.168.56.20 port 51003 ssh2",
    "2026-12-20T09:12:22-03:00 srv-lab-01 sshd[2107]: Failed password for analyst from 192.168.56.20 port 51004 ssh2",
    "2026-12-20T09:12:29-03:00 srv-lab-01 sshd[2109]: Failed password for analyst from 192.168.56.20 port 51005 ssh2",
    "2026-12-20T09:13:44-03:00 srv-lab-01 sshd[2138]: Accepted password for analyst from 192.168.56.20 port 51008 ssh2",
    "2026-12-20T09:14:02-03:00 srv-lab-01 sudo[2144]: analyst : TTY=pts/0 ; PWD=/home/analyst ; USER=root ; COMMAND=/usr/bin/id",
    "2026-12-20T09:14:05-03:00 srv-lab-01 sudo[2144]: pam_unix(sudo:session): session opened for user root by analyst(uid=1001)",
    "2026-12-20T09:14:06-03:00 srv-lab-01 sudo[2144]: pam_unix(sudo:session): session closed for user root",
    "2026-12-20T09:18:17-03:00 srv-lab-01 sshd[2190]: Accepted publickey for ops from 192.168.56.10 port 52001 ssh2",
]


def main() -> None:
    output_dir = Path("evidencias")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "auth-simulado.log"
    output_file.write_text("\n".join(LOG_ENTRIES) + "\n", encoding="utf-8")
    print(f"Arquivo de evidência fictícia criado: {output_file.resolve()}")
    print("Nenhuma conexão de rede ou alteração de configuração foi realizada.")


if __name__ == "__main__":
    main()
