# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld120', 'about_to_sign', 'A', 'office', 'കരാർ ഒപ്പിടുമ്പോൾ\nഈ 1 കാര്യം\nശ്രദ്ധിച്ചോ?', [('A', 'wide', 'രാഹുലേ, സേവനങ്ങൾ മാത്രം പറഞ്ഞു\nകരാർ ഒപ്പിടുന്നു.'), ('V', 'V', 'നേഹ, അതുകൊണ്ട് എന്താണ്\nപ്രശ്നം?'), ('A', 'A', 'ഡെലിവേഴ്സ് എന്തൊക്കെ എന്ന്\nവ്യക്തമല്ലെങ്കിൽ പണി കിട്ടും.'), ('V', 'wide', 'കൃത്യമായ സ്കോപ്പ് എഴുതുക\nതർക്കങ്ങൾ ഒഴിവാക്കുക.')],
 'വ്യക്തമായ സ്കോപ്പ്\nവളരെ പ്രധാനം.', topics.CTAS['clause'][0], theme='crm',
 cap_ml='കരാറിൽ കൃത്യമായ സ്കോപ്പ് ഇല്ലാതിരുന്നാൽ പണി കിട്ടാം. അത് എന്തൊക്കെയാണെന്ന് അറിയാമോ? അഭിപ്രായങ്ങൾ താഴെ പങ്കുവെക്കൂ.',
 cap_en='Without a clear scope, your business contract can lead to major disputes. Share your thoughts below.',
 cap_mg='Contract-il clear scope illengil prasnam akum. Ivide comment cheyyu.')

duo('cld121', 'late_payment', 'A', 'library', 'പണം നൽകാൻ വൈകിയാൽ\nപലിശ കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, മാസങ്ങളായിട്ടും പണം\nനൽകാതെ നീട്ടിക്കൊണ്ടുപോകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ തീയതി ഇല്ലെങ്കിൽ\nഎന്ത് ചെയ്യും?'), ('A', 'A', 'എം.എസ്.എം.ഇ നിയമപ്രകാരം\nനിശ്ചിത ദിവസത്തിനകം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ ചട്ടപ്രകാരം\nപലിശ ഈടാക്കാം.')],
 'കാലതാമസം ഒഴിവാക്കാൻ\nകരാറിൽ തീയതി വേണം.', topics.CTAS['clause'][1], theme='faq',
 cap_ml='പണം നൽകാൻ വൈകിയാൽ എം.എസ്.എം.ഇ നിയമം എങ്ങനെ ബാധകമാകുന്നു എന്ന് നോക്കൂ. നിങ്ങളുടെ അഭിപ്രായം അറിയിക്കൂ.',
 cap_en='See how MSME rules apply when payment is delayed. Let us know your thoughts.',
 cap_mg='Payment delay akumpol MSME rules engane varum? Comment cheyyu.')

