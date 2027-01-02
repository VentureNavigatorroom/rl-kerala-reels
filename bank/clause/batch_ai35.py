# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld188', 'term_sheet', 'A', 'office', 'ഇൻവെസ്റ്റർ നൽകുന്ന ടേം ഷീറ്റിൽ\nആ കൺട്രോൾ നോക്കിയോ?', [('A', 'wide', 'രാഹുലേ, ഫണ്ടിലേക്ക് ഇറങ്ങുമ്പോൾ കൺട്രോൾ പോകും.'), ('V', 'V', 'നേഹ, റിസർവ്ഡ് മാറ്റേഴ്സ് എവിടെയാണ്?'), ('A', 'A', 'ചില കാര്യങ്ങൾക്ക് ഇൻവെസ്റ്ററുടെ സമ്മതം വേണം.'), ('V', 'wide', 'തീരുമാനങ്ങൾ എടുക്കുമ്പോൾ ഈ കാര്യം അറിയുക.')],
 'കരാർ നോക്കി\nതീരുമാനിക്കുക', topics.CTAS['clause'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർ തരുന്ന ടേം ഷീറ്റിൽ കൺട്രോൾ സംബന്ധിച്ച് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. റിസർവ്ഡ് മാറ്റേഴ്സ് എന്താണെന്ന് നോക്കാം.',
 cap_en='Check the reserved matters in the term sheet before you sign.',
 cap_mg='ടേം ഷീറ്റിൽ റിസർവ്ഡ് മാറ്റേഴ്സ് നോക്കുക. REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.')

duo('cld189', 'dev_contract', 'B', 'library', 'ആപ്പ് നിർമ്മിച്ചു നൽകാം എന്ന്\nപറഞ്ഞ് കരാർ ഒപ്പിട്ടോ?', [('A', 'wide', 'അനൂപേ, ഡെലിവേബിൾസ് കൃത്യമായി പറഞ്ഞിട്ടുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഡെഡ്\u200cലൈൻ കഴിഞ്ഞാൽ പിന്നെ എന്ത്?'), ('A', 'A', 'ആക്സെപ്റ്റൻസ് ക്രൈറ്റീരിയ എഴുതണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത സ്കോപ്പ് വലിയ കുഴപ്പമാണ്.')],
 'സ്കോപ്പ് കൃത്യമായി\nഎഴുതുക', topics.CTAS['clause'][0], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മാണ കരാറുകളിൽ സ്കോപ്പ് വ്യക്തത ഇല്ലാത്തത് വലിയ പ്രശ്നമാണ്. അറിഞ്ഞിരിക്കേണ്ട ചില കാര്യങ്ങൾ.',
 cap_en='Avoid vague scope in development contracts.',
 cap_mg='ആപ്പ് കരാറിൽ സ്കോപ്പ് കൃത്യമാക്കുക. CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.')

duo('cld192', 'lease_franchise', 'B', 'metro', 'കട വാടകയ്ക്ക് എടുക്കുമ്പോൾ\nആ ലോക്ക്-ഇൻ നോക്കിയോ?', [('A', 'wide', 'കിരണേ, ഇടയ്ക്ക് വെച്ച് ഒഴിഞ്ഞുപോയാലോ?'), ('V', 'V', 'അഞ്ജലീ, മുഴുവൻ വാടകയും നൽകേണ്ടി വരും.'), ('A', 'A', 'ലോക്ക്-ഇൻ പിരിയഡ് ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'കരാർ വായിച്ചു മാത്രം ഒപ്പിടുക.')],
 'ലോക്ക്-ഇൻ കാലാവധി\nശ്രദ്ധിക്കുക', topics.CTAS['clause'][0], theme='new',
 cap_ml='കട വാടകയ്ക്ക് എടുക്കുമ്പോൾ ലോക്ക്-ഇൻ പീരിയഡും മറ്റ് നിബന്ധനകളും ശ്രദ്ധിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en='Check the lock-in period before taking a shop on lease.',
 cap_mg='വാടക കരാറിലെ ലോക്ക്-ഇൻ ശ്രദ്ധിക്കുക. CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.')
