# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd095', 'home_baker', 'A', 'home', 'വീട്ടിലെ കേക്കിന് ലൈസൻസ് വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ടേൺഓവർ ഒന്നര കോടിയിൽ താഴെയാണോ?'), ('A', 'A', 'അങ്ങനെയെങ്കിൽ ബേസിക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'നാല്പത് ലക്ഷം വരെയാണ് പരിധി എന്ന ധാരണ തെറ്റ്.')],
 'വലിയ ടേൺഓവർ വരെയുണ്ട്\nലളിതമായ രജിസ്ട്രേഷൻ വഴികൾ', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നവർക്ക് അറിയാൻ പുതിയ നിയമങ്ങൾ. ടേൺഓവർ കണക്കുകൾ നോക്കി ശരിയായ ലൈസൻസ് എടുക്കുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Home bakers need to check turnover limits for registration. Pick the right category on FoSCoS. Send this to a friend who bakes.',
 cap_mg='Veettil cake undakkunnavarkku ariyaan puthiya niyamangal. Turnover kanakkukal noki sariyaanu. Send this to a friend who bakes.')

duo('fsd099', 'cloud_kitchen', 'B', 'classroom', 'ഓൺലൈൻ ഡെലിവറി ആപ്പിൽ ലിസ്റ്റ് ചെയ്യാൻ', [('A', 'wide', 'ആദർശേ, ഡെലിവറി ആപ്പിൽ ഫുഡ് വിൽക്കണം.'), ('V', 'V', 'നിമ്മീ, FSSAI നമ്പർ വേണോ?'), ('A', 'A', 'ആപ്പുകൾ ലൈസൻസ് നമ്പർ ചോദിക്കും.'), ('V', 'wide', 'കൃത്യമായ വിഭാഗം രജിസ്റ്റർ ചെയ്യുക.')],
 'ആപ്പുകളിൽ വിൽക്കാൻ ലൈസൻസ്\nതുടക്കത്തിൽ തന്നെ ഉറപ്പാക്കൂ', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഓൺലൈൻ ഫുഡ് ഡെലിവറി ആപ്പുകളിൽ ബിസിനസ് ലിസ്റ്റ് ചെയ്യാൻ FSSAI ലൈസൻസ് ആവശ്യമാണ്. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Online food delivery apps require a valid FSSAI registration to list your restaurant. Comment FOOD to know more.',
 cap_mg='Online food delivery apps valid FSSAI registration thettillaathe aavashyamundu. Comment FOOD.')

duo('fst100', 'home_baker', 'A', 'home', '3 കാര്യം: FSSAI ലൈസൻസിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അരുണേ, ബിസിനസ് തുടങ്ങും മുൻപ് അറിയേണ്ടത്.'), ('V', 'V', 'സ്നേഹേ, ടേൺഓവർ അനുസരിച്ച് തരം തിരിക്കുക.'), ('A', 'A', 'ഫോസ്കോസ് പോർട്ടൽ വഴി അപേക്ഷിക്കുക.'), ('V', 'wide', 'വാർഷിക റിട്ടേണുകൾ കൃത്യമായി നൽകുക.')],
 'മൂന്ന് പ്രധാന കാര്യങ്ങൾ\nബിസിനസ് സുരക്ഷിതമാക്കാൻ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='FSSAI ലൈസൻസ് എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to keep in mind regarding FSSAI registration for food businesses. Send this to a friend who is starting out.',
 cap_mg='FSSAI license edukkumbol arinjirikkanulla pradhaana karyangal. Send this to a friend who is starting a food business.')

