# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd047', 'tech_cofounder', 'B', 'office', 'ഡെവലപ്പർക്ക് ഷെയർ കൊടുത്തു\nആപ്പ് ആരുടെ പേരിൽ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് പണിതു തന്ന ആൾക്ക് പണത്തിന് പകരം കമ്പനിയിൽ ഷെയർ കൊടുത്തു.'), ('V', 'V', 'നേഹ, അത് നല്ലൊരു കാര്യമല്ലേ, പിന്നെ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'ആപ്പും ഡൊമെയ്നും അവന്റെ പേരിൽ രജിസ്റ്റർ ചെയ്തു വെച്ചിരിക്കുകയാണ്.'), ('V', 'wide', 'ഷെയർ കൊടുത്തതുകൊണ്ട് മാത്രം ബിസിനസ് നമ്മുടെ കയ്യിൽ നിൽക്കണമെന്നില്ല.')],
 'ഡിജിറ്റൽ ആസ്തികൾ\nകമ്പനി പേരിൽ തന്നെ വേണം', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യം.\nആപ്പും ഡൊമെയ്നും ആരുടെ പേരിലാണ് രജിസ്റ്റർ ചെയ്തിട്ടുള്ളത്?\nനിങ്ങളുടെ കമ്പനിയുടെ ഡിജിറ്റൽ സുരക്ഷയ്ക്കായി ഇത് എങ്ങനെ ഉറപ്പാക്കാം?\nകൂടുതൽ അറിയാൻ സ്വെറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Giving shares to a developer without securing digital assets is a major risk.\nAlways ensure apps and domains are registered under the company name.\nHow do you protect your startup's digital property?\nComment SWEAT to get our guide.",
 cap_mg='ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ഡിജിറ്റൽ ആസ്തികൾ കമ്പനി പേരിൽ തന്നെ വേണം.\nആപ്പും ഡൊമെയ്നും ആരുടെ പേരിലാണ്?\nഇത് എങ്ങനെ ഉറപ്പാക്കാം?\nകൂടുതൽ അറിയാൻ സ്വെറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.')

duo('swd050', 'left_halfway', 'A', 'metro', 'മൂന്ന് മാസം പണിതിട്ട്\nപാതി ഷെയറുമായി പോയി', [('A', 'wide', 'കിരണേ, കൂടെ കൂടിയ കോ-ഫൗണ്ടർ കുറച്ചു നാളുകൾക്ക് ശേഷം പണി പാതിവഴിയിൽ നിർത്തി പോയി.'), ('V', 'V', 'അഞ്ജലീ, തുടക്കത്തിൽ കൊടുത്ത ഷെയർ തിരികെ ചോദിക്കാൻ നിയമമുണ്ടോ?'), ('A', 'A', 'ലോക്ക്-ഇൻ കാലയളവ് മാത്രമാണ് ഉള്ളതെങ്കിൽ ഷെയർ തിരികെ കിട്ടാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'wide', 'വെസ്റ്റിംഗ് ഷെഡ്യൂൾ ഇല്ലാത്തതാണ് ഇത്തരം പ്രശ്നങ്ങൾക്ക് കാരണം.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഷെയർ നൽകരുത്', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='പകുതി വഴിയിൽ പാർട്ണർമാർ പിരിഞ്ഞുപോകുമ്പോൾ കമ്പനിയുടെ ഓഹരികൾ നഷ്ടപ്പെടാതിരിക്കാൻ ശ്രദ്ധിക്കുക.\nവെസ്റ്റിംഗ് ഷെഡ്യൂൾ ഇല്ലാത്ത കരാറുകൾ വലിയ ബാധ്യതയാകാം.\nഇത് എങ്ങനെ നിയമപരമായി തടയാം?\nDEVSHARE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Partners leaving halfway with shares can hurt your startup.\nUnderstand why vesting schedules are critical for co-founders.\nHow do you protect your cap table from departing members?\nComment DEVSHARE to get guidance.',
 cap_mg='പാർട്ണർമാർ പിരിഞ്ഞുപോകുമ്പോൾ കമ്പനിയുടെ ഓഹരികൾ നഷ്ടപ്പെടാതിരിക്കാൻ ശ്രദ്ധിക്കുക.\nവെസ്റ്റിംഗ് ഷെഡ്യൂൾ ഇല്ലാത്ത കരാറുകൾ വലിയ ബാധ്യതയാകാം.\nഇത് എങ്ങനെ തടയാം?\nDEVSHARE എന്ന് കമന്റ് ചെയ്യൂ.')
