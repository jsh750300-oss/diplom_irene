import win32gui, win32con
import json

def start(core):
    manifest = {
        "name": "Мои приложения",
        "version": "1.0",
        "commands": {
            "сверни": minimize_app,
            "восстанови|верни": restore_app,
            "сделай на весь экран|разверни": maximize_app,
            "уменьши": shrink_app

        }
    }
    return manifest

def get_title(core, phrase):
    with open('apps.json', 'r', encoding='utf-8') as f:
        commands_dict = json.load(f)

    for app_name, app_data in commands_dict.items():
        if phrase in app_data['keywords']:
            return app_data['window_title']

    core.say("Я не знаю такого приложения")
    return 'not_found'

def find_window(window_title):
    hwnd = None

    def enum_handler(h, _):
        nonlocal hwnd
        if win32gui.IsWindowVisible(h):
            title = win32gui.GetWindowText(h)
            if window_title in title:
                hwnd = h
                return False

    win32gui.EnumWindows(enum_handler, None)
    return hwnd

def is_minimized(hwnd):
    return win32gui.IsIconic(hwnd)

def is_maximized(hwnd):
    placement = win32gui.GetWindowPlacement(hwnd)
    return placement[1] == win32con.SW_MAXIMIZE

def minimize_app(core, phrase):
    window_title = get_title(core, phrase)
    hwnd = find_window(window_title)

    if not hwnd:
        core.say("Окно не найдено")
        return 'not found'
    
    if is_minimized(hwnd):
        core.say("Уже свернуто")
        return

    win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)
    core.say("Сворачиваю")
    return 'minimize'

def restore_app(core, phrase):
    window_title = get_title(core, phrase)
    hwnd = find_window(window_title)

    if not hwnd:
        core.say("Окно не найдено")
        return "not found"
    
    if not is_minimized(hwnd) and not is_maximized(hwnd):
        win32gui.SetForegroundWindow(hwnd)
        core.say("Окно уже открыто")
        return

    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    core.say("возвращаю")
    return "maximize"

def maximize_app(core, phrase):
    window_title = get_title(core, phrase)
    hwnd = find_window(window_title)

    if not hwnd:
        core.say("Окно не найдено")
        return "not found"
    
    if is_maximized(hwnd):
        win32gui.SetForegroundWindow(hwnd)
        core.say("Уже развернуто")
        return

    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    core.say("Разворачиваю")
    return "maximize"

def shrink_app(core, phrase):
    window_title = get_title(core, phrase)
    hwnd = find_window(window_title)

    if not hwnd:
        core.say("Окно не найдено")
        return

    win32gui.ShowWindow(hwnd, win32con.SW_SHOWNORMAL)
    core.say("Уменьшаю")

