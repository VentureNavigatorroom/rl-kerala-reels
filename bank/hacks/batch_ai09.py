# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd035', 'proprietor', 'B', 'home', 'ഏത് ബിസിനസ് ടൈപ്പ് തിരഞ്ഞെടുക്കണം?', [('A', 'wide', 'അരുണേ, സ്വന്തമായി ഒരു സ്ഥാപനം തുടങ്ങാൻ നോക്കുകയാണോ?'), ('V', 'V', 'സ്നേഹേ, എൽഎൽപി വേണോ പ്രൈവറ്റ് ലിമിറ്റഡ് മതിയോ?'), ('A', 'A', 'വരുമാനവും ഉത്തരവാദിത്തവും നോക്കി വേണം തിരഞ്ഞെടുക്കാൻ.'), ('V', 'wide', 'ബിസിനസ് ലക്ഷ്യത്തിനനുസരിച്ച് ഘടന തീരുമാനിക്കുക.')],
 'ശരിയായ ഘടന\nനല്ല തുടക്കം', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ഏത് ബിസിനസ് രജിസ്ട്രേഷൻ ടൈപ്പ് നിങ്ങളുടെ സംരംഭത്തിന് അനുയോജ്യമാണെന്ന് അറിയാമോ?',
 cap_en='Which business registration type suits your startup best?',
 cap_mg='Ethu business registration type aanu nallaathennu nokki thudanguka.')

duo('hkd036', 'freelancer', 'B', 'metro', 'എപ്പോഴാണ് ജിഎസ്ടി നിർബന്ധമാകുന്നത്?', [('A', 'wide', 'കിരണേ, ഓൺലൈൻ ബിസിനസ് നടത്തുമ്പോൾ ജിഎസ്ടി എപ്പോൾ വേണം?'), ('V', 'V', 'അഞ്ജലീ, തുടക്കം മുതലേ ജിഎസ്ടി എടുക്കണോ?'), ('A', 'A', 'പരിധി കഴിയുമ്പോഴോ പ്രത്യേക സേവനങ്ങൾക്കോ ആണ് ഇത് വേണ്ടത്.'), ('V', 'wide', 'നിയമപരമായ പരിധികൾ കൃത്യമായി മനസ്സിലാക്കുക.')],
 'ജിഎസ്ടി പരിധി\nശ്രദ്ധയോടെ മുന്നോട്ട്', topics.CTAS['hacks'][1], theme='faq',
 cap_ml='എപ്പോഴാണ് ഒരു പുതിയ ബിസിനസിന് ജിഎസ്ടി രജിസ്ട്രേഷൻ നിർബന്ധമാകുന്നത്?',
 cap_en='When is GST registration mandatory for a new business?',
 cap_mg='Eppozhanu GST registration mandatory aakunnathu ennu manassilakkuka.')
