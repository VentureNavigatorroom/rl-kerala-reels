# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd325', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട്\nസമർപ്പിക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് ആവശ്യമാണ്.'), ('V', 'V', 'നേഹ, റിപ്പോർട്ടിൽ എന്തൊക്കെയാണ് പ്രധാനമായി ഉൾപ്പെടുത്തേണ്ടത്?'), ('A', 'A', 'ബിസിനസ് പ്ലാൻ, മെഷീൻ കോസ്റ്റ്, പ്രൊജക്റ്റ് കോസ്റ്റ് എന്നിവ വേണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ നൽകിയാൽ ലോൺ നടപടികൾ എളുപ്പമാകും.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്ക് ലോണിന് പ്രധാനം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കൃത്യമായ കണക്കുകൾ നൽകുക.',
 cap_en='Important points to remember when preparing a project report for a bank loan. Keep numbers realistic.',
 cap_mg='Bank loaninu project report thayarakkumbol sradhikkenda karyangal. Kshipthamaya kanakukal nalkuka.')

duo('dpd326', 'pmegp_dpr', 'B', 'library', 'PMEGP സ്കീമിൽ പുതിയ അപേക്ഷകൾ നിലവിൽ', [('A', 'wide', 'അനൂപേ, PMEGP പുതിയ അപേക്ഷകൾ ഇപ്പോൾ തൽക്കാലം ലഭ്യമല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്കിൽ ഇപ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാമോ?'), ('A', 'A', 'തീർച്ചയായും, മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുമ്പോൾ സമർപ്പിക്കാൻ തയ്യാറെടുക്കാം.'), ('V', 'wide', 'അതുവരെ മുദ്ര ലോൺ പോലുള്ള മറ്റ് വഴികൾ പരിശോധിക്കാം.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nവെക്കുക അവസരം വരുമ്പോൾ\nഉപയോഗിക്കാം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='PMEGP പുതിയ അപേക്ഷകൾ തൽക്കാലം paused ആണ്. പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='PMEGP new applications are temporarily paused. See how keeping your project report ready helps.',
 cap_mg='PMEGP puthiya abhyarthakal thalkalam paused anu. Project report thayarakki vekkunna enganeyennu nokku.')

duo('dpd327', 'mudra_dpr', 'B', 'rooftop', 'മുദ്ര ലോൺ ചോദിച്ചപ്പോൾ ബാങ്ക്\nറിപ്പോർട്ട് ചോദിച്ചു', [('A', 'wide', 'ശ്യാമേ, ചെറുകിട വ്യവസായത്തിന് മുദ്ര ലോൺ ചോദിച്ചപ്പോൾ റിപ്പോർട്ട് ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, എല്ലാ മുദ്ര ലോണിനും പ്രൊജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണോ?'), ('A', 'A', 'തുകയുടെ അടിസ്ഥാനത്തിലും ബാങ്കിന്റെ പരിശോധന അനുസരിച്ചും വേണം.'), ('V', 'wide', 'ചെറിയ സംരംഭങ്ങൾക്ക് പോലും വ്യക്തമായ പ്ലാൻ ആവശ്യമാണ്.')],
 'വ്യക്തമായ പ്ലാൻ ഉണ്ടെങ്കിൽ\nലോൺ നടപടികൾ എളുപ്പമാകും', topics.CTAS['dpr'][1], theme='new',
 cap_ml='മുദ്ര ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട് എപ്പോഴാണ് ആവശ്യമായി വരുന്നത് എന്ന് അറിയാമോ?',
 cap_en='Do you know when a project report becomes necessary for a Mudra loan?',
 cap_mg='Mudra loaninu project report eppozhanu avashyamayi varunnathu ennu ariyamo?')
