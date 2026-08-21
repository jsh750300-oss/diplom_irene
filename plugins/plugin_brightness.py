import screen_brightness_control as sbc
from vacore import VACore
import utils.text_to_num as t2n

def start(core: VACore):
    manifest = { # возвращаем настройки плагина - словарь
        "name": "яркость экрана", 
        "version": "1.0",
        "require_online": False, # требует ли онлайн?

        "commands": { # набор скиллов. Фразы скилла разделены | . Если найдены - вызывается функция
            "сделай ярче|сделай поярче|увеличь яркость|ярче|поярче" : brightness_up,
            "сделай темнее|уменьши яркость|темнее" : brightness_down,
            "установи яркость|яркость" : set_brightness_percent
        }
    }
    return manifest

# Функция 1: Повышает яркость на 20%
def brightness_up(core, phrase:str):
    current_brightness = sbc.get_brightness(display=0)[0]  # получаем текущую яркость
    new_brightness = min(current_brightness + 20, 100)     # увеличиваем на 20%, но не больше 100
    sbc.set_brightness(new_brightness, display=0)

# Функция 2: Уменьшает яркость на 20%
def brightness_down(core, phrase:str):
    current_brightness = sbc.get_brightness(display=0)[0]  # получаем текущую яркость
    new_brightness = max(current_brightness - 20, 0)       # уменьшаем на 20%, но не меньше 0
    sbc.set_brightness(new_brightness, display=0)

# Функция 3: Устанавливает яркость на нужный процент
def set_brightness_percent(core, phrase:str):
    num = t2n.text2num(phrase)
    num = max(0, min(num, 100))  # ограничиваем значение от 0 до 100
    sbc.set_brightness(num, display=0)
