# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd054', 'ten_staff', 'A', 'library', 'പത്ത് സ്റ്റാഫായാൽ ഇഎസ്ഐ നിർബന്ധമാണോ?', [('A', 'wide', 'അനൂപേ, കടയിൽ പത്ത് സ്റ്റാഫായി, ഇനി ഇഎസ്ഐ എടുക്കണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ശമ്പള പരിധി എത്രയാണെന്ന് അറിയാമോ?'), ('A', 'A', 'പത്ത് പേരിൽ കൂടുതലുള്ള സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ ബാധകമാണ്.'), ('V', 'wide', 'മാസാവസാനം കൃത്യസമയത്ത് ഇത് അടയ്ക്കാൻ ശ്രദ്ധിക്കൂ.')],
 'പത്ത് പേരായാൽ\nഇഎസ്ഐ നോക്കൂ', topics.CTAS['pay'][0], theme='new',
 cap_ml='പതിനൊന്നാമത്തെ ആളെ എടുക്കും മുമ്പ് ഇഎസ്ഐ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. പത്ത് പേരിൽ കൂടുതലുള്ള സ്ഥാപനങ്ങൾക്ക് ഇത് ബാധകമാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Know the ESIC rules before your team grows. It applies to establishments with 10 or more employees. Share this important compliance tip with fellow business owners.',
 cap_mg='Staff ten aayal ESIC aavashyamanu. Ithu kurichuellarum arinjirikkanam. Inn thanne ithu share cheyyu.')

duo('pyd058', 'first_hire', 'B', 'home', 'ലേബർ ഓഫീസിൽ നിന്ന് ഒരു കത്ത് വന്നാൽ!', [('A', 'wide', 'അരുണേ, പെട്ടെന്ന് ഒരു ദിവസം ലേബർ ഓഫീസിൽ നിന്ന് കത്ത് വന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇനി മേശവലിപ്പിൽ ഇട്ട് പൂട്ടിയിടാൻ പറ്റുമോ?'), ('A', 'A', 'ഇത് വിദഗ്ദ്ധനായ ലേബർ ലോ പ്രൊഫഷണലിനെ കാണിക്കണം.'), ('V', 'wide', 'സ്വയം ചെയ്യാൻ നോക്കിയാൽ പണി കൂടുതൽ പാളാറുണ്ട്.')],
 'ലേബർ കത്തുകൾ\nവിദഗ്ദ്ധരെ കാണിക്കൂ', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ലേബർ ഓഫീസിൽ നിന്ന് കട്ട് വരികയാണെങ്കിൽ അത് അവഗണിക്കരുത്. ഉടൻ തന്നെ വിദഗ്ദ്ധനായ പ്രൊഫഷണലിന്റെ സഹായം തേടുക. ഇതുപോലുള്ള സാഹചര്യങ്ങൾ ഒഴിവാക്കാൻ മുൻകൂട്ടി തയ്യാറെടുക്കൂ.',
 cap_en='Never ignore a notice from the labour office. Always consult a qualified professional immediately. Have you faced any such compliance checks in your business?',
 cap_mg='Labour office-il ninnu letter vannal pedikkanda, expert-ine kanikkuka. Ningalude business-il ithu pole ulla aabathukal ozhivakkan enthu cheyyum?')

duo('pyd059', 'ten_staff', 'A', 'home', 'ഇഎസ്ഐ തുക കൃത്യം എന്ന് അടയ്ക്കണം?', [('A', 'wide', 'അരുണേ, മാസംതോറും ഇഎസ്ഐ അടയ്ക്കാൻ ഏത് ദിവസമാണ് ഉള്ളത്?'), ('V', 'V', 'സ്നേഹേ, തീയതി തെറ്റിയാൽ പിഴ വരുമോ?'), ('A', 'A', 'കലണ്ടർ മാസം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം.'), ('V', 'wide', 'ഈ ഡെഡ്\u200cലൈൻ തെറ്റിക്കാതെ നോക്കുന്നത് വളരെ പ്രധാനമാണ്.')],
 'പതിനഞ്ച് ദിവസത്തിനകം\nഇഎസ്ഐ അടയ്ക്കൂ', topics.CTAS['pay'][0], theme='faq',
 cap_ml='മാസം തോറുമുള്ള ഇഎസ്ഐ തുക കൃത്യസമയത്ത് അടയ്ക്കാൻ ശ്രദ്ധിക്കുക. മാസം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസമാണ് ഇതിനുള്ള കാലാവധി. ഈ ചെറിയ കാര്യം നിങ്ങളുടെ ഗൾഫിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure to deposit the ESIC contribution within fifteen days of the month-end. Send this reel to a friend who is planning to start a shop.',
 cap_mg='ESIC amount month kazhinju fifteen days-ulppade adakkanam. Ithu nalla oru friend-inu send cheyyu.')

toon('pyx11', 'ten_staff', 'B', {'A': 'ലിജോ', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'പത്ത് പേരായി,\nഇഎസ്ഐ എപ്പോൾ\nഅടയ്ക്കണം?', [('A', 'അമ്മൂമ്മേ, പത്ത് പേരായി, ഇഎസ്ഐ എപ്പോൾ അടയ്ക്കണം?'), ('B', 'മാസം കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം അനഘേ.'), ('A', 'അത് എല്ലാ മാസവും ചെയ്യേണ്ടതാണോ?'), ('B', 'അതെ, കലണ്ടർ മാസം തീർന്നു പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കുക.')],
 {'title': 'ESIC അടയ്ക്കുന്ന വിധം', 'rows': [('സ്ഥാപനം', 'പത്ത് പേരിൽ കൂടുതൽ'), ('കാലാവധി', 'മാസം കഴിഞ്ഞ് 15 ദിവസം'), ('വിഹിതം', 'കൃത്യമായി അടയ്ക്കുക')], 'total': ('ആകെ', 'സമയബന്ധിതം')},
 ['പത്ത് പേരിൽ കൂടുതലുള്ള സ്ഥാപനങ്ങൾക്ക് ESIC ബാധകമാണ്.', 'മാസം കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം.'],
 'ESIC കൃത്യമായി അടയ്ക്കുക.\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['pay'][0], mentor='B', series='ലിജോയുടെ ബേക്കറി', ep=11, next='അടുത്ത നിയമം', scene='shop', theme='faq',
 cap_ml='ലിജോയുടെ ബേക്കറി, എപ്പിസോഡ് 11: പത്ത് പേരായി കഴിഞ്ഞാൽ ESIC അടയ്ക്കുന്നതിനുള്ള സമയപരിധി അറിയാമോ? കലണ്ടർ മാസം തീർന്ന് പതിനഞ്ച് ദിവസത്തിനകം അടച്ചിരിക്കണം. സ്ഥാപനം നടത്തുമ്പോൾ ഈ നിയമങ്ങൾ അറിഞ്ഞിരിക്കേണ്ടത് വളരെ പ്രധാനമാണ്. ഇതുപോലെയുള്ള ബിസിനസ് സംശയങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് മിസ്സ് ചെയ്യാതിരിക്കാൻ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en="Lijoyude Bakery, episode 11: Do you know the time limit for paying ESIC after reaching ten staff? It must be paid within fifteen days of the calendar month end. Follow this page so you don't miss the next episode.",
 cap_mg='Lijoyude Bakery, episode 11: Pattu per ayal ESIC adakkenda samayam ariyo? Calendar masam theernu padinanchu divasathinakam adakkanam. Adutha episode miss akathirikkan page follow cheyyoo.')
