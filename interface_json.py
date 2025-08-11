from PyQt5.QtWidgets import (QApplication, QListWidget, QWidget, QVBoxLayout,QHBoxLayout, 
                               QLabel,QTextEdit, QPushButton,QLineEdit,QInputDialog,QFileDialog)
from PyQt5.QtCore import Qt
import notes_json as notes
import os

class NotesApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("умные заметки")
        self.resize(800, 800)
        self.text_editor = QTextEdit()
        self.layout_main = QHBoxLayout()
        self.setLayout(self.layout_main)
        self.layout_main.addWidget(self.text_editor,stretch=3)
        self.label_notelist = QLabel("список заметок")
        self.layout_controll = QVBoxLayout()
        self.layout_main.addLayout(self.layout_controll,stretch=2)
        self.layout_controll.addWidget(self.label_notelist) 
        self.list_notes = QListWidget()
        self.layout_controll.addWidget(self.list_notes)
        self.layout_buttons = QHBoxLayout()
        self.layout_controll.addLayout(self.layout_buttons)
        self.button_create = QPushButton("создать заметку")
        self.button_delete = QPushButton("удалить заметку")
        self.button_save = QPushButton("сохранить заметку")
        self.layout_buttons.addWidget(self.button_create)
        self.layout_buttons.addWidget(self.button_delete)
        self.layout_controll.addWidget(self.button_save)
        self.label_tag = QLabel("список тегов")
        self.layout_controll.addWidget(self.label_tag)
        self.list_tags = QListWidget()
        self.layout_controll.addWidget(self.list_tags)
        self.line_tag = QLineEdit()
        self.line_tag.setPlaceholderText("введите тег")
        self.layout_controll.addWidget(self.line_tag)
        self.layout_tag = QHBoxLayout()
        self.layout_controll.addLayout(self.layout_tag)
        self.button_add_tag = QPushButton("добавить тег")
        self.button_delete_tag = QPushButton("удалить тег")
        self.button_search = QPushButton("поиск по тегу")
        self.layout_tag.addWidget(self.button_add_tag)
        self.layout_tag.addWidget(self.button_delete_tag)
        self.layout_controll.addWidget(self.button_search) 

        self.button_create.clicked.connect(self.Create_note)
        self.list_notes.itemClicked.connect(self.SetLoadedText)
        self.button_save.clicked.connect(self.SaveNote)
        self.button_delete.clicked.connect(self.DeleteNote)

        self.SetLoadedNotesList()
        
    def DeleteNote(self):
        if len(self.list_notes.selectedItems()) == 0:
            return
        file_name = self.list_notes.selectedItems()[0].text()
        notes.delete_note(file_name)
        self.text_editor.clear()
        self.SetLoadedNotesList()

    def SaveNote(self):
        if len(self.list_notes.selectedItems()) == 0:
            return
        file_name = self.list_notes.selectedItems()[0].text()
        text = self.text_editor.toPlainText()
        notes.save_note(file_name,text)

    
    def SetLoadedNotesList(self):
        self.list_notes.clear()
        loadedNotes = notes.note_list()
        for i in loadedNotes:
            self.list_notes.addItem(i)

    def SetLoadedText(self) :
        if len(self.list_notes.selectedItems()) == 0:
            return
        file_name = self.list_notes.selectedItems()[0].text()
        self.text_editor.setText(notes.load_note(file_name))

    def Create_note(self):
        name, done =QInputDialog.getText(
        self, 'создание заметки', 'имя заметки:') 
        if done :
            notes.save_note(name,"введите текст ")
            self.SetLoadedNotesList()
            item = self.list_notes.item(self.list_notes.count()-1)
            self.list_notes.setCurrentItem(item)
            self.SetLoadedText()








        