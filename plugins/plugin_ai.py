from ollama import chat
import mss
from PIL import Image
import io
import base64
import os
import time
from vacore import VACore

modname = os.path.basename(__file__)[:-3]

def start(core:VACore):
    manifest = { 
        "name": "нейросеть", 
        "version": "1.0",
        "require_online": False, # требует ли онлайн?

        "default_options": {
            "model": "",
            "vision": False,
            "is_active": False,
            "prompt": "Ты - голосовой ассистент. Отвечай кратко и по существу. Не используй markdown в ответе.",
            "temperature": 0.3,
            "max_tokens": 300
        },

        "commands": { # набор скиллов. Фразы скилла разделены | . Если найдены - вызывается функция
            "нейросеть|скажи": parse,
            "посмотри на экран|что на экране|экран|посмотри": vision_parse
        }
    }
    return manifest

def start_with_options(core:VACore, manifest:dict):

    options = manifest["options"]

    if not options["is_active"]:
        manifest["commands"] = {}
    return manifest
    
    
def get_screen():

    with mss.MSS() as sct:
        print("делаю скриншот")
        screenshot = sct.grab(sct.monitors[0])          # весь основной монитор
        img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")

        max_size = (1920, 1024)  # Максимальная ширина и высота
        img.thumbnail(max_size, Image.Resampling.LANCZOS)

        print("обрабатываю")
        img_bytes = io.BytesIO()
        img.save(img_bytes, format="JPEG", quality=85)
        img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    return img_base64

def parse(core:VACore, phrase:str):
    options = core.plugin_options(modname)

    if options["model"] == "":
        core.play_voice_assistant_speech("Нужно указать модель в настройках плагина")
        return

    messages = [
        {
            'role': 'user',
            'content': f'{phrase}. Не используй markdown в ответе. Отвечай кратко и по существу.',
        },
    ]

    core.say("думаю над ответом")
    start = time.perf_counter()
    response = chat(
        model=options["model"], 
        messages=messages)

    # Выводим полученный ответ
    end = time.perf_counter()
    print(f"Время обработки: {end - start:.2f} сек")
    core.say(response['message']['content'])

def vision_parse(core:VACore, phrase:str):
    options = core.plugin_options(modname)

    if options["vision"] == False:
        core.say("У вас отключено зрение в настройках плагина")
        return
    
    if options["model"] == "":
        core.say("Нужно указать модель в настройках плагина")
        return

    img_base64 = get_screen()

    messages = [
        {
            'role': 'user',
            'content': f'ответь на вопрос пользователя, основываясь на том, что изображено на картинке: {phrase}. Не используй markdown в ответе. Отвечай кратко и по существу.',
            'images':[img_base64],
        },
    ]

    core.say("думаю")
    # Отправляем запрос модели
    response = chat(
        model=options["model"], 
        messages=messages,
        temperature=options["temperature"],
        stream=True)

    # Выводим полученный ответ
    core.say(response['message']['content'])

