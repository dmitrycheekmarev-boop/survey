#!/usr/bin/env python3
"""
Массовый импорт/обновление паролей пользователей из CSV.
Обязательные колонки: login, password
Опциональные: full_name, email, group
"""
import csv
import sys
import string
import secrets
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from database import SessionLocal
from models import User, Role, UserRole
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def update_passwords(csv_path: str):
    db = SessionLocal()
    try:
        with open(csv_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            required = {'login', 'password'}
            if not required.issubset(reader.fieldnames):
                print(f"ERROR: CSV must contain columns: {required}")
                print(f"Found: {reader.fieldnames}")
                return

            updated = 0
            skipped = 0
            report = []

            for row_num, row in enumerate(reader, start=2):
                login = row['login'].strip()
                password = row['password'].strip()

                if not login or not password:
                    print(f"Row {row_num}: SKIP - empty login or password")
                    skipped += 1
                    continue

                user = db.query(User).filter(User.login == login).first()
                if not user:
                    print(f"Row {row_num}: SKIP - user '{login}' not found")
                    skipped += 1
                    continue

                user.password_hash = pwd_context.hash(password)
                report.append({
                    'login': login,
                    'password': password,
                })
                updated += 1
                print(f"Row {row_num}: OK - {login} password updated")

            db.commit()

            print(f"\n=== PASSWORD UPDATE REPORT ===")
            print(f"Updated: {updated}")
            print(f"Skipped: {skipped}")
            print(f"\n{'Login':<20} {'New Password':<20}")
            print("-" * 45)
            for r in report:
                print(f"{r['login']:<20} {r['password']:<20}")

            report_path = Path(csv_path).with_suffix('.report.txt')
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write("login,password\n")
                for r in report:
                    f.write(f"{r['login']},{r['password']}\n")
            print(f"\nReport saved to: {report_path}")

    except Exception as e:
        db.rollback()
        print(f"ERROR: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/update_passwords.py <csv_file>")
        sys.exit(1)
    update_passwords(sys.argv[1])