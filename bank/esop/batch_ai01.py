# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('esd111', 'key_hire', 'A', 'office', 'ESOP വാങ്ങിയാൽ ഉടൻ ഷെയർ ഉടമയാകുമോ?', [('A', 'wide', 'രാഹുലേ, ഓപ്ഷൻ മാത്രമാണ്, ഷെയർ അല്ല കിട്ടുന്നത്.'), ('V', 'V', 'നേഹ, പിന്നെ എപ്പോഴാണ് ഷെയർ കിട്ടുക?'), ('A', 'A', 'എക്സർസൈസ് ചെയ്യുമ്പോൾ ഷെയർ കിട്ടും.'), ('V', 'wide', 'വ്യവസ്ഥകൾ നോക്കി മാത്രം തീരുമാനം എടുക്കൂ.')],
 'ഓപ്ഷൻ വേറെ,\nഷെയർ വേറെ.', topics.CTAS['esop'][1], theme='faq',
 cap_ml='ഇഎസ്ഒപി എന്നാൽ ഷെയർ അല്ല, ഓപ്ഷൻ മാത്രമാണ്. ഇത് മനസ്സിലാക്കാൻ വീഡിയോ മുഴുവൻ കാണൂ. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് നടപ്പിലാക്കാറുണ്ടോ?',
 cap_en='An ESOP gives you an option, not immediate shares. Watch this to know how it works. Do you offer options in your startup?',
 cap_mg='ESOP ennal share alla, option mathram aanu. Ithu manasilakkan video muzhuvan kaanu. Ningalude sthapanathil ithu undoo?')
