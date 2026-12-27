from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtWidgets import QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import QSpinBox, QMessageBox

from database import Database


class ContactsWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.db = Database()
        self.loaded_phone = None

        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle('Contact Management')
        self.setGeometry(500, 200, 420, 300)

        self.first_name_label = QLabel('First Name', self)
        self.first_name_label.setGeometry(10, 20, 100, 30)

        self.first_name = QLineEdit('', self)
        self.first_name.setGeometry(110, 20, 150, 30)

        self.last_name_label = QLabel('Last Name', self)
        self.last_name_label.setGeometry(10, 70, 100, 30)

        self.last_name = QLineEdit('', self)
        self.last_name.setGeometry(110, 70, 150, 30)

        self.phone_label = QLabel('Phone', self)
        self.phone_label.setGeometry(10, 120, 100, 30)

        self.phone = QLineEdit('', self)
        self.phone.setGeometry(110, 120, 150, 30)

        self.age_label = QLabel('Age', self)
        self.age_label.setGeometry(10, 170, 100, 30)

        self.age = QSpinBox(self)
        self.age.setGeometry(110, 170, 150, 30)
        self.age.setMinimum(0)
        self.age.setMaximum(200)
        self.age.setValue(0)

        self.note_label = QLabel('To update a contact, search by phone first.', self)
        self.note_label.setGeometry(10, 205, 400, 25)

        self.search_button = QPushButton('Search By Phone', self)
        self.search_button.setGeometry(270, 120, 140, 30)
        self.search_button.clicked.connect(self.search_by_phone)

        self.add_button = QPushButton('Add', self)
        self.add_button.setGeometry(70, 240, 120, 30)
        self.add_button.clicked.connect(self.add_contact)

        self.update_button = QPushButton('Update', self)
        self.update_button.setGeometry(220, 240, 120, 30)
        self.update_button.clicked.connect(self.update_contact)

    def search_by_phone(self):
        phone = self.phone.text().strip()

        contact = self.db.get_contact(phone)

        if contact is None:
            self.loaded_phone = None
            self.first_name.clear()
            self.last_name.clear()
            self.age.setValue(0)

            QMessageBox.warning(
                self, 'Search', 'Contact not found'
            )
        else:
            self.first_name.setText(contact[1])
            self.last_name.setText(contact[2])
            self.phone.setText(contact[3])

            if contact[4] is None:
                self.age.setValue(0)
            else:
                self.age.setValue(contact[4])

            self.loaded_phone = contact[3]

    def add_contact(self):
        first_name = self.first_name.text().strip()
        last_name = self.last_name.text().strip()
        phone = self.phone.text().strip()
        age = self.age.value()

        if first_name == '' or last_name == '' or phone == '':
            QMessageBox.warning(
                self, 'Add Contact', 'Please fill all required fields'
            )
            return

        if age == 0:
            age = None

        success = self.db.add_contact(
            first_name, last_name, phone, age
        )

        if success:
            self.loaded_phone = None

            QMessageBox.information(
                self, 'Add Contact', 'Contact added successfully'
            )
        else:
            QMessageBox.warning(
                self, 'Add Contact', 'Contact already exists'
            )

    def update_contact(self):
        if self.loaded_phone is None:
            QMessageBox.warning(
                self, 'Update Contact', 'Search for a contact first'
            )
            return

        first_name = self.first_name.text().strip()
        last_name = self.last_name.text().strip()
        phone = self.phone.text().strip()
        age = self.age.value()

        if first_name == '' or last_name == '' or phone == '':
            QMessageBox.warning(
                self, 'Update Contact', 'Please fill all required fields'
            )
            return

        if age == -1:
            age = None

        success = self.db.update_contact(
            self.loaded_phone,
            first_name,
            last_name,
            phone,
            age
        )

        if success:
            self.loaded_phone = phone

            QMessageBox.information(
                self, 'Update Contact', 'Contact updated successfully'
            )
        else:
            QMessageBox.warning(
                self, 'Update Contact', 'Unable to update contact'
            )


if __name__ == '__main__':
    app = QApplication()
    window = ContactsWindow()
    window.show()
    app.exec()
    window.db.close()