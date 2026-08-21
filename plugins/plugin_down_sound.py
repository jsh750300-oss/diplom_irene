import os
from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
from ctypes import cast, POINTER
import time
from vacore import VACore

current = {}

def start(core:VACore):
    manifest = {
        "name": "понижение громкости", 
        "version": "1.0",
        "require_online": False,

        "down_sound": {
            "down_level": (set_other_apps_volume),
            "restore_level": (restore_applications_volume)
        },
    }
    return manifest

def set_other_apps_volume(level: float = 0.1):
    global current

    sessions = AudioUtilities.GetAllSessions()
    
    my_pid = os.getpid()  

    for session in sessions:
        try:
            if not session.Process:
                continue

            pid = session.Process.pid

            if pid == my_pid:
                continue

            volume = cast(session.SimpleAudioVolume, POINTER(ISimpleAudioVolume))
            current_level = volume.GetMasterVolume()

            if pid not in current:
                current[pid] = current_level

            if current_level > level:
                volume.SetMasterVolume(level, None)
        except Exception:
            continue 

def restore_applications_volume():
    global current

    if not current:
        return

    sessions = AudioUtilities.GetAllSessions()
    
    for session in sessions:
        try:
            if not session.Process:
                continue

            pid = session.Process.pid

            if pid == os.getpid():
                continue

            if pid in current:
                volume = cast(session.SimpleAudioVolume, POINTER(ISimpleAudioVolume))
                volume.SetMasterVolume(current[pid], None)
        except Exception:
            continue
    
    current.clear()  

