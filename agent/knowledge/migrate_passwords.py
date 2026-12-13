"""Migra senhas em texto puro para os hashes usados por app.py.

Execute primeiro sem --apply para ver a quantidade de linhas afetadas. Antes
de aplicar, pare a aplicação e escolha um caminho seguro para o backup: ele
conterá a cópia original do banco, inclusive as senhas em texto puro.
"""

import argparse
import sqlite3
import sys
from pathlib import Path

from app import (
    _ALGORITMO_HASH,
    _ITERACOES_HASH,
    _TAMANHO_SALT,
    gerar_hash_senha,
)


def _ja_esta_hash(senha):
    if not isinstance(senha, str):
        raise ValueError("A coluna password contém um valor que não é texto.")

    prefixo = f"{_ALGORITMO_HASH}$"
    if not senha.startswith(prefixo):
        return False

    try:
        algoritmo, iteracoes, salt_hex, derivado_hex = senha.split("$")
        salt = bytes.fromhex(salt_hex)
        derivado = bytes.fromhex(derivado_hex)
        iteracoes = int(iteracoes)
    except ValueError as erro:
        raise ValueError("Foi encontrado um hash PBKDF2 inválido; migração cancelada.") from erro

    if (
        algoritmo != _ALGORITMO_HASH
        or iteracoes != _ITERACOES_HASH
        or len(salt) != _TAMANHO_SALT
        or len(derivado) != 32
    ):
        raise ValueError("Foi encontrado um hash PBKDF2 incompatível; migração cancelada.")

    return True


def _ler_linhas(connection):
    colunas = {
        coluna[1] for coluna in connection.execute("PRAGMA table_info(usuarios)")
    }
    if "password" not in colunas:
        raise ValueError("A tabela usuarios não possui a coluna password.")

    return connection.execute(
        "SELECT rowid, password FROM usuarios ORDER BY rowid"
    ).fetchall()


def _classificar_linhas(linhas):
    para_migrar = []
    ja_migradas = 0

    for rowid, senha in linhas:
        if _ja_esta_hash(senha):
            ja_migradas += 1
        else:
            para_migrar.append((rowid, senha))

    return para_migrar, ja_migradas


def migrar(database, aplicar=False, caminho_backup=None):
    """Inspeciona o banco e, se aplicar=True, migra-o em transação."""
    caminho_banco = Path(database).expanduser().resolve(strict=True)
    if not caminho_banco.is_file():
        raise ValueError("O caminho do banco não aponta para um arquivo.")

    connection = sqlite3.connect(caminho_banco)
    try:
        versao_banco = connection.execute("PRAGMA data_version").fetchone()[0]
        linhas = _ler_linhas(connection)
        para_migrar, ja_migradas = _classificar_linhas(linhas)

        if not aplicar or not para_migrar:
            return {
                "convertidas": len(para_migrar),
                "ja_convertidas": ja_migradas,
                "backup": None,
            }

        if not caminho_backup:
            raise ValueError("Informe um caminho de backup antes de aplicar a migração.")

        backup = Path(caminho_backup).expanduser().resolve()
        if backup == caminho_banco:
            raise ValueError("O backup não pode sobrescrever o banco de dados.")
        if not backup.parent.is_dir():
            raise ValueError("A pasta de destino do backup não existe.")

        # O backup é feito antes da transação de escrita para evitar bloqueio do SQLite.
        # A versão do banco é conferida após adquirir o bloqueio.
        with backup.open("xb"):
            pass
        try:
            backup_connection = sqlite3.connect(backup)
            try:
                connection.backup(backup_connection)
            finally:
                backup_connection.close()
        except Exception:
            backup.unlink(missing_ok=True)
            raise

        connection.execute("BEGIN IMMEDIATE")
        if connection.execute("PRAGMA data_version").fetchone()[0] != versao_banco:
            raise ValueError(
                "O banco foi alterado durante a preparação. Nenhuma migração foi aplicada."
            )

        # Releia sob bloqueio e confirme que os registros-alvo não mudaram.
        linhas_atuais = _ler_linhas(connection)
        if linhas_atuais != linhas:
            raise ValueError(
                "Os registros mudaram durante a preparação. Nenhuma migração foi aplicada."
            )
        para_migrar, ja_migradas = _classificar_linhas(linhas_atuais)
        if not para_migrar:
            connection.rollback()
            return {
                "convertidas": 0,
                "ja_convertidas": ja_migradas,
                "backup": str(backup),
            }

        for rowid, senha in para_migrar:
            connection.execute(
                "UPDATE usuarios SET password = ? WHERE rowid = ?",
                (gerar_hash_senha(senha), rowid),
            )
        connection.commit()

        return {
            "convertidas": len(para_migrar),
            "ja_convertidas": ja_migradas,
            "backup": str(backup),
        }
    except Exception:
        if connection.in_transaction:
            connection.rollback()
        raise
    finally:
        connection.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--database",
        default="banco_de_dados.db",
        help="caminho do SQLite (padrão: banco_de_dados.db)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="aplica as alterações; sem esta opção, apenas exibe uma prévia",
    )
    parser.add_argument(
        "--backup",
        help="caminho novo e seguro para a cópia original do banco (obrigatório com --apply)",
    )
    args = parser.parse_args()

    try:
        resultado = migrar(args.database, aplicar=args.apply, caminho_backup=args.backup)
    except (OSError, sqlite3.Error, ValueError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1

    acao = "Migradas" if args.apply else "A migrar"
    print(
        f"{acao}: {resultado['convertidas']}; "
        f"já no formato PBKDF2: {resultado['ja_convertidas']}."
    )
    if resultado["backup"]:
        print(f"Backup original criado em: {resultado['backup']}")
        print("Proteja esse backup: ele contém as senhas originais em texto puro.")
    elif args.apply:
        print("Nenhuma alteração necessária; o banco já está migrado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
