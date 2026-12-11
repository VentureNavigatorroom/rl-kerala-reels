# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('vk003', 'founder_raising', 'A', 'ഫണ്ട് എടുത്താൽ\nപൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലാണ്ട് ഫണ്ട് എടുത്താൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നിനക്ക് ഓഹരി കൊടുക്കാൻ കമ്പനി നിയമം അനുവദിക്കില്ല.'), ('W', 'close', 'അപ്പോൾ ഫ്രണ്ട്സിന്റെ കയ്യിൽ നിന്ന് വാങ്ങിയ പണത്തിന്റെ കഥയോ?'), ('K', 'panel:bank', 'രോഹിത് ഷെയേഴ്സ് ഇറക്കിയും കമ്പനി നിയമങ്ങൾ പാലിച്ചുമാണ് പണം വാങ്ങിയത്.'), ('K', 'panel:docs', 'അതിനായി ഷെയർ സബ്സ്ക്രിപ്ഷൻ അഗ്രിമെന്റും ഷെയർഹോൾഡേഴ്സ് അഗ്രിമെന്റും ഉണ്ടാക്കണം.'), ('W', 'think:laptop', 'ഇൻവെസ്റ്റർ വന്ന് തരുന്ന ടേം ഷീറ്റിൽ മുഴുവൻ കാര്യങ്ങളും ഉണ്ടാകുമോ?'), ('K', 'panel:notice', 'ടേം ഷീറ്റ് സാധാരണയായി നിയമപരമായി ബാധകമല്ല, പക്ഷേ രഹസ്യസ്വഭാവം ബാധകമാണ്.'), ('K', 'panel:tick', 'ഷെയർഹോൾഡേഴ്സ് അവകാശങ്ങൾ ആർട്ടിക്കിൾസിൽ എഴുതിയാൽ മാത്രമേ കമ്പനിക്ക് ബാധകമാകൂ.'), ('W', 'gag:papers', 'ഓഹരി കൊടുക്കാൻ വലിയ കടമ്പകൾ ഉണ്ടല്ലോ ദൈവമേ!'), ('K', 'react:laugh', 'നിയമങ്ങൾ പാലിച്ച് മുന്നോട്ട് പോയാൽ വഴി എളുപ്പമാണ്.'), ('W', 'close', 'ശരി, ഞാൻ നിയമങ്ങൾ കൃത്യമായി പാലിക്കാം.')],
 'നിയമങ്ങൾ പാലിച്ച്\nഫണ്ടിംഗ് നേടൂ', topics.CTAS['inv'][1], example='രോഹിത്', theme='new', opener='notice',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ കഴിയൂ. ടേം ഷീറ്റ് മുതൽ എസ്ടിഎ വരെ കൃത്യമായ രേഖകൾ വേണം.',
 cap_en='Only a private limited company can take equity investment. Proper documents like term sheet and SHA are essential.',
 cap_mg='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി മാത്രമാണോ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ കഴിയുന്നത്?')
