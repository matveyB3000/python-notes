import os

path = os.path.join(os.getcwd(),"notes")

def save_note(file_name, text) :
    if not file_name.endswith(".txt"):
        file_name = file_name + ".txt"
    file_path = os.path.join(path,file_name)
    with open (file_path,"w",encoding="utf-8") as file:
        file.write(text)
        print("заметка сохранена",file_name)

def load_note(file_name)->str:
    file_path = os.path.join(path,file_name)
    with open (file_path,"r",encoding="utf-8") as file:
        text = file.read()
        print("заметка загружена",file_path)
        return text

def note_list():
    try:
        files = [f for f in os.listdir(path) if f.endswith(".txt")]

        return files
    except Exception as e:
        print(f"Ошибка при получении списка файлов: {e}")
        return None

def delete_note(file_name):
    file_path = os.path.join(path,file_name)
    if os.path.exists(file_path):
        os.remove(file_path)







