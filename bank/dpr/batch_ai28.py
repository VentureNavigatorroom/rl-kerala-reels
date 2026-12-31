# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd317', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് DPR ചോദിച്ചോ?\nഉത്തരവാദിത്തമുള്ള റിപ്പോർട്ട്', [('A', 'wide', 'രാഹുലേ, മെഷീൻ വാങ്ങാൻ ബാങ്ക് ലോണിന് DPR ചോദിച്ചിട്ടുണ്ട്.'), ('V', 'V', 'നേഹ, ഡി.പി.ആർ എന്നാൽ എന്തൊക്കെയാണ് അതിൽ ഉണ്ടാകുക?'), ('A', 'A', 'പ്രൊമോട്ടർ വിവരങ്ങളും മാർക്കറ്റും തിരിച്ചടവ് ശേഷിയും അതിലുണ്ടാകും.'), ('V', 'wide', 'ലാഭത്തിൽ നിന്ന് തിരിച്ചടവ് സാധ്യമാണോ എന്ന് ബാങ്ക് പരിശോധിക്കും.')],
 'കൃത്യമായ വിവരങ്ങൾ\nതുടക്കത്തിൽ തന്നെ നൽകാം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണുകൾക്കായി സമർപ്പിക്കുന്ന പ്രൊജക്ട് റിപ്പോർട്ടിൽ ബിസിനസ് വിവരങ്ങളും മാർക്കറ്റ് പഠനവും ഉണ്ടായിരിക്കണം. കൃത്യമായ സാമ്പത്തിക കണക്കുകൾ ബാങ്കിന് ബോധ്യപ്പെടണം. നിങ്ങളുടെ ബിസിനസ് തുടക്കത്തിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കാറുള്ളത്?',
 cap_en='A detailed project report for a bank loan must include promoter, market, and repayment details. Accurate numbers help banks process proposals smoothly. What step are you planning next for your business?',
 cap_mg='Bank loan-nu submission cheyyunna project report-il business details-um financial projections-um thulyamaayi undakanam. Ningalude loan application tayyaraano?')

duo('dpd318', 'pmegp_dpr', 'A', 'classroom', 'PMEGP സ്കീമിൽ പുതിയ\nഅപേക്ഷ സമർപ്പിക്കാമോ?', [('A', 'wide', 'ആദർശേ, PMEGP വഴി പുതിയ ലോണിന് അപേക്ഷിക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'നിമ്മീ, പോർട്ടലിൽ പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ലല്ലോ.'), ('A', 'A', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ അപേക്ഷ നൽകാൻ കഴിയില്ല.'), ('V', 'wide', 'തൽക്കാലം DPR തയ്യാറാക്കി മുദ്ര ലോണുകളെ കുറിച്ച് അന്വേഷിക്കാം.')],
 'നിർദ്ദേശങ്ങൾ മാറുന്നത്\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['dpr'][0], theme='new',
 cap_ml='PMEGP പോർട്ടലിൽ പുതിയ അപേക്ഷകൾ സമർപ്പിക്കുന്നത് തൽക്കാലം നിർത്തിവെച്ചിരിക്കുകയാണ്. മുൻപ് അപേക്ഷിച്ചവർക്ക് നടപടികൾ തുടരും. സ്കീം സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയങ്ങളുണ്ടോ?',
 cap_en='Fresh applications on the PMEGP portal are temporarily paused pending revised guidelines. Existing applications remain active. Do you have any questions regarding alternative government schemes?',
 cap_mg='PMEGP portal-il puthiya application samarpikkan kazhiyilla. Report tayyaraakki baakki vazhikal nokkam. Ningalkku idhil enthengilum samshayam undo?')

duo('dpd322', 'term_loan', 'B', 'beach', 'ഡി.പി.ആറിലെ സാമ്പത്തിക\nകണക്കുകൾ തെറ്റിയാൽ അപകടം', [('A', 'wide', 'നിഖിലേ, പ്രൊജക്ട് റിപ്പോർട്ടിൽ വരുമാന കണക്കുകൾ കൂട്ടി എഴുതാമോ?'), ('V', 'V', 'ദിവ്യേ, അങ്ങനെ ചെയ്താൽ ബാങ്ക് ചോദ്യങ്ങൾ ചോദിക്കാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'യാഥാർത്ഥ്യത്തിന് നിരക്കാത്ത കണക്കുകൾ അപേക്ഷ നിരസിക്കാൻ കാരണമാകും.'), ('V', 'wide', 'എല്ലാ പേജിലെയും സംഖ്യകൾ പരസ്പരം ഒത്തുപോകുന്നവയായിരിക്കണം.')],
 'യാഥാർത്ഥ്യമുള്ള കണക്കുകൾ\nമാത്രം റിപ്പോർട്ടിൽ\nഉൾപ്പെടുത്തൂ', topics.CTAS['dpr'][0], theme='new',
 cap_ml='ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ വരുമാനവും ചെലവും യാഥാർത്ഥ്യത്തിന് അനുയോജ്യമായ രീതിയിൽ വേണം നൽകാൻ. തുകകളിൽ വ്യത്യാസം വന്നാൽ ബാങ്കുകൾ വിശദീകരണം ചോദിക്കും. നിങ്ങളുടെ സംശയങ്ങൾ ഇവിടെ ചോദിക്കാമോ?',
 cap_en='Realistic financial projections are key to a successful project report. Mismatched or inflated numbers lead to delays or rejection. Do you have doubts on realistic projections?',
 cap_mg='Project report-il ulla sankhyakal yaathaarthyamulladhaayi undakanam. Ningalude doubts comment cheyyu.')

duo('dpt323', 'term_loan', 'A', 'home', '3 കാര്യം:\nപ്രൊജക്ട് റിപ്പോർട്ടിൽ അറിയാൻ', [('A', 'wide', 'അരുണേ, ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'സ്നേഹേ, സ്വന്തം വിഹിതം, ബിസിനസ് ചെലവ്, തിരിച്ചടവ് ശേഷി എന്നിവയാണവ.'), ('A', 'A', 'കൂടെ വരും വർഷങ്ങളിലെ വിൽപന കണക്കുകളും കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'ഇവ തമ്മിൽ കൃത്യമായ ബന്ധം ഉണ്ടായിരിക്കണം.')],
 'തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയച്ചു നൽകൂ', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങളാണ് ഇവ. പുതിയ ബിസിനസ് ആരംഭിക്കാൻ പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Three key components to keep in mind while preparing a project report. Send this video to a friend who is starting a business.',
 cap_mg='Project report tayyaraakkumbol idhu dhyaanikkuka. Puthiya business thudangunna kootukaaranu idhu ayachu kodukku.')

