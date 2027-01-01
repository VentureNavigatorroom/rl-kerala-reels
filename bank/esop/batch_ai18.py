# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd175', 'first_hires', 'A', 'office', 'ESOP ഓപ്ഷൻ വാങ്ങുമ്പോൾ നികുതി വരുമോ?', [('A', 'wide', 'രാഹുലേ, ഷെയർ വിലയും എക്സർസൈസ് വിലയും തമ്മിലുള്ള വ്യത്യാസം.'), ('V', 'V', 'നേഹ, ഇത് ശമ്പളമായിട്ടാണോ കാണുന്നത്?'), ('A', 'A', 'അതെ, പെർക്വിസിറ്റ് ആയിട്ടാണ് നികുതി കണക്കാക്കുന്നത്.'), ('V', 'wide', 'ഓപ്ഷൻ എടുത്ത ഉടൻ തന്നെ നികുതി വരും.')],
 'ശമ്പളമായി കണക്കാക്കും\nശ്രദ്ധിക്കുക', topics.CTAS['esop'][0], theme='crm',
 cap_ml='ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ നികുതി വരുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ഇതുപോലുള്ള സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Understand how tax works when you exercise your options. Drop your questions below.',
 cap_mg='Option exercise cheyyumbol tax varunnathu engane enn nokkam.ee doubts thazhe chodikko.')

duo('esd177', 'esop_employee', 'A', 'rooftop', 'IMB സർട്ടിഫിക്കറ്റ് ഇല്ലാതെ നികുതി\nനീട്ടാമോ?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാർട്ടപ്പ് അംഗീകാരം മാത്രം പോരെന്ന് അറിയാമോ?'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്ത് സർട്ടിഫിക്കറ്റ് വേണം?'), ('A', 'A', 'ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡ് സർട്ടിഫിക്കറ്റ് നിർബന്ധമാണ്.'), ('V', 'wide', 'എങ്കിൽ മാത്രമേ നികുതി അടക്കുന്നത് നീട്ടി വെക്കാൻ പറ്റൂ.')],
 'IMB സർട്ടിഫിക്കറ്റ്\nനിർബന്ധം', topics.CTAS['esop'][0], theme='new',
 cap_ml='നികുതി അടക്കുന്നത് നീട്ടി വെക്കാൻ ഏത് സർട്ടിഫിക്കറ്റാണ് വേണ്ടത്? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Which certificate is needed to defer tax payment? Send this to your business friends.',
 cap_mg='Tax adakkunnathu neetti vekkan ethu certificate aanu vendaathu? Ithu friendsinu ayach kodukku.')

duo('esd178', 'investor_pool', 'B', 'classroom', 'ESOP പൂൾ നിക്ഷേപകർ പരിശോധിക്കുന്നത്\nഎപ്പോൾ?', [('A', 'wide', 'ആദർശേ, കമ്പനിയുടെ കാപ്പ് ടേബിൾ നോക്കുമ്പോഴാണ് ഇത് കാണുക.'), ('V', 'V', 'നിമ്മീ, പൂൾ വലുതായാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'സ്ഥാപകരുടെ ഓഹരി ശതമാനം കുറയാൻ ഇത് കാരണമാകും.'), ('V', 'wide', 'നിക്ഷേപകർക്ക് മുന്നിൽ ഇത് വ്യക്തമായി കാണിക്കും.')],
 'കാപ്പ് ടേബിൾ\nശ്രദ്ധിക്കുക', topics.CTAS['esop'][1], theme='crm',
 cap_ml='നിക്ഷേപകർ കാപ്പ് ടേബിൾ പരിശോധിക്കുമ്പോൾ ESOP പൂൾ എങ്ങനെയെ ബാധിക്കും? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How does the ESOP pool affect investors checking the cap table? Send this to your business friends.',
 cap_mg='Investors cap table check cheyyumbol ESOP pool engane badhikkum? Ithu friendsinu ayach kodukku.')

duo('est180', 'first_hires', 'A', 'home', '3 കാര്യം: ESOP നൽകും മുൻപ്\nഅറിയേണ്ടത്.', [('A', 'wide', 'അരുണേ, ആദ്യം കൃത്യമായ സ്കീം രേഖ തയ്യാറാക്കണം.'), ('V', 'V', 'സ്നേഹേ, പിന്നэ ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിലുള്ള കാലയളവ് നോക്കണം.'), ('A', 'A', 'കുഞ്ഞൻ നിബന്ധനകൾ ഓഫർ ലെറ്ററിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'ഈ നിയമങ്ങൾ പാലിച്ചാൽ കാര്യങ്ങൾ എളുപ്പമാകും.')],
 'കൃത്യമായ സ്കീം\nരേഖപ്പെടുത്തുക', topics.CTAS['esop'][1], theme='tip',
 cap_ml='ESOP നൽകും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the key things to know before granting ESOPs? Send this to your startup friends.',
 cap_mg='ESOP nalkum munp arinjirikkേണ്ട key karyangal enthanenn ariyamo? Ithu friendsinu ayach kodukku.')
