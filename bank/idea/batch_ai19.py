# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd299', 'build_first', 'A', 'office', 'ആപ്പ് നിർമ്മിച്ചു, കസ്റ്റമർ\nവന്നില്ലേ?', [('A', 'wide', 'രാഹുലേ, ആദ്യം ആപ്പോ വെബ്സൈറ്റോ ഉണ്ടാക്കിയാൽ പണം പോകും.'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെ കസ്റ്റമറെ കണ്ടെത്തണം?'), ('A', 'A', 'സോഷ്യൽ മീഡിയ വഴി നേരിട്ട് ഓർഡറുകൾ എടുക്കുക.'), ('V', 'wide', 'കൈകൊണ്ട് ഓർഡറുകൾ ചെയ്ത് ഡിമാൻഡ് പരിശോധിക്കൂ.')],
 'ആപ്പ് വേണ്ട,\nഓർഡറുകൾ നോക്കൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് സോഷ്യൽ മീഡിയ വഴി ഡിമാൻഡ് പരിശോധിക്കുക. കൈകൊണ്ട് ഓർഡറുകൾ കൈകാര്യം ചെയ്യൂ.',
 cap_en='Check demand via social media before building an app. Handle orders by hand.',
 cap_mg='App undakkunnathinu munp social media vazhi demand parishodhikkuka. Kai kondu orderukal kaikaryam cheyyu.')

duo('ivt301', 'career_switch', 'B', 'library', '3 കാര്യം: ഐഡിയ വാലിഡേഷൻ എങ്ങനെ?', [('A', 'wide', 'അനൂപേ, ആദ്യം ഒരേയൊരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലൈക്കുകൾ അല്ല, യഥാർത്ഥ ഓർഡറുകൾ നോക്കുക.'), ('A', 'A', 'ഒരു കസ്റ്റമറെ നേടാൻ ചെലവാകുന്ന തുകയും ലാഭവവും കണക്കാക്കുക.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാൻ സഹായിക്കും.')],
 'നിഷ് തിരഞ്ഞെടുത്ത്\nതുടങ്ങൂ', topics.CTAS['idea'][1], theme='tip',
 cap_ml='ഐഡിയ വാലിഡേഷൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നിഷും ഓർഡറുകളും ലാഭവുമാണ് പ്രധാനം.',
 cap_en='Keep these three things in mind during idea validation. Niche, orders, and margins matter.',
 cap_mg='Idea validation cheyumbol ee moonu karyangal shraddhikkuka. Nishum orderukalum labhavumanu pradhanam.')

duo('ivd304', 'build_first', 'A', 'hospital', 'ആദ്യ ദിവസം തന്നെ പ്രൈവറ്റ് ലിമിറ്റഡ്\nവേണോ?', [('A', 'wide', 'ജോസഫേ, തുടക്കത്തിൽ വലിയ കമ്പനി രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, നിയമപരമായ ഘട്ടങ്ങൾ എങ്ങനെയാണ്?'), ('A', 'A', 'ഫ്രീ ഉദ്യം രജിസ്ട്രേഷനോടെ സോൾ പ്രൊപ്രൈറ്റർ ആയി തുടങ്ങാം.'), ('V', 'wide', 'നിക്ഷേപകർ വരുമ്പോൾ മാത്രം പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കിയാൽ മതി.')],
 'ആദ്യം ഉദ്യം\nപിന്നെ കമ്പനി', topics.CTAS['idea'][0], theme='new',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ സൗജന്യ ഉദ്യം രജിസ്ട്രേഷനോടെ സോൾ പ്രൊപ്രൈറ്റർഷിപ്പ് ആയി തുടങ്ങാം. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='You can start as a sole proprietorship with free Udyam registration. Send this to a friend starting a shop.',
 cap_mg='Business thangunbol sowjanya udyam registrationode sole proprietorship aayi thangaam. Ithu kootukarkku ayachu kodukku.')

