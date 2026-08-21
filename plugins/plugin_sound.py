from pycaw.pycaw import AudioUtilities
from vacore import VACore
import utils.text_to_num as t2n

device = AudioUtilities.GetSpeakers()
volume = device.EndpointVolume

def start(core: VACore):
    manifest = { # возвращаем настройки плагина - словарь
        "name": "звук", 
        "version": "1.0",
        "require_online": False, # требует ли онлайн?

        "commands": { # набор скиллов. Фразы скилла разделены | . Если найдены - вызывается функция
            "отключи звук|выключи звук" : mute,
            "верни звук|включи звук" : unmute,
            "сделай громче|громче" : volume_up,
            "сделай тише|тише" : volume_down,
            "громкость|звук" : get_volume
        }
    }
    return manifest

def mute(core, phrase:str):
    volume.SetMute(1, None)

def unmute(core, phrase:str):
    volume.SetMute(0, None)

def volume_up(core, phrase:str):
    current = volume.GetMasterVolumeLevelScalar()
    new_volume = min(current + 0.1, 1.0)
    volume.SetMasterVolumeLevelScalar(new_volume, None)

def volume_down(core, phrase:str):
    current = volume.GetMasterVolumeLevelScalar()
    new_volume = max(current - 0.1, 0.0)
    volume.SetMasterVolumeLevelScalar(new_volume, None)

def get_volume(core, phrase:str):
    num = t2n.text2num(phrase)/100
    num = max(0, min(num, 1.0))  # ограничиваем значение от 0 до 1.0
    volume.SetMasterVolumeLevelScalar(num, None)

    