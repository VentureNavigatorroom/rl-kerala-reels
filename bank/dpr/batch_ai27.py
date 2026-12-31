# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd311', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് DPR ചോദിച്ചപ്പോൾ\nകണക്കുകൾ എവിടെ കൊടുക്കണം?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, ഇതിൽ എന്തൊക്കെ വിവരങ്ങളാണ് പ്രധാനമായും ഉൾപ്പെടുത്തേണ്ടത്?'), ('A', 'A', 'പ്രൊമോട്ടറുടെ വിവരങ്ങളും മെഷീൻ കോസ്റ്റും വിപണി സാധ്യതയും വേണം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ മാത്രമേ ബാങ്ക് പരിശോധന എളുപ്പമാകൂ.')],
 'കണക്കുകൾ കൃത്യമാക്കുക\nബാങ്ക് അനുമതി എളുപ്പമാകും', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Important points to remember when preparing a project report for a bank loan.',
 cap_mg='Bank loaninu project report tharakkumbozha ulla karyangal.')

duo('dpd312', 'pmegp_dpr', 'A', 'library', 'PMEGP പുതിയ അപേക്ഷകൾ\nഇപ്പോൾ ലഭ്യമാണോ?', [('A', 'wide', 'അനൂപേ, പദ്ധതിയുടെ പുതിയ പോർട്ടൽ അപ്ഡേറ്റുകൾ വരുന്നത് വരെ അപേക്ഷകൾ തൽക്കാലം ഇല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്കിൽ ഈ സമയം പുതിയ യൂണിറ്റിനായി എന്ത് ചെയ്യണം?'), ('A', 'A', 'പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുകയാണ് വേണ്ടത്.'), ('V', 'wide', 'മറ്റ് വായ്പാ സാധ്യതകളെ കുറിച്ച് ബാങ്കിൽ ചോദിച്ചു നോക്കാം.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nവെക്കുക ബാങ്കുമായി സംസാരിക്കുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='PMEGP അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ലാത്തപ്പോൾ ചെയ്യേണ്ട കാര്യങ്ങൾ.',
 cap_en='What to do when PMEGP applications are temporarily unavailable.',
 cap_mg='PMEGP apekshakal thalkalam labhyamallathappol cheyyenda karyangal.')

duo('dpd313', 'mudra_dpr', 'A', 'rooftop', 'മുദ്ര ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട്\nനിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, ചെറുകിട ബിസിനസുകൾക്ക് മുദ്ര ലോൺ എടുക്കാൻ പ്രൊജക്ട് റിപ്പോർട്ട് വേണം.'), ('V', 'V', 'ആര്യേ, ലളിതമായ സംരംഭങ്ങൾക്ക് ഇത് എങ്ങനെയാണ് ബാധകമാകുന്നത്?'), ('A', 'A', 'ബിസിനസ് പ്ലാനും വരുമാന കണക്കുകളും അതിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'ബാങ്കിന്റെ ചെക്ക്ലിസ്റ്റ് അനുസരിച്ച് ഇത് നൽകേണ്ടതാണ്.')],
 'ചെക്ക്ലിസ്റ്റ് നോക്കുക\nറിപ്പോർട്ട് നൽകുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='മുദ്ര ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കേണ്ട രീതി.',
 cap_en='How to prepare a project report for a Mudra loan.',
 cap_mg='Mudra loaninaayi project report tharakkenda reethi.')

duo('dpd316', 'term_loan', 'A', 'metro', 'പ്രൊജക്ട് റിപ്പോർട്ടിലെ കണക്കുകൾ\nതെറ്റിയാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'കിരണേ, വരുമാനം കൂട്ടി എഴുതിയാൽ ബാങ്ക് ലോൺ തടസ്സപ്പെടാം.'), ('V', 'V', 'അഞ്ജലീ, എന്തുകൊണ്ടാണ് ബാങ്കുകൾ ഈ കണക്കുകൾ വീണ്ടും പരിശോധിക്കുന്നത്?'), ('A', 'A', 'യഥാർത്ഥ ചിലവുകളും തിരിച്ചടവ് ശേഷിയും തമ്മിൽ പൊരുത്തപ്പെടണം.'), ('V', 'wide', 'കണക്കുകളിൽ കൃത്യതയുണ്ടെങ്കിൽ ലോൺ നടപടികൾ എളുപ്പമാകും.')],
 'യഥാർത്ഥ കണക്കുകൾ നൽകുക\nബാങ്ക് സംശയങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിലെ കണക്കുകളിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Important things to note regarding numbers in a project report.',
 cap_mg='Project reportile kanakukalil shraddikkenda pradhana karyangal.')
