import os
import unittest
from unittest.mock import patch

from config import get_database_uri


class DatabaseConfigTests(unittest.TestCase):
    def test_uses_sqlite_for_local_development(self):
        with patch.dict(os.environ, {'APP_ENV': 'development'}, clear=True):
            self.assertTrue(get_database_uri().startswith('sqlite:///'))

    def test_normalizes_legacy_postgres_scheme(self):
        with patch.dict(os.environ, {
            'APP_ENV': 'production',
            'DATABASE_URL': 'postgres://user:password@host/database?sslmode=require',
        }, clear=True):
            self.assertEqual(
                get_database_uri(),
                'postgresql+psycopg2://user:password@host/database?sslmode=require',
            )

    def test_selects_installed_driver_for_postgresql_scheme(self):
        with patch.dict(os.environ, {
            'APP_ENV': 'production',
            'DATABASE_URL': 'postgresql://user:password@host/database?sslmode=require',
        }, clear=True):
            self.assertEqual(
                get_database_uri(),
                'postgresql+psycopg2://user:password@host/database?sslmode=require',
            )

    def test_requires_database_url_in_production(self):
        with patch.dict(os.environ, {'APP_ENV': 'production'}, clear=True):
            with self.assertRaisesRegex(RuntimeError, 'DATABASE_URL'):
                get_database_uri()


if __name__ == '__main__':
    unittest.main()
