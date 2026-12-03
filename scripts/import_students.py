#!/usr/bin/env python3
"""
Массовый импорт студентов из CSV.
Обязательные колонки: login, full_name, password
Опциональные: email, group
"""
import csv
import sys
import string
import secrets
from pathlib import Path

# Добавляем путь к приложению
sys.path.insert(0, str(Path(__file__).parent.parent))

from database import SessionLocal
from models import User, Role, UserRole
from passlib.context import CryptContext

# Используем pbkdf2_sha256 (совместимо с существующими хешами в БД) вместо bcrypt
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def import_students(csv_path: str):
    db = SessionLocal()
    try:
        student_role = db.query(Role).filter(Role.code == 'student').first()
        if not student_role:
            print("ERROR: Role 'student' not found")
            return

        with open(csv_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            required = {'login', 'full_name', 'password'}
            if not required.issubset(reader.fieldnames):
                print(f"ERROR: CSV must contain columns: {required}")
                print(f"Found: {reader.fieldnames}")
                return

            created = 0
            skipped = 0
            report = []

            for row_num, row in enumerate(reader, start=2):
                login = row['login'].strip()
                full_name = row['full_name'].strip()
                password = row['password'].strip()
                email = row.get('email', '').strip() or None
                group = row.get('group', '').strip() or None

                if not login or not full_name or not password:
                    print(f"Row {row_num}: SKIP - empty login, full_name or password")
                    skipped += 1
                    continue

                if db.query(User).filter(User.login == login).first():
                    print(f"Row {row_num}: SKIP - login '{login}' already exists")
                    skipped += 1
                    continue

                # Создаём пользователя
                user = User(
                    login=login,
                    password_hash=pwd_context.hash(password),
                    full_name=full_name,
                    email=email or None,
                    is_active=True,
                )
                db.add(user)
                db.flush()

                db.add(UserRole(user_id=user.id, role_id=student_role.id))

                report.append({
                    'login': login,
                    'password': password,
                    'full_name': full_name,
                    'email': email or '-',
                })
                created += 1
                print(f"Row {row_num}: OK - {login}")

            db.commit()

            # Отчёт
            print(f"\n=== IMPORT REPORT ===")
            print(f"Created: {created}")
            print(f"Skipped: {skipped}")
            print(f"\n{'Login':<20} {'Password':<20} {'Name':<30} {'Email'}")
            print("-" * 80)
            for r in report:
                print(f"{r['login']:<20} {r['password']:<20} {r['full_name']:<30} {r['email']}")

            # Сохраняем отчёт
            report_path = Path(csv_path).with_suffix('.report.txt')
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write("login,password,full_name,email\n")
                for r in report:
                    f.write(f"{r['login']},{r['password']},{r['full_name']},{r['email']}\n")
            print(f"\nReport saved to: {report_path}")

    except Exception as e:
        db.rollback()
        print(f"ERROR: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/import_students.py <csv_file>")
        sys.exit(1)
    import_students(sys.argv[1])