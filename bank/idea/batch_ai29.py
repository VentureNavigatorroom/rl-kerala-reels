# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd353', 'marketplace_idea', 'B', 'library', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയ\nആപ്പ് വേണോ\nആദ്യം?', [('A', 'wide', 'അനൂപേ, ഒരു പുതിയ മാർക്കറ്റ്പ്ലേസ് തുടങ്ങാൻ ആപ്പും വെബ്\u200cസൈറ്റും വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് വലിയ പണം ചിലവഴിക്കേണ്ടി വരില്ലേ?'), ('A', 'A', 'ആപ്പ് ഒന്നും വേണ്ട, ഒരു വാട്സ്ആപ്പ് ഗ്രൂപ്പ് മതി.'), ('V', 'wide', 'ആദ്യം കസ്റ്റമറും സപ്ലയറും തമ്മിൽ നേരിട്ട് കണക്റ്റ് ചെയ്യൂ.')],
 'ആപ്പ് പിന്നീട് മതി\nഇടപാടുകൾ ആദ്യം നടക്കട്ടെ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക് ആപ്പ് തന്നെ വേണമെന്നില്ല. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en="A marketplace idea doesn't need an app right away. Comment your questions below.",
 cap_mg='Marketplace ideakku app thanne venamenilla. Ningalude samshayangal thazhe comment cheyyu.')

duo('ivd354', 'occasion_products', 'A', 'metro', 'ഗിഫ്റ്റ് ബിസിനസ്\nതുടരുമോ ഇല്ലയോ\nതീരുമാനിക്കുന്നത്?', [('A', 'wide', 'കിരണേ, ഗിഫ്റ്റ് അല്ലെങ്കിൽ കസ്റ്റം വർക്ക് ബിസിനസ് തുടങ്ങാൻ പോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, പെട്ടെന്ന് ഓർഡർ കിട്ടും, പിന്നെ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'റിപ്പീറ്റ് ഓർഡറുകൾ വരുന്നുണ്ടോ എന്ന് ആദ്യം പരിശോധിക്കണം.'), ('V', 'wide', 'സ്ഥിരമായ കസ്റ്റമർമാരുടെ എണ്ണം ആണ് ബിസിനസിന്റെ വളർച്ച.')],
 'റിപ്പീറ്റ് ഓർഡറുകൾ\nവളർച്ചയുടെ ലക്ഷ്യമാണ്', topics.CTAS['idea'][0], theme='crm',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസ് ചെയ്യുമ്പോൾ റിപ്പീറ്റ് ഓർഡറുകൾ എത്രത്തോളം പ്രധാനമാണ്? അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='How important are repeat orders in a gift business? Comment your views.',
 cap_mg='Gift business cheyyumpol repeat orderukal ethartholam pradhanamanu? Abhiprayam comment cheyyu.')

duo('ivd355', 'marketplace_idea', 'A', 'gym', 'വാല്യുവേഷൻ നോക്കുമ്പോൾ\nഈ അബദ്ധം\nപറ്റരുത്', [('A', 'wide', 'ജസ്റ്റിനേ, വരുമാനമില്ലാതെ ആദ്യഘട്ടത്തിൽ വാല്യുവേഷൻ എങ്ങനെ കാണിക്കും?'), ('V', 'V', 'റിയാ, പ്രൊജക്ഷനും മാർക്കറ്റും വെച്ച് കണക്കാക്കില്ലേ?'), ('A', 'A', 'ആദ്യം സിഎയുടെ വാല്യുവേഷൻ വെച്ച് നിക്ഷേപകരെ കാണാം.'), ('V', 'wide', 'ബിസിനസ് മാറുന്നതനുസരിച്ച് വാല്യുവേഷൻ അപ്ഡേറ്റ് ചെയ്യണം.')],
 'വാല്യുവേഷൻ എന്നത്\nകാലത്തിനനുസരിച്ച് മാറ്റുക', topics.CTAS['idea'][0], theme='new',
 cap_ml='ഈ ബിസിനസ് ആശയം നിങ്ങളുടെ സുഹൃത്തിന് ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this business idea to your friend right away.',
 cap_mg='Ee business ashayam ningalude suhruthinu udan ayachu kodukku.')

