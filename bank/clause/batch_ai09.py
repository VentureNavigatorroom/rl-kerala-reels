# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld060', 'about_to_sign', 'A', 'office', 'കമ്പനി കരാറിൽ സോഴ്സ് കോഡ് എഴുതിയോ?', [('A', 'wide', 'രാഹുലേ, പണി കഴിഞ്ഞാൽ സോഴ്സ് കോഡ് തരണമെന്ന് കരാറിലില്ല.'), ('V', 'V', 'നേഹ, അത് വെണ്ടറുടെ കയ്യിൽ തന്നെയാണോ?'), ('A', 'A', 'പണം പൂർണ്ണമായി കൊടുത്താൽ കോഡ് കമ്പനിക്ക് കിട്ടണം.'), ('V', 'wide', 'കരാറിൽ ഇത് കൃത്യമായി എഴുതി വെക്കുക.')],
 'സോഴ്സ് കോഡ് കമ്പനിയുടേത്;\nപണം കൊടുത്താൽ ഉടൻ വാങ്ങുക.', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്വെയർ പണി തീർന്നിട്ടും സോഴ്സ് കോഡ് കിട്ടിയില്ലേ? കരാർ ഒപ്പിടും മുൻപ് ഈ കാര്യം ശ്രദ്ധിക്കൂ.',
 cap_en='Did you check the source code clause in your software agreement before signing?',
 cap_mg='Software work kazhinjittum source code kittiyille? Contract olipidum munp ee karyam shradhikkuk.')

duo('cld063', 'lease_franchise', 'A', 'home', 'കട പൂട്ടിയിട്ടും വാടക നൽകേണ്ടി\nവരുമോ?', [('A', 'wide', 'അരുണേ, വാടക കരാറിലെ ലോക്ക്-ഇൻ വ്യവസ്ഥകൾ നോക്കൂ.'), ('V', 'V', 'സ്നേഹേ, ഇടയ്ക്ക് മുറിച്ചാൽ ബാധ്യത വരുമോ?'), ('A', 'A', 'കാലാവധി തീരും മുൻപ് ഒഴിയുന്നതിനുള്ള വ്യവസ്ഥകൾ അറിയുക.'), ('V', 'wide', 'കരാറിലെ നിബന്ധനകൾ മുൻകൂട്ടി വായിക്കുക.')],
 'ലോക്ക്-ഇൻ കാലയളവ് നോക്കുക;\nവാടക കരാർ ശ്രദ്ധയോടെ ഒപ്പിടുക.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കട ഒഴിഞ്ഞാലും വാടക നൽകേണ്ടി വരുന്ന ലോക്ക്-ഇൻ വ്യവസ്ഥകൾ വാടക കരാറിൽ ഉണ്ടോ എന്ന് നോക്കൂ.',
 cap_en='Check lock-in clauses in your lease agreement before closing the shop.',
 cap_mg='Kada ozhinjalum vaadaka nalkendi varunna lock-in vyavasthakal vaadaka contractil undo ennu nokku.')