duo('cld122', 'term_sheet', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ കരാറിൽ\nഈ വരി ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ഫണ്ടിംഗ് കിട്ടുമ്പോൾ\nഷെയറുകൾ നൽകുന്നു.'), ('V', 'V', 'ആര്യേ, എന്നാൽ ലിക്വിഡേഷൻ പ്രിഫറൻസ്\nശ്രദ്ധിച്ചോ?'), ('A', 'A', 'പാർട്ടിസിപ്പേറ്റിംഗ് അല്ലാത്തത്\nസ്ഥാപകർക്ക് നല്ലതാണ്.'), ('V', 'wide', 'ചെറിയ വ്യത്യാസങ്ങൾ പോലും\nവലിയ മാറ്റം ഉണ്ടാക്കും.')],
 'ടേം ഷീറ്റ് ഒപ്പിടും മുൻപ്\nവ്യവസ്ഥകൾ വായിക്കുക.', topics.CTAS['clause'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ കരാറിലെ നിബന്ധനകൾ സ്ഥാപകരെ എങ്ങനെ ബാധിക്കുന്നു എന്ന് അറിയുക. നിങ്ങളുടെ അഭിപ്രായം പങ്കുവെക്കൂ.',
 cap_en='Know how terms in investor agreements affect founders. Share your feedback below.',
 cap_mg='Investor terms engane founders-ne affect cheyyunnu? Comment cheyyu.')

duo('clt123', 'lease_franchise', 'A', 'hospital', '3 കാര്യം:\nകട വാടക കരാർ', [('A', 'wide', 'ജോസഫേ, കട തുടങ്ങാൻ ഉടൻ തന്നെ\nവാടക കരാർ ഒപ്പിടുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ലോക്ക്-ഇൻ കാലയളവ്\nശ്രദ്ധിച്ചോ?'), ('A', 'A', 'ഡെപ്പോസിറ്റ് തിരികെ കിട്ടാൻ\nവ്യവസ്ഥകൾ വേണം.'), ('V', 'wide', 'വർഷാവർഷമുള്ള വാടക വർദ്ധനവ്\nമുൻകൂട്ടി പറയുക.')],
 'വാടക കരാർ നിയമപരമായി\nപരിശോധിക്കുക.', topics.CTAS['clause'][1], theme='tip',
 cap_ml='കട വാടക കരാർ ഒപ്പിടും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Three key things to know before signing a shop lease agreement. Comment your doubts.',
 cap_mg='Shop lease agreement sign cheyyum munp ariyanam 3 karyangal. Comment cheyyu.')

duo('cld124', 'dev_contract', 'A', 'beach', 'സോഫ്റ്റ്വെയർ കൊടുത്തു\nസോഴ്സ് കോഡ് ആരുടെ?', [('A', 'wide', 'നിഖിലേ, ആപ്പ് പണിഞ്ഞ് നൽകിയ ശേഷം\nതർക്കങ്ങൾ ഉണ്ടാകുന്നു.'), ('V', 'V', 'ദിവ്യേ, സോഴ്സ് കോഡ് ആരുടെ\nകയ്യിലാണ്?'), ('A', 'A', 'പണം നൽകിയാൽ കോഡ്\nകമ്പനിക്ക് നൽകണം.'), ('V', 'wide', 'കരാറിൽ ഇത് വ്യക്തമായി\nഎഴുതി ചേർക്കുക.')],
 'സോഴ്സ് കോഡ് ഉടമസ്ഥത\nകരാറിൽ വ്യക്തമാക്കുക.', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്വെയർ വികസിപ്പിക്കുമ്പോൾ സോഴ്സ് കോഡിന്റെ ഉടമസ്ഥത ആർക്കാണ്? നിങ്ങളുടെ ചിന്തകൾ പങ്കുവെക്കൂ.',
 cap_en='Who owns the source code when software is developed? Share your thoughts below.',
 cap_mg='Software develop cheyyumbol source code arudethanu? Comment cheyyu.')

duo('cld125', 'about_to_sign', 'B', 'classroom', 'കരാർ സ്റ്റാമ്പ് ചെയ്തില്ലെങ്കിൽ\nസാധുതയുണ്ടോ?', [('A', 'wide', 'ആദർശേ, മുദ്രപത്രം ഇല്ലാതെ\nകരാർ ഒപ്പിടുന്നു.'), ('V', 'V', 'നിമ്മീ, ഇത് നിയമപരമായി\nസാധുവാണോ?'), ('A', 'A', 'സ്റ്റാമ്പ് ചെയ്തില്ലെങ്കിലും\nകരാർ പൂർണ്ണമായും അസാധുവാകില്ല.'), ('V', 'wide', 'എന്നാൽ കോടതിയിൽ തെളിവായി\nസ്വീകരിക്കാൻ തടസ്സമുണ്ട്.')],
 'ഇ-സ്റ്റാമ്പിംഗ് വഴി\nകരാറുകൾ സുരക്ഷിതമാക്കുക.', topics.CTAS['clause'][1], theme='faq',
 cap_ml='മുദ്രപത്രം ഇല്ലാത്ത കരാറുകളുടെ നിയമപരമായ സ്ഥിതി എന്താണ്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What is the legal status of unstamped contracts? Comment your questions below.',
 cap_mg='Unstamped agreements-nte legal status enthannu? Comment cheyyu.')

duo('cld126', 'dev_contract', 'B', 'home', 'ബിസിനസ് തുടങ്ങുന്ന\nചങ്ങാതിക്ക് ഇത് അയക്കൂ', [('A', 'wide', 'അരുണേ, പുതിയ സംരംഭം തുടങ്ങുമ്പോൾ\nകരാറുകൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ കാര്യങ്ങളും\nമൗखिकമായി പറഞ്ഞാൽ പോരാ.'), ('A', 'A', 'ഓരോ വ്യവസ്ഥയും\nഎഴുതി തയ്യാറാക്കുക.'), ('V', 'wide', 'തുടക്കത്തിലെ ചെറിയ അശ്രദ്ധ\nപിന്നീട് വലിയ ബാധ്യതയാകും.')],
 'ബിസിനസ് കരാറുകൾ\nതുടക്കത്തിലേ സുരക്ഷിതമാക്കുക.', topics.CTAS['clause'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is starting a new business.',
 cap_mg='Puthiya business thudanguna friend-inu ee reel send cheyyu.')

