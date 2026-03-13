# import os
# import win32gui, win32con
# import json
#
# def open_app(core, executable):
#     os.startfile(executable)
#     core.say("Открываю")
#     return 'open'
#
# def close_app(core, process_name):
#     os.system(f'taskkill /f /im {process_name}.exe')
#     core.say("Закрываю")
#     return 'close'
#
# def minimize_app(core, window_title):
#     hwnd = None
#
#     def enum_handler(h, _):
#         nonlocal hwnd
#         if win32gui.IsWindowVisible(h):
#             title = win32gui.GetWindowText(h)
#             if window_title in title:
#                 hwnd = h
#
#     win32gui.EnumWindows(enum_handler, None)
#
#     if not hwnd:
#         core.say("Окно не найдено")
#         return 'not found'
#
#     win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)
#     core.say("Сворачиваю")
#     return 'minimize'
#
# def maximize_app(core, window_title):
#     hwnd = None
#
#     def enum_handler(h, _):
#         nonlocal hwnd
#         if win32gui.IsWindowVisible(h):
#             title = win32gui.GetWindowText(h)
#             if window_title in title:
#                 hwnd = h
#
#     win32gui.EnumWindows(enum_handler, None)
#
#     if not hwnd:
#         core.say("Окно не найдено")
#         return "not found"
#
#     win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
#     # win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
#     core.say("Разворачиваю")
#     return "maximize"
#
# def start(core):
#     manifest = {
#         "name": "Мои приложения",
#         "version": "1.0",
#         "commands": {
#             "открой|запусти": {},
#             "закрой|закрыть": {},
#             "сверни|свернуть": {},
#             "разверни|развернуть": {}
#         }
#     }
#
#     with open('apps.json', 'w', encoding='utf-8') as f:
#         commands_dict = {}
#         json.dump(commands_dict, f, ensure_ascii=False, indent=4)
#
#     for app_name, app_data in commands_dict.items():
#         keywords = "|".join(app_data['keywords'])
#
#         manifest["commands"]["открой|запусти"][keywords] = lambda core, phrase, ad=app_data: open_app(core, ad[
#             'executable'])
#         manifest["commands"]["закрой|закрыть"][keywords] = lambda core, phrase, ad=app_data: close_app(core, ad[
#             'process_name'])
#         manifest["commands"]["сверни|свернуть"][keywords] = lambda core, phrase, ad=app_data: minimize_app(core, ad[
#             'window_title'])
#         manifest["commands"]["разверни|развернуть"][keywords] = lambda core, phrase, ad=app_data: maximize_app(core, ad[
#             'window_title'])
#
#     return manifest
#
#
#
#
#
#
