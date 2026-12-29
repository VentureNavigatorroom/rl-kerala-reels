# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld068', 'dev_contract', 'A', 'rooftop', 'സോഫ്റ്റ്\u200cവെയർ പണിക്ക് ഡെഡ്\u200cലൈൻ\nഇല്ലേ?', [('A', 'wide', 'ശ്യാമേ, ആപ്പ് എന്ന് മാത്രം എഴുതിയ കരാർ.'), ('V', 'V', 'ആര്യേ, ഡെലിവേഴ്സും റിവിഷനും വ്യക്തമല്ലെങ്കിൽ പണി പാളും.'), ('A', 'A', 'കൃത്യമായ ലക്ഷ്യങ്ങളും സമയവും ചേർത്തേ ഒപ്പിടാവൂ.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത കരാർ വലിയ ബാധ്യതയാകും.')],
 'പണി തുടങ്ങും മുൻപ്\nഡെഡ്\u200cലൈൻ നോക്കൂ', topics.CTAS['clause'][1], theme='crm',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ കരാറുകളിൽ ഡെലിവേഴ്സ് കൃത്യമായി എഴുതേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ തെറ്റ് വരുത്തരുത്.',
 cap_en='Avoid vague software development scopes. Always define deliverables clearly in contracts.',
 cap_mg='Software karraril deliverables krishtamayi ezhuthendathu enganeyennu ariyamo?')

duo('cld069', 'term_sheet', 'A', 'library', 'ടേം ഷീറ്റിലെ അപകടം അറിയാമോ?', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്റർ നൽകുന്ന വ്യവസ്ഥകൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലിക്വിഡേഷൻ പ്രിഫറൻസ് ഭാവിയിൽ ബാധിക്കുമോ?'), ('A', 'A', 'ഫൗണ്ടർമാരുടെ അവകാശങ്ങൾ സംരക്ഷിക്കേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഓരോ വരിയും വായിച്ചു നോക്കി മാത്രം ഒപ്പിടുക.')],
 'ടേം ഷീറ്റ് ഒപ്പിടും മുൻപ്\nവിശദമായി പരിശോധിക്കൂ', topics.CTAS['clause'][0], theme='new',
 cap_ml='ടേം ഷീറ്റിൽ ഒപ്പിടും മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഇൻവെസ്റ്റർ വ്യവസ്ഥകൾ കൃത്യമായി മനസ്സിലാക്കൂ.',
 cap_en='Understand investor term sheets before signing. Protect your founder rights.',
 cap_mg='Term sheet oppidum munpu shraddikenda karyangal enthokkeyanu?')

duo('clt071', 'about_to_sign', 'A', 'metro', '3 കാര്യം: കരാർ ഒപ്പിടും മുൻപ്\nനോക്കേണ്ടത്', [('A', 'wide', 'കിരണേ, ഒന്ന്, പണം നൽകേണ്ട തീയതി കൃത്യമായിരിക്കണം.'), ('V', 'V', 'അഞ്ജലീ, രണ്ട്, ഡെലിവേഴ്സ് എന്തൊക്കെ എന്ന് വ്യക്തമാക്കണം.'), ('A', 'A', 'മൂന്ന്, തർക്ക പരിഹാര മാർഗ്ഗങ്ങൾ എഴുതി വെക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഒഴിവാക്കരുത്.')],
 'കരാർ ഒപ്പിടും മുൻപ്\nഈ മൂന്ന് കാര്യം നോക്കൂ', topics.CTAS['clause'][0], theme='tip',
 cap_ml='ഏത് കരാറും ഒപ്പിടും മുൻപ് നിർബന്ധമായും പരിശോധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Three essential things to check before signing any business contract.',
 cap_mg='Ethu karrarum oppidum munpu nirbandhamayi parisodhikkenda moonu karyangal enthokkeyanu?')

duo('cld073', 'about_to_sign', 'B', 'home', 'കരാറിലെ പരിധിയില്ലാത്ത ബാധ്യത\nശ്രദ്ധിച്ചോ?', [('A', 'wide', 'അരുണേ, നഷ്ടപരിധി കണക്കാക്കാതെ ഒപ്പിടരുത്.'), ('V', 'V', 'സ്നേഹേ, ബാധ്യതയ്ക്ക് ഒരു പരിധി വെക്കണം.'), ('A', 'A', 'ഇൻഡയറക്ട് നഷ്ടങ്ങൾ ഒഴിവാക്കുക.'), ('V', 'wide', 'ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഇത് വേണം.')],
 'ബാധ്യതയ്ക്ക് പരിധി വെച്ച്\nകരാർ തയ്യാറാക്കൂ', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കരാറുകളിലെ അൺലിമിറ്റഡ് ലയബിലിറ്റി എങ്ങനെ നിങ്ങളുടെ ബിസിനസിനെ ബാധിക്കും? സുരക്ഷിതമായിരിക്കാൻ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Protect your business from unlimited liability clauses. Send this to a friend starting a shop.',
 cap_mg='Karrarilulla unlimited liability engane ningalude businessine badikkum?')

