import webbrowser
from vacore import VACore

def start(core: VACore):
    manifest = { # возвращаем настройки плагина - словарь
        "name": "звук", 
        "version": "1.0",
        "require_online": True, # требует ли онлайн?

        "commands": { # набор скиллов. Фразы скилла разделены | . Если найдены - вызывается функция
           "найди" : search
        }
    }
    return manifest

def search(core, phrase: str):
    # Открывает браузер и передает ему ваши слова
    query = phrase.replace(" ", "+")
    webbrowser.get('C:/Program Files/Google/Chrome/Application/chrome.exe %s').open(f"google.com/search?q={query}")



