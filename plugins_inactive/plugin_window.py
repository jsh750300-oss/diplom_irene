    # def parse_norm(self, text: str):
    #     text_lower = text.lower()
    #     text_lower = re.sub(r'[^\w\s]', '', text_lower)
    #     words = text_lower.split()

    #     if words[0] in self.core.voiceAssNames:
        
    #         name = words[0]
    #         word = words[1:]

    #         actions = []
            
    #         for w in word:
    #             stem = self.stemmer.stem(w)

    #             if stem in self.command_stem:
    #                 cmd = self.command_stem[stem]
    #                 if ('c', cmd) not in actions:
    #                     actions.append(('c', cmd))

    #             if stem in self.app_stem:
    #                 app = self.app_stem[stem]
    #                 if ('a', app) not in actions:
    #                     actions.append(('a', app))

    #         cur_c = []
    #         cur_a = []
    #         state = ParseState.NOTHING

    #         for type, val in actions:
    #             if type == 'a':
    #                 match state:
    #                     case ParseState.NOTHING:
    #                         state = ParseState.P_APPS
    #                         cur_a.append(val)
    #                     case ParseState.P_APPS:
    #                         cur_a.append(val)
    #                     case ParseState.P_CMDS:
    #                         state = ParseState.EXECUTING_APPS
    #                         for cmd in cur_c:
    #                             res = ' '.join([name, cmd, val])
    #                             self.core.run_input_str(res)
    #                     case ParseState.EXECUTING_APPS:
    #                         for cmd in cur_c:
    #                             res = ' '.join([name, cmd, val])
    #                             self.core.run_input_str(res)
    #                     case ParseState.EXECUTING_CMDS:
    #                         state = ParseState.P_APPS
    #                         cur_a = []
    #                         cur_a.append(val)

    #             if type == 'c':
    #                 match state:
    #                     case ParseState.NOTHING:
    #                         state = ParseState.P_CMDS
    #                         cur_c.append(val)
    #                     case ParseState.P_CMDS:
    #                         cur_c.append(val)
    #                     case ParseState.P_APPS:
    #                         state = ParseState.EXECUTING_CMDS
    #                         for app in cur_a:
    #                             res = ' '.join([name, val, app])
    #                             self.core.run_input_str(res)
    #                     case ParseState.EXECUTING_CMDS:
    #                         for app in cur_a:
    #                             res = ' '.join([name, val, app])
    #                             self.core.run_input_str(res)
    #                     case ParseState.EXECUTING_APPS:
    #                         state = ParseState.P_CMDS
    #                         cur_c = []
    #                         cur_c.append(val)

                        
    #         self.core._update_timers()
