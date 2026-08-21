import os
import json

import time

import win32gui, win32con

from .plugin_move_window import get_title, find_window

def start(core):
    manifest = {
        "name": "Мои приложения",
        "version": "1.0",
        "commands": {
            "открой|запусти": open_app,
            "закрой": close_app
        }
    }
    return manifest

def open_app(core, phrase:str):
    
    with open('apps.json', 'r', encoding='utf-8') as f:
        commands_dict = json.load(f)

    for app_name, app_data in commands_dict.items():
        if phrase in app_data['keywords']:
            
            window_title = get_title(core, phrase)
            hwnd = find_window(window_title)

            if hwnd and app_data['process_name'].lower() in os.popen('tasklist').read().lower():
                win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
                win32gui.SetForegroundWindow(hwnd)
                core.say("Уже открыто")
                return

            os.startfile(app_data['executable'])
            core.say("Открываю")
            return 'open'

    core.say("Я не знаю такого приложения")
    # return 'not_found'

def close_app(core, phrase:str):
    with open('apps.json', 'r', encoding='utf-8') as f:
        commands_dict = json.load(f)

    for app_name, app_data in commands_dict.items():
        if phrase in app_data['keywords']:

            window_title = get_title(core, phrase)
            hwnd = find_window(window_title)

            if app_data['process_name'].lower() not in os.popen('tasklist').read().lower():
                core.say("Уже закрыто")
                return

            win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)
            core.say("Закрываю")
            return 'close'

    core.say("Я не знаю такого приложения")

#TODO: закрыть все, закрыть все кроме

