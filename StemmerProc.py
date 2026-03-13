import json
from nltk.stem.snowball import SnowballStemmer
import re

from vacore import VACore

from enum import Enum

class ParseState:
    P_CMDS = 1
    EXECUTING_APPS = 2
    P_APPS = 3
    EXECUTING_CMDS = 4
    NOTHING = 5


class StemmerProcessor:

    def __init__(self):
        self.stemmer = SnowballStemmer('russian')

        self.command_stem = {}
        self.app_stem = {}
        self.apps_data = {}

        self.core = VACore()
        self.core.init_with_plugins()

        self.load_apps('apps.json')
        self.build_stem()

    def load_apps(self, filepath='apps.json'):
        with open(filepath, 'r', encoding='utf-8') as f:
            self.apps_data = json.load(f)
    
    def build_stem(self):
        self.command_stem = {}
        self.app_stem = {}
        
        for cmd in self.core.commands.keys():
            alts = cmd.split('|')
            for alt in alts:
                words = alt.lower().split()
                stemmed_phrase = ' '.join([self.stemmer.stem(w) for w in words])
                self.command_stem[stemmed_phrase] = alt 
        
        for app_name, app_info in self.apps_data.items():
            keywords = app_info.get('keywords', [])
            for word in keywords:
                stem = self.stemmer.stem(word.lower())
                self.app_stem[stem] = word
    
    def parse_norm(self, text: str):
        text_lower = text.lower()
        text_lower = re.sub(r'[^\w\s]', '', text_lower)
        words = text_lower.split()

        if words[0] in self.core.voiceAssNames:
        
            name = words[0]
            word = words[1:]

            actions = []
            
            for w in word:
                stem = self.stemmer.stem(w)

                if stem in self.command_stem:
                    cmd = self.command_stem[stem]
                    if ('c', cmd) not in actions:
                        actions.append(('c', cmd))

                if stem in self.app_stem:
                    app = self.app_stem[stem]
                    if ('a', app) not in actions:
                        actions.append(('a', app))

            cur_c = []
            cur_a = []
            state = ParseState.NOTHING

            for type, val in actions:
                if type == 'a':
                    match state:
                        case ParseState.NOTHING:
                            state = ParseState.P_APPS
                            cur_a.append(val)
                        case ParseState.P_APPS:
                            cur_a.append(val)
                        case ParseState.P_CMDS:
                            state = ParseState.EXECUTING_APPS
                            for cmd in cur_c:
                                res = ' '.join([name, cmd, val])
                                self.core.run_input_str(res)
                        case ParseState.EXECUTING_APPS:
                            for cmd in cur_c:
                                res = ' '.join([name, cmd, val])
                                self.core.run_input_str(res)
                        case ParseState.EXECUTING_CMDS:
                            state = ParseState.P_APPS
                            cur_a = []
                            cur_a.append(val)

                if type == 'c':
                    match state:
                        case ParseState.NOTHING:
                            state = ParseState.P_CMDS
                            cur_c.append(val)
                        case ParseState.P_CMDS:
                            cur_c.append(val)
                        case ParseState.P_APPS:
                            state = ParseState.EXECUTING_CMDS
                            for app in cur_a:
                                res = ' '.join([name, val, app])
                                self.core.run_input_str(res)
                        case ParseState.EXECUTING_CMDS:
                            for app in cur_a:
                                res = ' '.join([name, val, app])
                                self.core.run_input_str(res)
                        case ParseState.EXECUTING_APPS:
                            state = ParseState.P_CMDS
                            cur_c = []
                            cur_c.append(val)

                        
            self.core._update_timers()


