import json
from nltk.stem.snowball import SnowballStemmer

from vacore import VACore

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
        
    def split_commands(self, text: str):
        words = text.split()

        found = False
        for s_cmd, o_cmd in self.command_stem.items():
            for word in words:
                if word.startswith(s_cmd):
                    text = text.replace(word, o_cmd)   
                    found = True

        if not found: return text

        for s_app, o_app in self.app_stem.items():
            for word in words:
                if word.startswith(s_app):
                    text = text.replace(word, o_app)
            

        return text

    def get_str(self, text: str):
        for name in self.core.voiceAssNames:
            str_without_name = ""
            if name in text:
                str_without_name = text.replace(name, "").strip()
                if str_without_name == "":
                    self.core.say("слушаю вас")
                    self.core.context_set(self.core.commands)
                    
                    return
           
        text = self.split_commands(text)
        self.core.run_input_str(text)
           
                
            
    

    



