"""Database client for verifying contact-form submissions.

NOTE: no access to the real Customer.PotentialCustomers database was
available for this task, so this uses a local SQLite database with the
schema given in the assignment PDF, to demonstrate the "blind DB check"
logic. Swapping to the real database only requires changing the
connection string here to a real SQLAlchemy/DB-API connection — the
query logic below does not change.

NOTE on cust_role: the assignment's DB schema includes a cust_role
column, but the icewarp.com contact form has no corresponding
role/position field. Since this can't be filled from the form, it's
recorded as a fixed placeholder value ("N/A") rather than guessed.
"""

import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parent / "schema.sql"
DB_PATH = Path(__file__).resolve().parent / "potential_customers.db"

UNMAPPED_ROLE_PLACEHOLDER = "N/A"


@dataclass(frozen=True)
class CustomerRecord:
    """Represents one row of the PotentialCustomers table.

    Attributes:
        cust_id: auto-generated customer id (integer).
        cust_name: contact's full name (text).
        cust_email: contact's email address (text).
        cust_contact_date: ISO-8601 timestamp of submission (text/datetime).
        cust_no_users: number of users the company has (integer).
        cust_phone_no: contact's phone number (text).
        cust_role: contact's role/position — placeholder, see module note (text).
        cust_country: two-letter country code (text).
    """

    cust_id: int
    cust_name: str
    cust_email: str
    cust_contact_date: str
    cust_no_users: int
    cust_phone_no: str
    cust_role: str
    cust_country: str


class CustomerDbClient:
    """Client for inserting and verifying PotentialCustomers records."""

    def __init__(self, db_path: Path = DB_PATH) -> None:
        """Connects to the SQLite database, creating the schema if needed.

        Args:
            db_path: path to the SQLite database file.
        """
        self._connection = sqlite3.connect(db_path)
        self._connection.row_factory = sqlite3.Row
        self._connection.executescript(SCHEMA_PATH.read_text())

    def insert_submission(
        self,
        cust_name: str,
        cust_email: str,
        cust_no_users: int,
        cust_phone_no: str,
        cust_country: str,
    ) -> int:
        """Inserts a new customer record, simulating what the contact
        form submission would write to the real database.

        Args:
            cust_name: contact's full name.
            cust_email: contact's email address.
            cust_no_users: number of users the company has.
            cust_phone_no: contact's phone number.
            cust_country: two-letter country code.

        Returns:
            int: the generated cust_id for this record.
        """
        cursor = self._connection.execute(
            """
            INSERT INTO PotentialCustomers
                (cust_name, cust_email, cust_contact_date, cust_no_users,
                 cust_phone_no, cust_role, cust_country)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                cust_name,
                cust_email,
                datetime.now(timezone.utc).isoformat(),
                cust_no_users,
                cust_phone_no,
                UNMAPPED_ROLE_PLACEHOLDER,
                cust_country,
            ),
        )
        self._connection.commit()
        return cursor.lastrowid

    def get_by_email(self, cust_email: str) -> CustomerRecord | None:
        """Fetches the most recent record matching the given email.

        Args:
            cust_email: email address to search for.

        Returns:
            CustomerRecord | None: the matching record, or None if not found.
        """
        row = self._connection.execute(
            "SELECT * FROM PotentialCustomers WHERE cust_email = ? ORDER BY cust_id DESC LIMIT 1",
            (cust_email,),
        ).fetchone()
        return CustomerRecord(**dict(row)) if row else None

    def close(self) -> None:
        """Closes the database connection."""
        self._connection.close()