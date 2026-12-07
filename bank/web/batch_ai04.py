# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('wbd148', 'no_website', 'B', 'office', 'ഇൻസ്റ്റഗ്രാം പേജ് മാത്രമാണോ ഉള്ളത്?', [('A', 'wide', 'രാഹുലേ, പേജ് ഹാക്ക് ചെയ്താൽ എല്ലാ കസ്റ്റമറെയും നഷ്ടപ്പെടും.'), ('V', 'V', 'നേഹ, അത് ശരിയാണല്ലോ, വേറെ വഴി ഒന്നും ഇല്ലല്ലോ.'), ('A', 'A', 'സ്വന്തം വെബ്സൈറ്റോ ആപ്പോ ഉണ്ടെങ്കിൽ ആ പേടി വേണ്ട.'), ('V', 'wide', 'ബിസിനസ് നമ്മുടേത് മാത്രമാകാൻ സ്വന്തം പ്ലാറ്റ്ഫോം വേണം.')],
 'ഡിജിറ്റൽ ആസ്തി സ്വന്തമാക്കൂ,\nപരാതികളില്ലാതെ വളരൂ', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം ആശ്രയിക്കുന്നത് അപകടമാണ്. സ്വന്തം വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ ബിസിനസ് സുരക്ഷിതമാണ്.',
 cap_en='Depending only on Instagram is risky. Having your own website keeps your business safe.',
 cap_mg='Instagram page mathram ashrayikkunnathu apakaram aanu. Swantham website undengil business safe aanu.')

duo('wbd150', 'service_business', 'B', 'rooftop', 'ഡൊമെയ്ൻ വേറെ ആരുടെയെങ്കിലും പേരിലാണോ?', [('A', 'wide', 'ശ്യാമേ, ഡെവലപ്പറുടെ കയ്യിലാണ് സൈറ്റും ഡൊമെയ്നും ഇരിക്കുന്നത്.'), ('V', 'V', 'ആര്യേ, അത് കുഴപ്പമില്ലല്ലോ, അവരല്ലേ എല്ലാം നോക്കുന്നത്.'), ('A', 'A', 'നാളെ പ്രശ്നം വന്നാൽ ആ ഡൊമെയ്ൻ കിട്ടില്ല.'), ('V', 'wide', 'ഡൊമെയ്നും അഡ്മിൻ ആക്സസും എന്നും നമ്മുടെ പേരിൽ വേണം.')],
 'ഉടമസ്ഥത നിങ്ങളുടെ കയ്യിൽ,\nനിയന്ത്രണവും നിങ്ങളിൽ', topics.CTAS['web'][0], theme='new',
 cap_ml='ഡൊമെയ്ൻ എന്നും നിങ്ങളുടെ സ്വന്തം പേരിൽ ആയിരിക്കണം. ഡെവലപ്പറുടെ പേരിൽ ആയാൽ പിന്നീട് പണി കിട്ടും.',
 cap_en="The domain should always be in your name. If it is in the developer's name, you will face trouble.",
 cap_mg='Domain ennum ningalude swantham peril aayirikanam. Developerude peril aayal pinnedu pani kittum.')

toon('wbx13', 'old_website', 'B', {'A': 'റിയ', 'B': 'അമ്മൂമ്മ', 'C': 'സോണിയ'}, 'സൈറ്റ് ഉണ്ടെങ്കിലും\nആരും വിളിക്കുന്നില്ലേ?', [('A', 'അമ്മൂമ്മേ, വെബ്സൈറ്റ് ഉണ്ടെങ്കിലും ആരും വിളിക്കുന്നില്ല.'), ('B', 'റിയേ, അത് മൊബൈൽ ഫ്രണ്ട്\u200cലി അല്ലെങ്കിലും വേഗത്തിൽ ലോഡ് ആയില്ലെങ്കിലും ആളുകൾ പോകും.'), ('A', 'പിന്നെ എന്തൊക്കെ വേണം?'), ('B', 'വ്യക്തമായ കോൺടാക്റ്റ് വിവരങ്ങളും ബിസിനസ് പേരിൽ ഒരു ഡൊമെയ്\u200cനും വേണം.')],
 {'title': 'വെബ്സൈറ്റ് അടിസ്ഥാനം', 'rows': [('മൊബൈൽ', 'ഫ്രണ്ട്\u200cലി'), ('ലോഡിംഗ്', 'വേഗത'), ('കോൺടാക്റ്റ്', 'വ്യക്തത')], 'total': ('ഡൊമെയ്ൻ', 'ബിസിനസ് പേരിൽ')},
 ['വെബ്സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്\u200cലി ആയിരിക്കണം.', 'വ്യക്തമായ കോൺടാക്റ്റ് വിവരങ്ങളും സ്വന്തം ഡൊമെയ്\u200cനും വേണം.'],
 'ശരിയായ അടിസ്ഥാനങ്ങൾ ഇടൂ,\nഉപഭോക്താക്കളെ നേടൂ.', topics.CTAS['web'][1], mentor='B', series='റിയയുടെ ബുട്ടീക്', ep=13, next='ആദ്യത്തെ MVP', scene='shop', theme='faq',
 cap_ml='റിയയുടെ ബുട്ടീക്, എപ്പിസോഡ് 13: വെബ്സൈറ്റ് ഉണ്ടായത് കൊണ്ട് മാത്രം കാര്യമില്ല. അത് മൊബൈൽ ഫ്രണ്ട്\u200cലി ആയിരിക്കണം, പെട്ടെന്ന് ലോഡ് ആകണം, കൃത്യമായ കോൺടാക്റ്റ് വിവരങ്ങൾ ഉണ്ടാകണം.\n\nനിങ്ങളുടെ ബിസിനസിന് പ്ലാൻ വേണോ?\nWEBPLAN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Reeya's Boutique, episode 13: Just having a website is not enough. It must be mobile-friendly, fast-loading, and have clear contact details.\n\nWant a plan for your business?\nComment WEBPLAN.",
 cap_mg="Reeya's Boutique, episode 13: Website undayathu kondu mathram pora. Athu mobile friendly aayirikkanam, fast load aakanam.\n\nComment WEBPLAN.")