duo('cld064', 'dev_contract', 'B', 'metro', 'ആപ്പ് പണിക്ക് കൃത്യമായ ഡെഡ്\u200cലൈൻ\nഉണ്ടോ?', [('A', 'wide', 'കിരണേ, ഡെലിവറി തീയതി കൃത്യമായി എഴുതിയിട്ടില്ല.'), ('V', 'V', 'അഞ്ജലീ, ജോലി നീണ്ടുപോയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'സ്വീകാര്യതയ്ക്കുള്ള മാനദണ്ഡങ്ങൾ കരാറിലുണ്ടാകണം.'), ('V', 'wide', 'വ്യക്തമായ സ്കോപ്പ് നൽകി കരാർ ഉണ്ടാക്കുക.')],
 'ഡെലിവറി തീയതി വ്യക്തമാക്കുക;\nസ്കോപ്പ് കൃത്യമായി എഴുതുക.', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ആപ്പ് വികസന കരാറിൽ കൃത്യമായ ഡെഡ്\u200cലൈൻ ഇല്ലെങ്കിൽ ജോലികൾ നീണ്ടുപോകാം.',
 cap_en='Does your app development agreement have clear delivery deadlines and scope?',
 cap_mg='App development contractil krithyaya deadline illengil jolikal neendupokam.')

duo('cld065', 'about_to_sign', 'A', 'office', 'കരാറിലെ പരിധിയില്ലാത്ത ബാധ്യത', [('A', 'wide', 'രാഹുലേ, നഷ്ടപരിഹാര തുകയ്ക്ക് പരിധി വെക്കാത്ത കരാറുകൾ.'), ('V', 'V', 'നേഹ, ഇത് വലിയ സാമ്പത്തിക ബാധ്യതയാകാം.'), ('A', 'A', 'ബാധ്യതകൾക്ക് പരിധി നിശ്ചയിക്കുക.'), ('V', 'wide', 'മറഞ്ഞിരിക്കുന്ന നഷ്ടങ്ങൾ ഒഴിവാക്കുക.')],
 'ബാധ്യതകൾക്ക് പരിധി വെക്കുക;\nനഷ്ടപരിഹാരം വ്യക്തമാക്കുക.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കരാറുകളിൽ ബാധ്യതയ്ക്ക് പരിധി ഇല്ലാതിരിക്കുന്നത് സ്ഥാപനത്തിന് വലിയ റിസ്കാണ്.',
 cap_en='Unlimited liability clauses in agreements can put your business at major risk.',
 cap_mg='Contractsil badhyathakku paridhi illathirikkunnathu stapanathukku valiya risk aanu.')

duo('clt066', 'term_sheet', 'A', 'office', '3 കാര്യം: ടേം ഷീറ്റ് ഒപ്പിടും മുൻപ്', [('A', 'wide', 'രാഹുലേ, ഷെയർഹോൾഡർ വ്യവസ്ഥകൾ പരിശോധിക്കുക.'), ('V', 'V', 'നേഹ, വെസ്റ്റിംഗ് നിബന്ധനകൾ മനസ്സിലാക്കുക.'), ('A', 'A', 'വ്യറ്റോ പവറുകൾ പരിശോധിക്കുക.'), ('V', 'wide', 'കരാറിലെ ഓരോ വരിയും ശ്രദ്ധിക്കുക.')],
 'ടേം ഷീറ്റ് പരിശോധിക്കുക;\nവിദഗ്ദ്ധ അഭിപ്രായം തേടുക.', topics.CTAS['clause'][0], theme='tip',
 cap_ml='ഇൻവെസ്റ്റർ ടേം ഷീറ്റിൽ ഒപ്പിടും മുൻപ് ഈ 3 കാര്യങ്ങൾ 반드시 പരിശോധിക്കൂ.',
 cap_en='3 things to check before signing an investor term sheet for your startup.',
 cap_mg='Investor term sheetil olipidum munp ee 3 karyangal kandethuka.')

toon('clx15', 'term_sheet', 'B', {'A': 'ഷെറിൻ', 'B': 'അപ്പൂപ്പൻ'}, 'ഇൻവെസ്റ്റർ ടേം ഷീറ്റ്\nലിക്വിഡേഷൻ പ്രിഫറൻസ്\nശ്രദ്ധിക്കുക', [('A', 'അപ്പൂപ്പേ, ഇൻവെസ്റ്റർ ടേം ഷീറ്റിലെ 1x ലിക്വിഡേഷൻ പ്രിഫറൻസ് എന്നാൽ എന്താണ്?'), ('B', 'അനഘേ, കമ്പനി വിൽക്കുമ്പോൾ നിക്ഷേപകന് ആദ്യം പണം നൽകുന്ന വ്യവസ്ഥയാണിത്.'), ('A', 'ഇത് സ്ഥാപകരെ എങ്ങനെയാണ് ബാധിക്കുന്നത്?'), ('B', 'ഇതിൽ നോൺ-പാർട്ടിസിപ്പേറ്റിംഗ് രീതിയാണ് സ്ഥാപകർക്ക് കൂടുതൽ അനുയോജ്യമായത്.')],
 {'title': 'ടേം ഷീറ്റ് വ്യവസ്ഥകൾ', 'rows': [('ലിക്വിഡേഷൻ', 'പ്രിഫറൻസ് അറിയുക'), ('പാർട്ടിസിപ്പേറ്റിംഗ്', 'വ്യവസ്ഥകൾ പരിശോധിക്കുക'), ('സ്ഥാപകർ', 'അനുയോജ്യമായത് തിരഞ്ഞെടുക്കുക')], 'total': ('നിക്ഷേപം', 'വ്യക്തത ഉറപ്പാക്കുക')},
 ['ലിക്വിഡേഷൻ പ്രിഫറൻസ് വ്യവസ്ഥകൾ മനസിലാക്കുക.', 'സ്ഥാപകരുടെ താൽപ്പര്യങ്ങൾ സംരക്ഷിക്കുന്ന നിബന്ധനകൾ വെക്കുക.'],
 'ടേം ഷീറ്റ് പരിശോധിക്കുക\nനിയമ സഹായം തേടുക.', topics.CTAS['clause'][1], mentor='B', series='ഷെറിന്റെ കരാർ പാഠങ്ങൾ', ep=15, next='അടുത്ത കരാർ പാഠം', scene='shop', theme='faq',
 cap_ml='ഷെറിന്റെ കരാർ പാഠങ്ങൾ, എപ്പിസോഡ് 15: ഇൻവെസ്റ്റർ ടേം ഷീറ്റിലെ വ്യവസ്ഥകൾ ശ്രദ്ധിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nCLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Sherin's Contract Lessons, episode 15: Investor term sheet clauses. Comment CLAUSE.",
 cap_mg="Sherin's Contract Lessons, episode 15: Investor terms. Comment CLAUSE.")

