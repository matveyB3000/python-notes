import os 
import json

file_path = os.path.join(os.getcwd(),"notes.json")
notes = {}


def save_note(file_name, text) :
    notes[file_name] = text
    save_json()
    print("заметка сохранена",file_name)

def load_note(file_name)->str:
    text = notes[file_name]
    print("заметка загружена",file_path)
    return text

def note_list():
    global notes
    if not os.path.exists(file_path):
        save_json()
    with open(file_path,"r",encoding="utf-8") as file:
        notes = json.load(file)
        return notes.keys()

def delete_note(file_name):
    del notes[file_name]
    save_json()
    

def save_json():
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(notes,file)
