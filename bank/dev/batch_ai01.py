# dev: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dvd001', 'app_idea', 'B', 'office', 'ആപ്പിൽ വലിയ തുക ആദ്യം മുടക്കരുത്', [('A', 'wide', 'രാഹുലേ, ആപ്പ് നിർമ്മിക്കാൻ വലിയ തുക ആദ്യം കൊടുത്തു.'), ('V', 'V', 'നേഹ, മാർക്കറ്റിംഗിന് ഇനി കയ്യിൽ പൈസ ബാക്കിയില്ല.'), ('A', 'A', 'ആദ്യം കസ്റ്റമർക്ക് എന്താണോ ആവശ്യം അത് മാത്രം ചെയ്യുക.'), ('V', 'wide', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ വികസനം സാധ്യമാണ്.')],
 'ആദ്യം ലോഞ്ച് ചെയ്യുക\nബാക്കി പിന്നീട് ചേർക്കുക', topics.CTAS['dev'][0], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മാണത്തിൽ വലിയ തുക മുടക്കുന്നതിന് പകരം ഘട്ടം ഘട്ടമായി ചെയ്യാം. മാസം പതിനായിരം രൂപ നിരക്കിൽ ഫൗണ്ടർമാർക്ക് ഇത് ഉപകാരപ്പെടും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en="Don't spend a huge amount upfront on your app development. Build step by step and save your funds for marketing. Comment your thoughts.",
 cap_mg='App nirmaanathil valiya thuka mudakkunnathinu pakaram ghattam ghattamaayi cheyyaam. Maasam pathinaayiram roopa nirakkil ithu upakaarappedum. Comment cheyyoo.')

duo('dvd002', 'website_needed', 'A', 'rooftop', 'വെബ്\u200cസൈറ്റ് നിർമ്മാണം ഇനി എളുപ്പമാണ്', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് തുടങ്ങുമ്പോൾ വെബ്\u200cസൈറ്റ് അത്യാവശ്യമാണ്.'), ('V', 'V', 'ആര്യേ, എന്നാൽ വലിയ ബജറ്റ് കണ്ടെത്താൻ ബുദ്ധിമുട്ടാകുന്നു.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നൽകി വെബ്\u200cസൈറ്റ് തയ്യാറാക്കാം.'), ('V', 'wide', 'മുൻകൂർ വലിയ തുക നൽകാതെ ബിസിനസ് വളർത്താം.')],
 'കുറഞ്ഞ ചെലവിൽ\nവെബ്\u200cസൈറ്റ് സ്വന്തമാക്കൂ', topics.CTAS['dev'][0], theme='new',
 cap_ml='വെബ്\u200cസൈറ്റ് നിർമ്മിക്കാൻ വലിയ തുക മുൻകൂറായി നൽകേണ്ടതില്ല. മാസം പതിനായിരം രൂപ നിരക്കിൽ സേവനം ലഭ്യമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Get your business website built without a huge upfront payment. Pay monthly as development progresses. Leave a comment below.',
 cap_mg='Website nirmaanathinu valiya thuka munkooraayi nalkanda. Maasam pathinaayiram roopa nirakkil cheyyaam. Ningalude samshayangal comment cheyyoo.')

duo('dvd003', 'stuck_project', 'B', 'metro', 'മുടങ്ങിപ്പോയ ആപ്പ് പ്രോജക്റ്റ്\nവീണ്ടും തുടങ്ങാം', [('A', 'wide', 'കിരണേ, പകുതി വഴിയിൽ ആപ്പ് നിർമ്മാണം നിലച്ചുപോയി.'), ('V', 'V', 'അഞ്ജലീ, കയ്യിലെ പണം തീർന്നുപോയതാണ് കാരണം.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നൽകി പ്രോജക്റ്റ് തുടരാം.'), ('V', 'wide', 'ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം ആദ്യം ചെയ്യുക.')],
 'മുടങ്ങിയ പ്രോജക്റ്റ്\nവീണ്ടും ജീവ വറ്റിക്കുക', topics.CTAS['dev'][0], theme='crm',
 cap_ml='പകുതി വഴിയിൽ മുടങ്ങിയ പ്രോജക്റ്റുകൾ വീണ്ടും തുടങ്ങാൻ ബുദ്ധിമുട്ടേണ്ടതില്ല. മാസം പതിനായിരം രൂപ നിരക്കിൽ മുന്നോട്ട് പോകാം. അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Restart your stuck app project easily with monthly development payments. Comment below with your questions.',
 cap_mg='Mudangiya project veendum thudangaan maasam pathinaayiram roopa mathi. Abhipraayangal comment cheyyoo.')

duo('dvd004', 'app_idea', 'A', 'beach', 'ആപ്പ് ഐഡിയ ഉണ്ടോ എന്നാൽ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'നിഖിലേ, നല്ലൊരു ആപ്പ് ഐഡിയ കയ്യിലുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, പക്ഷേ ഡെവലപ്മെന്റ് ചെലവ് പേടിപ്പിക്കുന്നു.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ മാത്രം നൽകി ആപ്പ് പണിയാം.'), ('V', 'wide', 'മാർക്കറ്റിംഗിനുള്ള പണം ബാക്കി വെക്കാം.')],
 'മികച്ച പ്ലാനിംഗിലൂടെ\nആപ്പ് പുറത്തിറക്കൂ', topics.CTAS['dev'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ആപ്പ് ഐഡിയ യാഥാർത്ഥ്യമാക്കാൻ വലിയ തുക മുൻകൂട്ടി നൽകേണ്ടതില്ല. മാസം പതിനായിരം രൂപ നൽകി ഡെവലപ്മെന്റ് ചെയ്യാം. കമന്റ് ചെയ്യൂ.',
 cap_en='Turn your app idea into reality without massive upfront costs. Pay monthly and save for marketing. Drop a comment.',
 cap_mg='Ningalude app idea yaatharthyamaakaan valiya thuka nalkanda. Maasam pathinaayiram roopa nalki cheyyaam. Comment cheyyoo.')

duo('dvt005', 'website_needed', 'A', 'classroom', '3 കാര്യം: വെബ്\u200cസൈറ്റ്\nനിർമ്മിക്കുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ആദർശേ, ആദ്യം കസ്റ്റമർക്ക് വേണ്ടത് മാത്രം ചെയ്യുക.'), ('V', 'V', 'നിമ്മീ, വലിയ തുക മുൻകൂട്ടി നൽകി കുടുങ്ങരുത്.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നൽകി പ്രവൃത്തി മുന്നോട്ട് കൊണ്ടുപോകാം.'), ('V', 'wide', 'ബാക്കി തുക മാർക്കറ്റിംഗിനായി മാറ്റിവെക്കുക.')],
 'വിവേകത്തോടെ പണം ചിലവഴിച്ച്\nബിസിനസ് വിജയിപ്പിക്കൂ', topics.CTAS['dev'][0], theme='tip',
 cap_ml='വെബ്\u200cസൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക. മാസം പതിനായിരം രൂപ നിരക്കിൽ സേവനം ലഭ്യമാണ്. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these 3 points in mind while building your website or app. Pay monthly and save for growth. Send this reel to your friend.',
 cap_mg='Website ankilum app nirmaanikkumbol ee moonu karyangal orkkuka. Maasam pathinaayiram roopa nirakkil upakaarappedum. Ithu koottukaranu send cheyyoo.')

