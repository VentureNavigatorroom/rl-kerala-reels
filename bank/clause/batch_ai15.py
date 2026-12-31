# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld101', 'term_sheet', 'A', 'metro', 'ഇൻവെസ്റ്റർ വരുന്നത് പേടിയാണോ?\nടേം ഷീറ്റ് അറിയാമോ?', [('A', 'wide', 'കിരണേ, ബിസിനസ്സിലേക്ക് ആളുകൾ പണം ഇറക്കാൻ വരുമ്പോൾ...'), ('V', 'V', 'അഞ്ജലീ, ടേം ഷീറ്റിലെ നിബന്ധനകൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ലിക്വിഡേഷൻ പ്രിഫറൻസ് എന്താണെന്ന് അറിയാമോ?'), ('V', 'wide', 'സ്ഥാപകരുടെ അവകാശങ്ങൾ നഷ്ടപ്പെടാതെ നോക്കണം.')],
 'ടേം ഷീറ്റ് ഒപ്പിടും മുൻപ്\nഓരോ വരിയും വായിക്കുക.', topics.CTAS['clause'][0], theme='new',
 cap_ml='നിക്ഷേപകർ വരുമ്പോൾ ടേം ഷീറ്റിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന വ്യവസ്ഥകൾ എന്തൊക്കെയാണ്? CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understanding term sheet clauses like liquidation preference before taking investments. Comment CLAUSE.',
 cap_mg='Nishepakar varumbol term sheet il sradhikkenda karyangal enthellanu arinjirikkanam. Comment CLAUSE.')

duo('cld102', 'lease_franchise', 'B', 'home', 'കട പൂട്ടിയാലും വാടക നൽകണോ?\nലോക്ക്-ഇൻ പിരീഡ്', [('A', 'wide', 'അരുണേ, കട പൂട്ടിയിട്ടും വാടക നൽകേണ്ടി വരുന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, കരാറിൽ ലോക്ക്-ഇൻ പിരീഡ് ഉണ്ടെങ്കിൽ നൽകേണ്ടി വരും.'), ('A', 'A', 'വർഷാവർഷം വാടക കൂട്ടുന്നതും ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'ഒപ്പിടും മുൻപ് ഈ നിബന്ധനകൾ മാറ്റാൻ പറയുക.')],
 'വാടക കരാർ ഒപ്പിടും മുൻപ്\nലോക്ക്-ഇൻ വ്യവസ്ഥ നോക്കുക.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കട പൂട്ടിയാലും വാടക നൽകേണ്ടി വരുന്ന ലോക്ക്-ഇൻ വ്യവസ്ഥകൾ എങ്ങനെ ഒഴിവാക്കാം? REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you still have to pay rent after closing a shop due to lock-in clauses? Comment REDFLAG.',
 cap_mg='Kada pootiyalum vadaka nalkendi varunna lock-in vyavasthakal ethre sankadamundakkunnu? Comment REDFLAG.')

duo('cld104', 'late_payment', 'A', 'classroom', 'പണി ചെയ്തു തീർത്തിട്ടും\nകൂലി കിട്ടിയില്ലേ?', [('A', 'wide', 'ആദർശേ, കരാർ പെട്ടെന്ന് നിർത്തിയാൽ ചെയ്ത പണിക്ക് കൂലി കിട്ടുമോ?'), ('V', 'V', 'നിമ്മീ, അത് കരാറിലെ ടെർമിനേഷൻ വ്യവസ്ഥയെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'റദ്ദാക്കിയാലും ചെയ്ത ജോലിക്ക് പണം കിട്ടണം.'), ('V', 'wide', 'ഇക്കാര്യം കരാറിൽ വ്യക്തമായി എഴുതി വെക്കണം.')],
 'കരാർ നിർത്തിയാലും ചെയ്ത\nപണിക്ക് കൂലി ലഭിക്കണം.', topics.CTAS['clause'][0], theme='crm',
 cap_ml='ഇടയ്ക്ക് വെച്ച് കരാർ റദ്ദാക്കിയാൽ ചെയ്ത ജോലിക്കുള്ള പണം കിട്ടുമോ? ഈ അറിവ് കൂട്ടുകാരിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Will you get paid for work done if a contract is terminated abruptly? Send this to a friend starting a business.',
 cap_mg='Idaykku vechu karar raddakkiyal cheytha jolikkulla panam kittumo? Send this reel to a friend starting a business.')

