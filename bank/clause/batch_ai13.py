# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld087', 'late_payment', 'B', 'office', '45 ദിവസത്തിൽ കൂടുതൽ പണം വൈകിയോ?', [('A', 'wide', 'രാഹുലേ, സപ്ലയർക്ക് പണം നൽകാൻ കൃത്യമായ ഡെഡ്\u200cലൈൻ വേണം.'), ('V', 'V', 'നേഹ, കരാറിൽ തീയതി ഇല്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'നിയമം അനുസരിച്ച് പണം നൽകേണ്ടത് നിശ്ചിത ദിവസത്തിനുള്ളിലാണ്.'), ('V', 'wide', 'വൈകിയാൽ അധിക തുക നൽകേണ്ടി വരും.')],
 'കൃത്യമായ തീയതി വേണം\nപണം വൈകരുത്', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കരാറിൽ പണം നൽകേണ്ട തീയതി കൃത്യമായി എഴുതിയിട്ടുണ്ടോ? വൈകിയാൽ ഉണ്ടാകുന്ന ബുദ്ധിമുട്ടുകൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ.',
 cap_en='Did you include exact payment dates in your business contracts? Check the rules for delayed payments.',
 cap_mg='Karanil panam nalkenda theeyati ezhuthiyundo? Vakaiyal undakunna prashnangal nokku.')

duo('cld089', 'term_sheet', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ കരാറിൽ അപകടം\nഒളിഞ്ഞിട്ടുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ടേം ഷീറ്റിൽ ചില വാക്കുകൾ ബിസിനസിനെ ബാധിക്കാം.'), ('V', 'V', 'ആര്യേ, ഇത് ഏതൊക്കെ വ്യവസ്ഥകളെയാണ് ബാധിക്കുന്നത്?'), ('A', 'A', 'ലിക്വിഡേഷൻ പ്രിഫറൻസ് പോലുള്ളവ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'സ്ഥാപകരുടെ അവകാശങ്ങൾ സംരക്ഷിക്കണം.')],
 'ടേം ഷീറ്റ് നോക്കണം\nശ്രദ്ധയോടെ ഒപ്പിടുക', topics.CTAS['clause'][1], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാരുമായുള്ള ടേം ഷീറ്റിൽ ഏതൊക്കെ കാര്യങ്ങളാണ് സ്ഥാപകർ പ്രത്യേകം ശ്രദ്ധിക്കേണ്ടത്?',
 cap_en='What startup founders must check in investor term sheets before signing.',
 cap_mg='Investor-marumayulla term sheet-il founders shraddikkenda karyangal.')

duo('cld091', 'dev_contract', 'B', 'metro', 'സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്?', [('A', 'wide', 'കിരണേ, ആപ്പ് പണിഞ്ഞ് കൊടുത്തു, സോഴ്സ് കോഡ് കിട്ടിയോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് കരാറിൽ വ്യക്തമല്ലെങ്കിൽ പണിയാകും.'), ('A', 'A', 'പണം നൽകിക്കഴിഞ്ഞാൽ സോഴ്സ് കോഡ് കമ്പനിക്ക് കിട്ടണം.'), ('V', 'wide', 'ഇത് പ്രധാനപ്പെട്ട ഒരു കാര്യമാണ്.')],
 'സോഴ്സ് കോഡ് വേണം\nകരാറിൽ എഴുതുക', topics.CTAS['clause'][1], theme='faq',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കി നൽകിയ ശേഷം സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ് ഇരിക്കേണ്ടത്?',
 cap_en='Who should own the source code after a software development project is completed?',
 cap_mg='Software undakki nalkiya shesham source code aarude kayilayirikkanam?')
