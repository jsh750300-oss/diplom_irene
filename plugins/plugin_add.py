import json
import os
import win32gui
import win32process
import psutil

def start(core):
    manifest = {
        "name": "Мои приложения",
        "version": "1.0",
        "commands": {
            "добавь приложение|добавь": register_active_app,
            "удали приложение|удали": remove_app
        }
    }
    return manifest

def load_apps():
    if not os.path.exists('apps.json'):
        return {}

    with open('apps.json', 'r', encoding='utf-8') as f:
        commands_dict = json.load(f)
        return commands_dict


def save_apps(data):
    with open('apps.json', "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def clean_title(title):
    if ' ' in title: return title.split(' ')[-1].strip()
    return title.strip()

def get_active_app_info():
    hwnd = win32gui.GetForegroundWindow()

    if not hwnd:
        return None

    window_title = win32gui.GetWindowText(hwnd)
    _, pid = win32process.GetWindowThreadProcessId(hwnd)

    process = psutil.Process(pid)

    return {
        "executable": process.exe(),
        "process_name": process.name(),
        "window_title": clean_title(window_title)
    }

def register_active_app(core, phrase):
    apps = load_apps()
    info = get_active_app_info()
    if not info:
        core.say("Не удалось получить активное окно")
        return "error"
#TODO: добавить проверку ключевого слова в других приложениях
    if info["window_title"] in apps:
        if phrase in apps[info["window_title"]]["keywords"]:
            core.say("Такое приложение уже существует")
            return "exists"
        else: 
            apps[info["window_title"]]["keywords"].append(phrase)
            save_apps(apps)
            core.say(f"К приложению {info['window_title']} добавлено ключевое слово {phrase}")
            return "keyword_added"

    apps[info["window_title"]] = {
        "keywords": [phrase],
        "executable": info["executable"],
        "process_name": info["process_name"],
        "window_title": info["window_title"]
    }
    save_apps(apps)
    core.say(f"Приложение {phrase} добавлено")

def remove_app(core, phrase):
    apps = load_apps()

    if phrase not in apps:
        core.say("Такое приложение не найдено")
        return "not_found"

    del apps[phrase]
    save_apps(apps)

    core.say(f"Приложение {phrase} удалено")
    #return "removed"
