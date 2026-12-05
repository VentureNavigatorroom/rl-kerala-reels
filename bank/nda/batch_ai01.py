# nda: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd050', 'agency_client', 'B', 'office', 'ഇന്റർനെറ്റിൽ ഉള്ള\nവിവരത്തിന് NDA\nനടക്കുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ വെബ്സൈറ്റിലെ കാര്യങ്ങൾക്കും NDA വെക്കാൻ പറ്റില്ലേ?'), ('V', 'V', 'നേഹ, ഇല്ല, പബ്ലിക് ആയി ഉള്ള കാര്യങ്ങൾക്ക് NDA സംരക്ഷണം കിട്ടില്ല.'), ('A', 'A', 'അപ്പോൾ രഹസ്യമായ പുതിയ പ്ലാനുകൾ മാത്രം ഉൾപ്പെടുത്തിയാൽ മതിയോ?'), ('V', 'wide', 'അതെ, ആർക്കും അറിയാത്ത ബിസിനസ് രഹസ്യങ്ങൾക്കായിരിക്കണം കരാർ.')],
 'പൊതുവിവരത്തിന്\nNDA ബാധകമല്ല', topics.CTAS['nda'][0], theme='new',
 cap_ml='എല്ലാവർക്കും അറിയാവുന്ന കാര്യങ്ങൾ NDA വഴി സംരക്ഷിക്കാൻ കഴിയില്ല. രഹസ്യ സ്വഭാവമുള്ള വിവരങ്ങൾ മാത്രം കരാറിൽ ഉൾപ്പെടുത്തുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Information already in the public domain cannot be protected by an NDA. Only include truly confidential info in your contract. Comment with your doubts.',
 cap_mg='Internetil ulla karyangalkku NDA veykan pattilla. Rahasya vivarangal mathram karayil ulpeduthuka. Samshayam comment cheyyu.')

duo('ndd051', 'vendor_supplier', 'B', 'metro', 'മറ്റൊരാൾ കണ്ടെത്തിയ\nകാര്യത്തിന് NDA\nബാധകമാണോ?', [('A', 'wide', 'കിരണേ, സപ്ലയർ ഈ ഫോർമുല തനിയെ കണ്ടെത്തിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'അഞ്ജലീ, അവർ സ്വതന്ത്രമായി വികസിപ്പിച്ചതാണെങ്കിൽ NDA ബാധകമാകില്ല.'), ('A', 'A', 'അപ്പോൾ കരാറിൽ ഇതിനെ പറ്റി എഴുതി വെക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ, ഇൻഡിപെൻഡന്റ് ഡെവലപ്മെന്റ് ഒഴിവാക്കി തന്നെ എഴുതണം.')],
 'സ്വതന്ത്രമായ അറിവ്\nNDA-യിൽ വരില്ല', topics.CTAS['nda'][0], theme='new',
 cap_ml='മറ്റൊരാൾ സ്വന്തമായി കണ്ടെത്തിയ വിവരങ്ങൾക്ക് മേൽ നമുക്ക് അവകാശം പറയാൻ കഴിയില്ല. NDA തയ്യാറാക്കുമ്പോൾ ഇത്തരം ഒഴിവാക്കലുകൾ ശ്രദ്ധിക്കുക. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Information independently developed by another party is an exclusion in most NDAs. Be clear about these clauses in your contract. Ask your questions.',
 cap_mg='Oral swanthamayi kandethiya karyangal NDA-il varilla. Karar thayyarakkumbol ithu sredhikkanam. Samshayam comment cheyyu.')

duo('ndd052', 'employee_nda', 'A', 'library', 'NDA ലംഘിച്ചാൽ\nകോടതി തടയുമോ?', [('A', 'wide', 'അനൂപേ, സ്റ്റാഫ് രഹസ്യങ്ങൾ പുറത്തുവിട്ടാൽ നമുക്ക് എന്ത് ചെയ്യാൻ പറ്റും?'), ('V', 'V', 'ഗ്രീഷ്മേ, കോടതിയിൽ നിന്ന് ഇൻജങ്\u200cഷൻ ഓർഡർ വാങ്ങി അത് തടയാം.'), ('A', 'A', 'കരാറിൽ ഇതിനെ പറ്റി മുൻകൂട്ടി എഴുതി വെക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ, ലംഘനം ഉണ്ടായാൽ തടയാനുള്ള അവകാശം കരാറിൽ വേണം.')],
 'രഹസ്യങ്ങൾ സംരക്ഷിക്കാൻ\nഇൻജങ്\u200cഷൻ വാങ്ങാം', topics.CTAS['nda'][1], theme='faq',
 cap_ml='NDA ലംഘനം ഉണ്ടായാൽ കോടതി വഴി ഇൻജങ്\u200cഷൻ ഓർഡർ നേടാൻ സാധിക്കും. കരാർ കൃത്യമായി ഡ്രാഫ്റ്റ് ചെയ്യേണ്ടത് അത്യാവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='You can seek an injunction from court if an NDA is breached. Proper drafting is essential for legal remedies. Comment for more info.',
 cap_mg='NDA langhichal court vazhi injunction vangi thadayam. Karar nannayi draft cheyyanam. Kooduthal ariyan comment cheyyu.')

duo('ndt053', 'agency_client', 'A', 'classroom', '3 കാര്യം:\nNDA തയ്യാറാക്കുമ്പോൾ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ആദർശേ, ക്ലയന്റിന് അയക്കും മുമ്പ് NDA-യിൽ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നിമ്മീ, വിവരങ്ങൾ, കാലാവധി, ഒഴിവാക്കലുകൾ എന്നിവ കൃത്യമാക്കുക.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും രഹസ്യമായി വെക്കാൻ പറ്റില്ല എന്ന് കേട്ടു.'), ('V', 'wide', 'അതെ, പബ്ലിക് ആയ കാര്യങ്ങൾ കരാറിൽ നിന്ന് ഒഴിവാക്കണം.')],
 'കൃത്യമായ വ്യവസ്ഥകൾ\nസുരക്ഷ നൽകും', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ഒരു NDA തയ്യാറാക്കുമ്പോൾ രഹസ്യ വിവരങ്ങളുടെ നിർവ്വചനവും കാലാവധിയും കൃത്യമായിരിക്കണം. പബ്ലിക് വിവരങ്ങൾ ഒഴിവാക്കാൻ മറക്കരുത്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en="When drafting an NDA, define confidential info clearly and set a duration. Don't forget to list exclusions. Comment to learn more.",
 cap_mg='NDA thayyarakkumbol vivarangalum kalavadhiyum vyakthamakanam. Public information ozhivakkanam. Kooduthal ariyan comment cheyyu.')