desk('clk008', 'dev_contract', 'A', 'സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കി,\nസോഴ്സ് കോഡ് ആരുടെ?', [('W', 'wide', 'സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കി കൊടുത്തു, സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ രാഹുൽ പണം നൽകുമ്പോൾ ഐപി പൂർണ്ണമായി മാറ്റണം.'), ('W', 'close', 'കരാറിൽ അത് കൃത്യമായി എഴുതിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('K', 'panel:docs', 'പണം പൂർണ്ണമായി നൽകുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് കിട്ടണം.'), ('K', 'panel:tick', 'എല്ലാ ഐപിയും ഡെവലപ്പറിൽ നിന്ന് സ്ഥാപനത്തിലേക്ക് മാറ്റണം.'), ('W', 'think:idea', 'ആപ്പ് ഫുൾ നമ്മുടെ കയ്യിൽ തനിയെ വരുമെന്ന് കരുതാൻ പറ്റുമോ?'), ('K', 'panel:certificate', 'ഇത്തരം കാര്യങ്ങൾ കരാറിൽ വളരെ വ്യക്തമായി എഴുതി വെക്കണം.'), ('K', 'panel:shield', 'അത് ഡെവലപ്മെന്റ് കരാറുകളിൽ ഏറ്റവും പ്രധാനപ്പെട്ട ഒന്നാണ്.'), ('W', 'gag:papers', 'ഇത് നേരത്തെ ശ്രദ്ധിക്കാത്തത് വലിയൊരു അബദ്ധമായി പോയി!'), ('K', 'react:laugh', 'അതുകൊണ്ട് അടുത്ത തവണ മുതൽ കൃത്യമായ കരാർ ഒപ്പിടുക.'), ('W', 'close', 'തീർച്ചയായും, ഇനി മുതൽ ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'സോഴ്സ് കോഡ് വാങ്ങൂ,\nസുരക്ഷിതമായി മുന്നോട്ട് പോകൂ.', topics.CTAS['clause'][1], example='രാഹുൽ', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്? കരാറിൽ ഇത് വ്യക്തമായി എഴുതണം.',
 cap_en='Always ensure the source code is assigned to your company upon payment.',
 cap_mg='സോഫ്റ്റ്\u200cവെയർ കോഡ് കൈമാറുന്നതിനെക്കുറിച്ച് രാഹുലിന് എന്താണ് സംശയം? കമന്റ് ചെയ്യൂ.')

desk('clk009', 'late_payment', 'A', 'കരാറിൽ തീയതി ഇല്ലെങ്കിൽ\nപണം വൈകിയാൽ കിട്ടുമോ?', [('W', 'wide', 'നാല് മാസമായി പണം കിട്ടിയില്ല! ബിസിനസ് കരാറിൽ പണം നൽകേണ്ട തീയതി ഇല്ല.'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഷമീന അടുത്ത കരാറിൽ കൃത്യമായ തീയതി ചേർക്കണം.'), ('W', 'close', 'എഴുതി വെച്ചില്ലെങ്കിൽ പിന്നെ നിയമപരമായ പരിഹാരം എന്താണ്?'), ('K', 'panel:calendar', 'എംഎസ്എംഇ നിയമപ്രകാരം രജിസ്റ്റർ ചെയ്തവർക്ക് നിശ്ചിത ദിവസത്തിനകം പണം നൽകണം.'), ('K', 'panel:bank', 'എഴുതിയ കരാർ ഇല്ലെങ്കിൽ വളരെ കുറഞ്ഞ ദിവസങ്ങൾ മാത്രമാണ് പരിധി.'), ('W', 'think:search', 'കരാറിൽ പറഞ്ഞില്ലെങ്കിലും വൈകിയാൽ അധിക തുക ലഭിക്കുമോ?'), ('K', 'panel:notice', 'വൈകി നൽകുന്ന തുകയ്ക്ക് റിസർവ് ബാങ്ക് നിരക്കിന്റെ അടിസ്ഥാനത്തിൽ പലിശ ബാധകമാണ്.'), ('K', 'panel:scale', 'നിയമപരമായ ഈ വ്യവസ്ഥ കരാറിൽ വ്യക്തതയില്ലാത്തപ്പോഴും ബാധകമായി വരാം.'), ('W', 'gag:shake', 'ഇത് വലിയൊരു പാഠമാണല്ലോ, ഇനി മുതൽ ശ്രദ്ധിക്കണം!'), ('K', 'react:smile', 'എല്ലാ ബിസിനസ് കരാറുകളിലും പണം നൽകേണ്ട തീയതി കൃത്യമായി വെക്കുക.'), ('W', 'close', 'തീർച്ചയായും അടുത്ത കരാർ മുതൽ ഇത് പാലിക്കാം.')],
 'പണമിടപാട് കൃത്യമാക്കൂ,\nകാലതാമസം ഒഴിവാക്കൂ.', topics.CTAS['clause'][1], example='ഷമീന', theme='faq', opener='clock',
 cap_ml='കരാറിൽ പണം നൽകേണ്ട തീയതി ഇല്ലെങ്കിൽ ബിസിനസ് സ്ഥാപനങ്ങൾക്ക് എന്ത് സംഭവിക്കും? നിയമപരമായ കാര്യങ്ങൾ അറിയൂ.',
 cap_en='Ensure payment terms and timelines are clearly stated in every business agreement to avoid delays.',
 cap_mg='പണം വൈകുന്നതുമായി ബന്ധപ്പെട്ട് ഷമീനയ്ക്ക് എന്താണ് അറിയേണ്ടത്? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.')

