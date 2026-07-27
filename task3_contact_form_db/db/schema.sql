CREATE TABLE IF NOT EXISTS PotentialCustomers (
    cust_id INTEGER PRIMARY KEY AUTOINCREMENT,
    cust_name TEXT NOT NULL,
    cust_email TEXT NOT NULL,
    cust_contact_date DATETIME NOT NULL,
    cust_no_users INTEGER NOT NULL,
    cust_phone_no TEXT NOT NULL,
    cust_role TEXT NOT NULL,
    cust_country TEXT NOT NULL
);