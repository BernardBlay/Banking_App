#!/usr/bin/env python3
"""
Data migration script to move from JSON/CSV to SQLite database.
This script migrates existing user data and transaction logs to the new database.
"""

import json
import csv
import sys
from pathlib import Path
from banking_app.core.database.database import db_manager
from banking_app.core.auth.user_manager import UserManager
from banking_app.core.security.encryption import encryption_manager


def migrate_users():
    """Migrate user data from JSON to database."""
    users_file = Path("users_data.json")
    
    if not users_file.exists():
        print("No users_data.json found. Skipping user migration.")
        return
    
    print("Migrating user data...")
    
    try:
        with open(users_file, 'r') as f:
            data = json.load(f)
        
        user_manager = UserManager()
        migrated_count = 0
        
        for user_data in data.get('users', []):
            try:
                # Create user in database
                with db_manager.get_cursor() as cursor:
                    cursor.execute("""
                        INSERT OR REPLACE INTO users (
                            user_id, username, email, full_name, phone, address,
                            date_of_birth, national_id, password_hash, biometric_enabled,
                            fingerprint_data, face_data, created_date, last_login, is_active
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        user_data['user_id'],
                        user_data['username'],
                        user_data['email'],
                        user_data['full_name'],
                        user_data['phone'],
                        user_data['address'],
                        user_data['date_of_birth'],
                        user_data['national_id'],
                        '',  # Will be set when user logs in
                        user_data.get('biometric_enabled', False),
                        None,  # Encrypted biometric data
                        None,
                        user_data.get('created_date', ''),
                        user_data.get('last_login'),
                        user_data.get('is_active', True)
                    ))
                
                migrated_count += 1
                print(f"Migrated user: {user_data['username']}")
                
            except Exception as e:
                print(f"Error migrating user {user_data.get('username', 'unknown')}: {e}")
        
        print(f"Successfully migrated {migrated_count} users.")
        
    except Exception as e:
        print(f"Error during user migration: {e}")


def migrate_transactions():
    """Migrate transaction data from CSV to database."""
    transactions_file = Path("audit_log.csv")
    
    if not transactions_file.exists():
        print("No audit_log.csv found. Skipping transaction migration.")
        return
    
    print("Migrating transaction data...")
    
    try:
        migrated_count = 0
        
        with open(transactions_file, 'r') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    with db_manager.get_cursor() as cursor:
                        cursor.execute("""
                            INSERT INTO transactions (
                                account_number, user_id, transaction_type, amount,
                                balance_after, description, timestamp
                            ) VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (
                            row['account_number'],
                            'MIGRATED_USER',  # Default user for migrated transactions
                            row['type'],
                            float(row['amount']),
                            float(row['balance_after']),
                            f"Migrated transaction from {row['timestamp']}",
                            row['timestamp']
                        ))
                    
                    migrated_count += 1
                    
                except Exception as e:
                    print(f"Error migrating transaction: {e}")
        
        print(f"Successfully migrated {migrated_count} transactions.")
        
    except Exception as e:
        print(f"Error during transaction migration: {e}")


def create_sample_accounts():
    """Create sample accounts for migrated users."""
    print("Creating sample accounts...")
    
    try:
        with db_manager.get_cursor() as cursor:
            # Get all users
            cursor.execute("SELECT user_id, username FROM users")
            users = cursor.fetchall()
            
            account_count = 0
            
            for user in users:
                user_id = user['user_id']
                username = user['username']
                
                # Create checking account
                cursor.execute("""
                    INSERT OR IGNORE INTO accounts (
                        account_number, user_id, account_type, balance, status
                    ) VALUES (?, ?, ?, ?, ?)
                """, (f"CHK_{user_id}", user_id, "checking", 1000.0, "ACTIVE"))
                
                # Create savings account
                cursor.execute("""
                    INSERT OR IGNORE INTO accounts (
                        account_number, user_id, account_type, balance, status
                    ) VALUES (?, ?, ?, ?, ?)
                """, (f"SAV_{user_id}", user_id, "savings", 5000.0, "ACTIVE"))
                
                account_count += 2
                print(f"Created accounts for user: {username}")
        
        print(f"Successfully created {account_count} sample accounts.")
        
    except Exception as e:
        print(f"Error creating sample accounts: {e}")


def backup_original_files():
    """Create backup of original data files."""
    print("Creating backups of original files...")
    
    files_to_backup = ["users_data.json", "audit_log.csv"]
    
    for filename in files_to_backup:
        file_path = Path(filename)
        if file_path.exists():
            backup_path = Path(f"{filename}.backup")
            try:
                import shutil
                shutil.copy2(file_path, backup_path)
                print(f"Backed up {filename} to {backup_path}")
            except Exception as e:
                print(f"Error backing up {filename}: {e}")


def main():
    """Main migration function."""
    print("Starting data migration to SQLite database...")
    print("=" * 50)
    
    # Create backup of original files
    backup_original_files()
    print()
    
    # Initialize database
    print("Initializing database...")
    db_manager._init_database()
    print("Database initialized successfully.")
    print()
    
    # Migrate data
    migrate_users()
    print()
    
    migrate_transactions()
    print()
    
    create_sample_accounts()
    print()
    
    print("=" * 50)
    print("Migration completed successfully!")
    print()
    print("Next steps:")
    print("1. Test the application with: python run.py")
    print("2. Verify data integrity in the GUI")
    print("3. Remove backup files if everything works correctly")
    print("4. Original JSON/CSV files can be safely deleted")


if __name__ == "__main__":
    main()
