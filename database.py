import sqlite3


class Database:
    def __init__(self, filename='contacts.db'):
        self.con = sqlite3.connect(filename)

    def get_contact(self, phone):
        cur = self.con.execute(
            'SELECT * FROM Contacts WHERE phone = ?', (phone,)
        )
        return cur.fetchone()

    def contact_exists(self, phone):
        return self.get_contact(phone) is not None

    def add_contact(self, first_name, last_name, phone, age=None):
        if self.contact_exists(phone):
            return False

        with self.con:
            self.con.execute(
                'INSERT INTO Contacts (first_name, last_name, phone, age) VALUES (?, ?, ?, ?)',
                (first_name, last_name, phone, age)
            )
        return True

    def update_contact(self, old_phone, first_name, last_name, phone, age=None):
        if not self.contact_exists(old_phone):
            return False

        if phone != old_phone and self.contact_exists(phone):
            return False

        with self.con:
            self.con.execute(
                'UPDATE Contacts SET first_name = ?, last_name = ?, phone = ?, age = ? WHERE phone = ?',
                (first_name, last_name, phone, age, old_phone)
            )
        return True

    def close(self):
        self.con.close()