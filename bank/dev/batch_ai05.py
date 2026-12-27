# dev: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dvd026', 'app_idea', 'B', 'office', 'ഫൗണ്ടർ ആപ്പ് ഉണ്ടാക്കാൻ\nലക്ഷങ്ങൾ ചോദിച്ചു എന്ന്\nകൂട്ടുകാരൻ പറഞ്ഞു', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കാൻ ലക്ഷങ്ങൾ ചോദിച്ചു എന്ന് സുഹൃത്ത് പറഞ്ഞു.'), ('V', 'V', 'നേഹ, മുഴുവൻ തുകയും ആദ്യം നൽകേണ്ടി വരുമോ?'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ഡെവലപ്\u200cമെന്റ് ചെയ്യാം.'), ('V', 'wide', 'ആദ്യം ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം നിർമ്മിക്കുക.')],
 'ആപ്പ് നിർമ്മാണം\nതുടരാം എളുപ്പത്തിൽ', topics.CTAS['dev'][0], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മാണ ചെലവ് എങ്ങനെ നിയന്ത്രിക്കാം എന്ന് നോക്കാം. മാസം തോറുമുള്ള പ്ലാൻ വഴി ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Learn how to manage app development costs wisely. Build your MVP step by step without a huge upfront investment.',
 cap_mg='App development cost egane control cheyyam enn nokku. Monthly basisil cheyyunna karyangal comment cheyyu.')

duo('dvd027', 'costly_quote', 'A', 'library', 'കോട്ട് കണ്ട് ഫൗണ്ടർ\nവലിയ തുക പറഞ്ഞു\nഎന്ന് സ്റ്റാഫ്', [('A', 'wide', 'അനൂപേ, വലിയ തുക കോട്ട് ചെയ്തപ്പോൾ ഫൗണ്ടർ വിഷമിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, മുൻകൂറായി വലിയ തുക നൽകേണ്ടി വരുമോ?'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നൽകി ആപ്പ് പണിയാം.'), ('V', 'wide', 'തുടക്കത്തിൽ വലിയ തുക മുടക്കേണ്ടതില്ല.')],
 'ബജറ്റ് നോക്കി\nതുടങ്ങാം പ്രോജക്റ്റ്', topics.CTAS['dev'][0], theme='faq',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ കോട്ട് കണ്ട് വിഷമിക്കേണ്ടി വരാറുണ്ടോ? മാസം പതിനായിരം രൂപ മാത്രം നൽകി ഡെവലപ്\u200cമെന്റ് ചെയ്യാവുന്നതാണ്. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Stressed about high software development quotes? Build your product with flexible monthly payments.',
 cap_mg='Software quote kand vishamikkenda. Monthly ten thousand rupees vach app build cheyyam. Comment BUILD.')

duo('dvt030', 'app_idea', 'A', 'home', '3 കാര്യം:\nആപ്പ് നിർമ്മാണം\nതുടരുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'അരുണേ, ആപ്പ് നിർമ്മാണം തുടങ്ങുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം വലിയ തുക മുടക്കുന്നത് ഒഴിവാക്കുക.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ സേവനം ഉപയോഗിക്കുക.'), ('V', 'wide', 'ഉപഭോക്താക്കൾക്ക് ആദ്യം വേണ്ടത് മാത്രം നിർമ്മിക്കുക.')],
 'ശരിയായ രീതിയിൽ\nതുടങ്ങാം ആപ്പ്', topics.CTAS['dev'][0], theme='tip',
 cap_ml='ആപ്പ് നിർമ്മാണം തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Key things to keep in mind when starting your app development journey. Comment BUILD.',
 cap_mg='App construction thudangumbol arinjirikkanulla karyangal. Comment BUILD.')
