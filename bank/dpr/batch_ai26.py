# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd308', 'term_loan', 'B', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആർ മാത്രം മതിയോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോൺ ചോദിക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, അത് മാത്രമാണോ ബാങ്ക് പരിശോധിക്കുന്നത്?'), ('A', 'A', 'ഇല്ല, പ്രൊജക്ട് റിപ്പോർട്ടിനൊപ്പം സിഎംഎ ഡാറ്റയും വേണം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമാണെങ്കിൽ ലോൺ നടപടികൾ എളുപ്പമാകും.')],
 'കണക്കുകൾ വ്യക്തമാക്കുക\nബാങ്ക് നടപടികൾ എളുപ്പമാക്കൂ', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ടും സിഎംഎ ഡാറ്റയും എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കാം. ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് പങ്കുവെക്കൂ.',
 cap_en='Learn how to prepare project reports and CMA data for bank loans. Share this with your business friends.',
 cap_mg='Bank loaninu project reportum CMA datayum engane thayarakanam ennu nokam. Ee vivarangal share cheyyu.')

duo('dpd309', 'pmegp_dpr', 'A', 'home', 'പി.എം.ഇ.ജി.പി പുതിയ അപേക്ഷകൾ\nതൽക്കാലം ലഭ്യമല്ല', [('A', 'wide', 'അരുണേ, പുതിയ അപേക്ഷകൾ നൽകാൻ ഇപ്പോൾ സാധിക്കില്ല.'), ('V', 'V', 'സ്നേഹേ, എങ്കിൽ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാമോ?'), ('A', 'A', 'തീർച്ചയായും, മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുമ്പോൾ ഉപകരിക്കും.'), ('V', 'wide', 'ഇതിനിടയിൽ മുദ്ര ലോണിനെക്കുറിച്ച് ബാങ്കിൽ ചോദിക്കാം.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nവെക്കുക ബാങ്കുമായി സംസാരിക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='പി.എം.ഇ.ജി.പി പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമാകാത്ത സാഹചര്യത്തിൽ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Know how to keep your project report ready while PMEGP fresh applications are temporarily unavailable.',
 cap_mg='PMEGP puthiya apekshakal thalkalam labhyamakatha sahacharyathil project report thayaraki vekkunnu.')

duo('dpd310', 'working_capital', 'A', 'classroom', 'വർക്കിംഗ് ക്യാപിറ്റലിന് സിഎംഎ ഡാറ്റ\nഎന്തിന്?', [('A', 'wide', 'ആദർശേ, കമ്പനിയുടെ ദൈനംദിന ചെലവുകൾക്ക് ലോൺ എടുത്തു.'), ('V', 'V', 'നിമ്മീ, ബാങ്ക് എന്തിനാണ് സിഎംഎ ഡാറ്റ ചോദിക്കുന്നത്?'), ('A', 'A', 'ഫണ്ടുകളുടെ വരവുംപോക്കും പരിശോധിക്കാനാണ് ഇത്.'), ('V', 'wide', 'കണക്കുകൾ തമ്മിൽ പൊരുത്തമുണ്ടെന്ന് ഉറപ്പാക്കണം.')],
 'കണക്കുകൾ പരിശോധിക്കുക\nബാങ്ക് സംശയങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് സിഎംഎ ഡാറ്റ എങ്ങനെ സഹായിക്കുന്നു എന്ന് മനസ്സിലാക്കാം.',
 cap_en='Understand how CMA data helps in working capital loans.',
 cap_mg='Working capital loanukalkku CMA data engane sahakarikkunnu ennu manasilakkam.')
