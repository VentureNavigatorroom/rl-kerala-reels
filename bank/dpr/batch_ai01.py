# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('dpd217', 'mudra_dpr', 'A', 'library', 'എല്ലാ ബാങ്ക് ലോണിനും\nഒരേ റിപ്പോർട്ട് മതിയോ?', [('A', 'wide', 'അനൂപേ, എല്ലാ ബാങ്ക് ലോണുകൾക്കും ഒരേ DPR ഫോർമാറ്റ് ആണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അല്ല ഓരോ സ്കീമിനും ബാങ്കിനും പ്രത്യേക ചെക്ക്\u200cലിസ്റ്റ് ഉണ്ടാകും.'), ('A', 'A', 'എന്നാൽ എന്താണ് ആദ്യം ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ബാങ്ക് നൽകുന്ന ചെക്ക്\u200cലിസ്റ്റ് ആദ്യം വാങ്ങി പരിശോധിക്കണം.')],
 'ബാങ്കിന്റെ ചെക്ക്\u200cലിസ്റ്റ്\nആദ്യം പരിശോധിക്കൂ', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്കുകൾക്കോ വിവിധ പദ്ധതികൾക്കോ ഒരേ തരം പ്രോജക്ട് റിപ്പോർട്ട് ഫോർമാറ്റ് ആയിരിക്കില്ല ഉപയോഗിക്കുന്നത്. അതാത് ബാങ്കിന്റെ നിർദേശങ്ങൾ അനുസരിച്ചാണ് റിപ്പോർട്ട് തയാറാക്കേണ്ടത്. കൂടുതൽ അറിയാൻ DPR എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറായോ?',
 cap_en="There is no single format for project reports across all banks and schemes. Always follow the lender's or scheme's checklist first. Have you prepared your business project report?",
 cap_mg='Ella bank loans-num ore project report format alla. Bank guidelines anusarichu tayarakkanam. Ningalude DPR tayarayo?')

duo('dpd218', 'pmegp_dpr', 'A', 'rooftop', 'PMEGP അപേക്ഷയ്ക്ക്\nപ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, PMEGP സ്കീമിൽ അപേക്ഷിക്കുമ്പോൾ റിപ്പോർട്ട് വേണ്ടിവരുമോ?'), ('V', 'V', 'ആര്യേ, അതെ PMEGP അപേക്ഷകൾക്ക് പ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണ്.'), ('A', 'A', 'അതിൽ എന്തൊക്കെയാണ് ഉൾപ്പെടുത്തേണ്ടത്?'), ('V', 'wide', 'യൂണിറ്റിന്റെ ചെലവും സാമ്പത്തിക സഹായത്തിന്റെ വിവരങ്ങളും വേണം.')],
 'PMEGP അപേക്ഷയ്ക്ക്\nDPR നിർബന്ധമാണ്', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP സ്കീമിന് അപേക്ഷിക്കുമ്പോൾ വ്യക്തമായ പ്രോജക്ട് റിപ്പോർട്ട് ആവശ്യമാണ്. ബിസിനസ് വിവരങ്ങളും മൊത്തം സാമ്പത്തിക കണക്കുകളും ഇതിൽ നൽകണം. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യുക. നിങ്ങൾ PMEGP അപേക്ഷ നൽകിയിട്ടുണ്ടോ?',
 cap_en='A detailed project report is essential for PMEGP applications. It outlines the project cost, means of finance, and promoter background. Are you applying for PMEGP?',
 cap_mg='PMEGP scheme-nu അപേക്ഷിക്കുമ്പോൾ project report nirbandhamanu. Project cost details clear ayi kodukkanam. PMEGP-kku apply cheythitto?')

duo('dpd220', 'term_loan', 'B', 'beach', 'ബാങ്ക് തിരിച്ചടവ് ശേഷി\nഎങ്ങനെയാണ് കണക്കാക്കുന്നത്?', [('A', 'wide', 'നിഖിലേ, ലോൺ തിരിച്ചടക്കാൻ ബിസിനസിന് കഴിയുമോ എന്ന് ബാങ്ക് എങ്ങനെ അറിയും?'), ('V', 'V', 'ദിവ്യേ, റിപ്പോർട്ടിലെ DSCR നോക്കിയാണ് ബാങ്കുകൾ ഇത് വിലയിരുത്തുന്നത്.'), ('A', 'A', 'അതിന് ലാഭക്ഷമതയുടെ കണക്കുകൾ മാത്രം മതിയോ?'), ('V', 'wide', 'വരും വർഷങ്ങളിലെ വിൽപ്പനയും ചെലവും കൃത്യമായി കാണിക്കണം.')],
 'കൃത്യമായ DSCR\nബാങ്ക് ലോണിന് പ്രധാനം', topics.CTAS['dpr'][0], theme='faq',
 cap_ml='ബാങ്കുകൾ ലോൺ നൽകുന്നതിന് മുൻപ് ബിസിനസിന്റെ തിരിച്ചടവ് ശേഷിയായ DSCR പരിശോധിക്കാറുണ്ട്. വരുന്ന വർഷങ്ങളിലെ ലാഭക്ഷമത കണക്കാക്കിയാണ് ഇത് തയാറാക്കുന്നത്. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ പ്രോജക്ട് റിപ്പോർട്ടിൽ സാമ്പത്തിക കണക്കുകൾ ഉണ്ടോ?',
 cap_en='Banks look at the Debt Service Coverage Ratio (DSCR) to assess loan repayment capability. Projections for future income and expenses must be realistic. Have you calculated your business financial projections?',
 cap_mg='Bank loan thirichadavanull sseshi ariyan DSCR sradhikkum. Projected sales and costs realistic ayirikkanam. Business DPR ready aano?')

duo('dpt221', 'term_loan', 'B', 'metro', '3 കാര്യം:\nപ്രോജക്ട് റിപ്പോർട്ടിൽ പ്രധാനം', [('A', 'wide', 'കിരണേ, ബാങ്കിൽ സമർപ്പിക്കുന്ന റിപ്പോർട്ടിൽ പ്രധാനമായി എന്തൊക്കെ കാണിക്കണം?'), ('V', 'V', 'അഞ്ജലീ, ഒന്ന് ബിസിനസ് ചെലവ് രണ്ട് മാർജിൻ മണി മൂന്ന് വരുമാന കണക്ക്.'), ('A', 'A', 'ഇവ തമ്മിൽ പൊരുത്തപ്പെടേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ എല്ലാ ഭാഗങ്ങളിലെയും കണക്കുകൾ കൃത്യമായി ഒത്തുപോകണം.')],
 'പൊരുത്തമുള്ള കണക്കുകൾ\nലോൺ നേടാൻ സഹായിക്കും', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ഒരു നല്ല പ്രോജക്ട് റിപ്പോർട്ടിൽ ബിസിനസ് ചെലവ്, സ്വന്തം പങ്കാളിത്തം (മീൻസ് ഓഫ് ഫിനാൻസ്), വരുമാന സാദ്ധ്യത എന്നിവ കൃത്യമായി കാണിക്കണം. വിവരങ്ങൾ ഒത്തുപോയില്ലെങ്കിൽ ചോദ്യങ്ങൾ വരാം. കൂടുതൽ വിവരങ്ങൾക്ക് DPR എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ DPR തയാറാണോ?',
 cap_en='3 crucial parts of a project report: project cost, means of finance, and projected income. Ensure all numbers align properly. Comment DPR for more details. Is your project report ready?',
 cap_mg='Project report-al 3 karyangal pradhanamanu: project cost, means of finance, projected sales. Numbers match akenam. Project report ready aano?')

