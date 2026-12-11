# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd033', 'twenty_staff', 'B', 'rooftop', 'ഇരുപത് സ്റ്റാഫായാൽ പിഎഫ് പുതിയ പരിധി', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാഫ് ഇരുപത് തികഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഇനി പഴയതുപോലെ മതിയോ?'), ('A', 'A', 'പിഎഫ് പരിധി മാറിയിട്ടുണ്ട്.'), ('V', 'wide', 'പുതിയ നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക.')],
 'ഇരുപത് കഴിഞ്ഞാൽ\nപിഎഫ് ശ്രദ്ധിക്കണം', topics.CTAS['pay'][1], theme='new',
 cap_ml='ഇരുപത് ജീവനക്കാർ ആകുമ്പോൾ പിഎഫ് നിയമങ്ങൾ ബാധകമാകും. പുതിയ പരിധി എന്താണെന്ന് പരിശോധിക്കുക.',
 cap_en='When staff reaches 20, EPF rules apply with updated wage ceilings. Check the current limits for your business.',
 cap_mg='Irupathe jeevanakkar akumpol PF niyamangal badhakamakum. Puthiya paridhi enthanennu parisodikkuka.')

duo('pyd034', 'salary_split', 'A', 'hospital', 'അലവൻസ് അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ', [('A', 'wide', 'ജോസഫേ, ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടി.'), ('V', 'V', 'ലക്ഷ്മീ, അങ്ങനെ ചെയ്താൽ പ്രശ്നമുണ്ടോ?'), ('A', 'A', 'കൂടുതൽ തുക കൂട്ടി ചേർക്കും.'), ('V', 'wide', 'ശമ്പള ഘടന കൃത്യമായി പാലിക്കുക.')],
 'അലവൻസ് ശ്രദ്ധിക്കുക\nശമ്പളം കൃത്യമാക്കൂ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ശമ്പളത്തിൽ അലവൻസ് അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് വീണ്ടും കണക്കിൽ വരുത്തും. ഇത് എങ്ങനെ ബാധിക്കുമെന്ന് നോക്കൂ.',
 cap_en='If allowances exceed 50 percent of pay, they are added back to wages. How is your salary structured?',
 cap_mg='Shampalathil allowance ambadhu sathamanathil koodiyaal athu veendum kanakkil varum. Ithu engane badhikkumennu nookku.')

duo('pyd035', 'ten_staff', 'A', 'classroom', 'മാസംതോറും ഇഎസ്ഐ അടയ്ക്കാൻ കൃത്യം സമയം', [('A', 'wide', 'ആദർശേ, ഇഎസ്ഐ തുക എപ്പോൾ അടയ്ക്കണം?'), ('V', 'V', 'നിമ്മീ, മാസം കഴിഞ്ഞാൽ ഉടൻ മതിയോ?'), ('A', 'A', 'പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം.'), ('V', 'wide', 'കാലതാമസം ഒഴിവാക്കുക.')],
 'സമയം തെറ്റാതെ\nതുക അടയ്ക്കുക', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ഇഎസ്ഐ സംഭാവനകൾ മാസാവസാനത്തിന് ശേഷം പതിനഞ്ച് ദിവസത്തിനകം അടച്ചിരിക്കണം. കൃത്യസമയത്ത് അടയ്ക്കുന്നത് എങ്ങനെ?',
 cap_en='ESIC contributions must be deposited within 15 days of the month end. Do you follow this timeline?',
 cap_mg='ESIC sambhavanakal masavasanathinu sesham pathinanju divasathinakam adachirikkanam.')

duo('pyd036', 'twenty_staff', 'A', 'metro', 'ഈ സഹായം കൂട്ടുകാരുമായി പങ്കിടൂ', [('A', 'wide', 'കിരണേ, ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അവർക്ക് ഇത് ഉപകാരപ്പെടുമോ?'), ('A', 'A', 'ശമ്പള നിയമങ്ങൾ അറിയണം.'), ('V', 'wide', 'കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.')],
 'സുഹൃത്തിന്\nഇത് അയക്കൂ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ബിസിനസ് നടത്തുന്ന നിങ്ങളുടെ സുഹൃത്ത് പുതിയ സ്റ്റാഫുകളെ എടുക്കുന്നുണ്ടോ? ഈ വിവരം അദ്ദേഹത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Starting a business with staff? Send this reel to your friend who needs to know these payroll rules.',
 cap_mg='Business nadathunna ningalude suhruthu puthiya staffukale edukkingundo? Ee vivaram anganekku ayach kodukku.')

desk('pyk002', 'first_hire', 'A', 'നിയമന കത്ത് നൽകിയില്ലെങ്കിൽ\nപിഴ വരുമോ?', [('W', 'wide', 'നിയമന കത്ത് നൽകിയില്ലെങ്കിൽ പിഴ വരുമോ?'), ('K', 'react:shock', 'തീർച്ചയായും. ലേബർ കോഡുകൾ പ്രകാരം ഇത് നിർബന്ധമാണ്.'), ('W', 'close', 'ഞാൻ പുതിയ നിയമങ്ങൾ ഒന്നും ഇതുവരെ അറിഞ്ഞില്ലല്ലോ.'), ('K', 'panel:docs', 'ഷാഹിന തന്റെ സ്ഥാപനത്തിൽ ഓരോ പുതിയ ആൾക്കും ലെറ്റർ നൽകി.'), ('K', 'panel:tick', 'നാല് ലേബർ കോഡുകൾ നിലവിൽ വന്നതോടെ ഇത് വളരെ പ്രധാനമാണ്.'), ('W', 'think:notice', 'ഇൻസ്പെക്ഷൻ വരുമ്പോൾ ഇതിന്റെ പേരിൽ പ്രശ്നം വരുമോ?'), ('K', 'panel:calendar', 'ലേബർ നിയമ പ്രകാരമുള്ള കാര്യങ്ങൾ കൃത്യമായി പാലിക്കുക.'), ('K', 'panel:office', 'തൊഴിൽ നിയമങ്ങൾ പാലിക്കുന്നത് ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കും.'), ('W', 'gag:shake', 'ഇന്ന് തന്നെ എന്റെ എല്ലാ ജീവനക്കാർക്കും കത്ത് നൽകാം.'), ('K', 'react:laugh', 'അത് വളരെ ശരിയാണ്, നിയമങ്ങൾ പാലിക്കുന്നത് നല്ലതാണ്.'), ('W', 'close', 'ഇതുതന്നെയാണ് ബിസിനസിന് ഏറ്റവും സുരക്ഷിതമായ വഴി.')],
 'നിയമന കത്ത്\nനൽകുക', topics.CTAS['pay'][1], example='ഷാഹിന', theme='faq', opener='docs',
 cap_ml='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ നിയമന കത്ത് നൽകേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? വിശദമായി കാണാം.',
 cap_en='Do you know why appointment letters are required for every new hire? Watch this short guide.',
 cap_mg='നിയമന കത്ത് നൽകുന്നതിന്റെ നിയമങ്ങൾ എന്തൊക്കെയാണ്? ഈ വീഡിയോ കണ്ടു നോക്കൂ.')

