from interface_json import NotesApp 
from PyQt5.QtWidgets import QApplication


if __name__ == "__main__":
    app = QApplication([])
    window = NotesApp()
    window.show()
    app.exec()

