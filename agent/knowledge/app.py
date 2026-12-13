import hashlib
import hmac
import secrets
import sqlite3


_ALGORITMO_HASH = "pbkdf2_sha256"
_ITERACOES_HASH = 600_000
_TAMANHO_SALT = 16


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 para armazenar no campo usuarios.password."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = secrets.token_bytes(_TAMANHO_SALT)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
    )
    return f"{_ALGORITMO_HASH}${_ITERACOES_HASH}${salt.hex()}${derivado.hex()}"


def _verificar_hash_senha(senha, senha_armazenada):
    if not isinstance(senha, str) or not isinstance(senha_armazenada, str):
        return False

    try:
        algoritmo, iteracoes, salt_hex, derivado_hex = senha_armazenada.split("$")
        salt = bytes.fromhex(salt_hex)
        derivado_armazenado = bytes.fromhex(derivado_hex)
        iteracoes = int(iteracoes)
    except (TypeError, ValueError):
        return False

    if (
        algoritmo != _ALGORITMO_HASH
        or iteracoes != _ITERACOES_HASH
        or len(salt) != _TAMANHO_SALT
        or len(derivado_armazenado) != hashlib.sha256().digest_size
    ):
        return False

    derivado_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes
    )
    return hmac.compare_digest(derivado_calculado, derivado_armazenado)


def fazer_login(usuario, senha):
    try:
        conexao = sqlite3.connect("banco_de_dados.db")
        try:
            resultado = conexao.execute(
                "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
                (usuario,),
            ).fetchone()
        finally:
            conexao.close()
    except sqlite3.Error:
        # Em caso de erro no banco, a autenticação falha sem liberar o acesso.
        return "Acesso Negado."

    if resultado and _verificar_hash_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."

