import json
from app.db.session import get_connection

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT,
                is_active BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS loan_applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                details TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'SUBMITTED',
                submission_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS account_applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                phone TEXT NOT NULL,
                details TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'SUBMITTED',
                submission_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
    

def save_loan(user_id: str, details: str, status: str = "SUBMITTED") -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO loan_applications (user_id, details, status)
            VALUES (?, ?, ?)
            """,
            (user_id, details, status),
        )
        conn.commit()
        return cur.lastrowid
    
def get_loans_by_user(user_id: str) -> list[dict]:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, details, status, submission_date
            FROM loan_applications
            WHERE user_id = ?
            ORDER BY submission_date DESC
            """,
            (user_id,),
        )

        rows = cur.fetchall()

        return [
            {
                "loan_id": f"sub{row[0]:07d}",
                "details": row[1],
                "status": row[2],
                "submission_date": row[3],
            }
            for row in rows
        ]

def save_application(phone: str, details: str, status: str = "SUBMITTED") -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        details_json = json.dumps(details)
        cur.execute(
            """
            INSERT INTO account_applications (phone, details, status)
            VALUES (?, ?, ?)
            """,
            (phone, details_json, status),
        )
        conn.commit()
        return cur.lastrowid
    
def get_application_by_user(phone: str) -> list[dict]:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, details, status, submission_date
            FROM account_applications
            WHERE phone = ?
            ORDER BY submission_date DESC
            """,
            (phone,),
        )

        rows = cur.fetchall()

        return [
            {
                "application_id": f"sub_ac{row[0]:07d}",
                "details": row[1],
                "status": row[2],
                "submission_date": row[3],
            }
            for row in rows
        ]
    
def get_active_account_app(phone: str) -> list[dict]:
    with get_connection() as conn:
        cur = conn.cursor()
        # We look for any application that isn't finalized (Completed/Rejected)
        cur.execute(
            """
            SELECT id, details, status, submission_date
            FROM account_applications
            WHERE phone = ? AND status NOT IN ('COMPLETED', 'REJECTED', 'CANCELLED')
            ORDER BY submission_date DESC
            """,
            (phone,),
        )
        rows = cur.fetchall()
        return [
            {
                "application_id": f"sub_ac{row[0]:07d}",
                "details": row[1],
                "status": row[2],
                "submission_date": row[3],
            }
            for row in rows
        ]

def delete_user_by_email(email:str)->bool:
    """Delete user by email"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            DELETE FROM users
            WHERE email = ?
            """,
            (email,),
        )
        conn.commit()
        return cur.rowcount > 0

# User Management Functions

def create_user(email: str, username: str, password_hash: str, full_name: str = None) -> dict:
    """Create a new user"""
    with get_connection() as conn:
        cur = conn.cursor()
        try:
            cur.execute(
                """
                INSERT INTO users (email, username, password_hash, full_name)
                VALUES (?, ?, ?, ?)
                """,
                (email, username, password_hash, full_name),
            )
            conn.commit()
            return {
                "id": cur.lastrowid,
                "email": email,
                "username": username,
                "full_name": full_name,
                "is_active": True
            }
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error creating user: {str(e)}")

def get_user_by_email(email: str) -> dict | None:
    """Get user by email"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, email, username, password_hash, full_name, is_active, created_at
            FROM users
            WHERE email = ?
            """,
            (email,),
        )
        row = cur.fetchone()
        if row:
            return {
                "id": row[0],
                "email": row[1],
                "username": row[2],
                "password_hash": row[3],
                "full_name": row[4],
                "is_active": row[5],
                "created_at": row[6]
            }
        return None

def get_user_by_username(username: str) -> dict | None:
    """Get user by username"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, email, username, password_hash, full_name, is_active, created_at
            FROM users
            WHERE username = ?
            """,
            (username,),
        )
        row = cur.fetchone()
        if row:
            return {
                "id": row[0],
                "email": row[1],
                "username": row[2],
                "password_hash": row[3],
                "full_name": row[4],
                "is_active": row[5],
                "created_at": row[6]
            }
        return None

def get_user_by_id(user_id: int) -> dict | None:
    """Get user by id"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, email, username, password_hash, full_name, is_active, created_at
            FROM users
            WHERE id = ?
            """,
            (user_id,),
        )
        row = cur.fetchone()
        if row:
            return {
                "id": row[0],
                "email": row[1],
                "username": row[2],
                "password_hash": row[3],
                "full_name": row[4],
                "is_active": row[5],
                "created_at": row[6]
            }
        return None
    
def get_all_users_from_db()-> list[dict]:
    """Fetch all users from the database"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, email, username, password_hash, full_name, is_active, created_at
            FROM users
            """
        )
        rows = cur.fetchall()
        return [
            {
                "id": row[0],
                "email": row[1],
                "username": row[2],
                "password_hash": row[3],
                "full_name": row[4],
                "is_active": row[5],
                "created_at": row[6]
            }
            for row in rows
        ]