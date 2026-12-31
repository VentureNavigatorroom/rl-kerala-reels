# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld127', 'lease_franchise', 'A', 'office', 'കടയുടെ വാടക കരാറിൽ ലോക്ക്-ഇൻ പിരീഡ്\nഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കട ഒഴിഞ്ഞാലും ബാക്കി മാസത്തെ വാടക നൽകണം എന്ന് കരാറിൽ ഉണ്ടോ?'), ('V', 'V', 'നേഹ, അത് എങ്ങനെ ഒഴിവാക്കാൻ പറ്റും?'), ('A', 'A', 'മുൻകൂട്ടി ഒഴിഞ്ഞാൽ നൽകേണ്ട തുക എത്ര എന്ന് കരാറിൽ വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വലിയ തുക നഷ്ടപ്പെടാം.')],
 'വാടക കരാർ ഒപ്പിടും മുൻപ്\nലോക്ക്-ഇൻ വ്യവസ്ഥകൾ നോക്കൂ', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കടയുടെ വാടക കരാർ ഒപ്പിടുമ്പോൾ ലോക്ക്-ഇൻ വ്യവസ്ഥകൾ ശ്രദ്ധിക്കണം. മുൻകൂട്ടി ഒഴിഞ്ഞാൽ വരുന്ന ബാധ്യതകൾ വ്യക്തമായിരിക്കണം. ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് പങ്കുവെയ്ക്കൂ.',
 cap_en='Check the lock-in clause in your commercial lease agreement carefully before signing. Clear exit terms prevent heavy unexpected losses. Share this with your business friends.',
 cap_mg='കടയുടെ വാടക കരാർ ഒപ്പിടുമ്പോൾ ലോക്ക്-ഇൻ വ്യവസ്ഥകൾ ശ്രദ്ധിക്കണം. മുൻകൂട്ടി ഒഴിഞ്ഞാൽ വരുന്ന ബാധ്യതകൾ വ്യക്തമായിരിക്കണം. ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് പങ്കുവെയ്ക്കൂ.')

duo('cld128', 'dev_contract', 'B', 'library', 'ആപ്പ് നിർമ്മിക്കാൻ കൊടുത്തു, ഡെലിവറി\nതീയതി ഇല്ലേ?', [('A', 'wide', 'അനൂപേ, സോഫ്റ്റ്വെയർ പണി പൂർത്തിയാക്കേണ്ട തീയതി കരാറിൽ ഇല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എങ്ങനെ പണി നടക്കും?'), ('A', 'A', 'ഓരോ ഘട്ടവും തീർക്കേണ്ട തീയതിയും സ്വീകരിക്കുന്നതിനുള്ള മാനദണ്ഡങ്ങളും കരാറിൽ വേണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലെങ്കിൽ പണി നീണ്ടുപോകും.')],
 'കൃത്യമായ ഡെഡ്ലൈൻ ഇല്ലാതെ\nകരാർ ഒപ്പിടരുത്', topics.CTAS['clause'][1], theme='crm',
 cap_ml='സോഫ്റ്റ്വെയർ വികസന കരാറുകളിൽ കൃത്യമായ ഡെഡ്ലൈനും ഘട്ടങ്ങളും വ്യക്തമാക്കണം. ഇത് വലിയ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Software development contracts must clearly define delivery timelines and milestones to avoid disputes. Share this important tip with your network.',
 cap_mg='സോഫ്റ്റ്വെയർ വികസന കരാറുകളിൽ കൃത്യമായ ഡെഡ്ലൈനും ഘട്ടങ്ങളും വ്യക്തമാക്കണം. ഇത് വലിയ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.')

duo('cld129', 'term_sheet', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ കരാറിലെ ലിക്വിഡേഷൻ\nപ്രിഫറൻസ് എന്താണ്?', [('A', 'wide', 'ശ്യാമേ, കമ്പനി വിൽക്കുമ്പോൾ ആർക്ക് ആദ്യം പണം കിട്ടും?'), ('V', 'V', 'ആര്യേ, അത് ഇൻവെസ്റ്റർക്ക് അല്ലേ?'), ('A', 'A', '1എക്സ് നോൺ-പർട്ടിസിപ്പേറ്റിംഗ് വ്യവസ്ഥയാണ് സ്ഥാപകർക്ക് കൂടുതൽ അനുയോജ്യം.'), ('V', 'wide', 'ഇത് കൃത്യമായി മനസ്സിലാക്കണം.')],
 'നിക്ഷേപകരുടെ വ്യവസ്ഥകൾ\nനേരത്തെ മനസ്സിലാക്കുക', topics.CTAS['clause'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ കരാറിലെ ലിക്വിഡേഷൻ പ്രിഫറൻസ് വ്യവസ്ഥകൾ സ്ഥാപകർ അറിഞ്ഞിരിക്കണം. കമ്പനി വിൽക്കുമ്പോൾ പണം വീതിക്കുന്നത് എങ്ങനെയെന്ന് ഇത് തീരുമാനിക്കുന്നു.',
 cap_en='Founders must understand liquidation preference clauses in investor agreements before raising funds. It dictates how proceeds are distributed during an exit.',
 cap_mg='ഇൻവെസ്റ്റർ കരാറിലെ ലിക്വിഡേഷൻ പ്രിഫറൻസ് വ്യവസ്ഥകൾ സ്ഥാപകർ അറിഞ്ഞിരിക്കണം. കമ്പനി വിൽക്കുമ്പോൾ പണം വീതിക്കുന്നത് എങ്ങനെയെന്ന് ഇത് തീരുമാനിക്കുന്നു.')
