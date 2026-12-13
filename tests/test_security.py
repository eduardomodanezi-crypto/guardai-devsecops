"""Regression tests for the local authentication and password-hash code."""

import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from agent.knowledge import app


class AuthenticationSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.password = "Senha-de-teste-2026!"
        cls.password_hash = app.gerar_hash_senha(cls.password)

    def setUp(self):
        self._original_directory = os.getcwd()
        self._temporary_directory = tempfile.TemporaryDirectory()
        os.chdir(self._temporary_directory.name)

        connection = sqlite3.connect("banco_de_dados.db")
        try:
            connection.execute(
                "CREATE TABLE usuarios "
                "(username TEXT PRIMARY KEY, password TEXT NOT NULL)"
            )
            connection.executemany(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                (
                    ("maria", self.password_hash),
                    ("d'angelo", self.password_hash),
                ),
            )
            connection.commit()
        finally:
            connection.close()

    def tearDown(self):
        os.chdir(self._original_directory)
        self._temporary_directory.cleanup()

    def test_login_accepts_the_correct_password(self):
        self.assertEqual(
            app.fazer_login("maria", self.password),
            "Acesso Permitido!",
        )

    def test_login_rejects_an_incorrect_password(self):
        self.assertEqual(
            app.fazer_login("maria", "senha-incorreta"),
            "Acesso Negado.",
        )

    def test_username_with_sql_sensitive_punctuation_is_bound_as_data(self):
        self.assertEqual(
            app.fazer_login("d'angelo", self.password),
            "Acesso Permitido!",
        )

    def test_invalid_stored_hash_fails_closed(self):
        connection = sqlite3.connect("banco_de_dados.db")
        try:
            connection.execute(
                "UPDATE usuarios SET password = ? WHERE username = ?",
                ("formato-invalido", "maria"),
            )
            connection.commit()
        finally:
            connection.close()

        self.assertEqual(
            app.fazer_login("maria", self.password),
            "Acesso Negado.",
        )

    def test_database_error_fails_closed(self):
        with patch.object(
            app.sqlite3,
            "connect",
            side_effect=sqlite3.OperationalError("simulated database failure"),
        ):
            self.assertEqual(
                app.fazer_login("maria", self.password),
                "Acesso Negado.",
            )

    def test_generated_hash_is_salted_and_verifiable(self):
        another_hash = app.gerar_hash_senha(self.password)
        first_salt = self.password_hash.split("$")[2]
        second_salt = another_hash.split("$")[2]

        self.assertNotEqual(first_salt, second_salt)
        self.assertNotEqual(self.password_hash, self.password)
        self.assertTrue(app._verificar_hash_senha(self.password, self.password_hash))
        self.assertFalse(app._verificar_hash_senha("senha-incorreta", self.password_hash))


if __name__ == "__main__":
    unittest.main()
