# dpr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd349', 'pmegp_dpr', 'B', 'home', 'PMEGP വഴി\nഇപ്പോൾ ലോൺ\nഅപേക്ഷിക്കാമോ?', [('A', 'wide', 'അരുണേ, പുതിയ ഷോപ്പ് തുടങ്ങാൻ PMEGP വഴി അപേക്ഷിക്കാൻ നോക്കിയപ്പോൾ പറ്റുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, അതെന്താ? ആ സ്കീം നിർത്തിയോ അതോ സൈറ്റ് കംപ്ലൈന്റ് ആണോ?'), ('A', 'A', 'സ്കീം നിർത്തിയിട്ടില്ല, പുതിയ മാറ്റങ്ങൾ വരുന്നത് കൊണ്ട് തൽക്കാലം നിർത്തി വെച്ചതാണ്.'), ('V', 'wide', 'ഇപ്പോൾ റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാം, മുദ്ര ലോണിനെ പറ്റി ബാങ്കിൽ ചോദിക്കൂ.')],
 'പുതിയ നിയമങ്ങൾക്കായി\nകാത്തിരിക്കൂ', topics.CTAS['dpr'][0], theme='new',
 cap_ml='PMEGP അപേക്ഷകൾ പുതിയ മാറ്റങ്ങൾക്കായി ഇപ്പോൾ തൽക്കാലം നിർത്തി വെച്ചിരിക്കുകയാണ്. അതുവരെ മുദ്ര ലോണുകളെ കുറിച്ച് ബാങ്കിൽ ചോദിക്കാവുന്നതാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='PMEGP applications are temporarily paused for revised guidelines. Meanwhile, check with your bank about Mudra loans. What doubts do you have? Comment below and we will make a reel for good questions.',
 cap_mg='PMEGP apekshakal puthiya mathangalayi ippol thalkalam nirthi vechirikkukayanu. Athuvare Mudra loanukale kurich bankil chodikkyavunnathanu. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')

duo('dpd350', 'working_capital', 'B', 'beach', 'സ്റ്റോക്ക് വാങ്ങാൻ\nലോൺ ചോദിച്ചപ്പോൾ\nസിഎംഎ ഡാറ്റ?', [('A', 'wide', 'നിഖിലേ, ബിസിനസ്സിലെ സ്റ്റോക്ക് എടുക്കാൻ ലോൺ ചോദിച്ചപ്പോൾ ബാങ്ക് സിഎംഎ ഡാറ്റ ചോദിച്ചു.'), ('V', 'V', 'ദിവ്യേ, അതെന്താണ്? സാധാരണ പ്രൊജക്ട് റിപ്പോർട്ട് കൊടുത്താൽ പോരെ?'), ('A', 'A', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് ബാങ്ക് ചോദിക്കുന്ന കണക്കുകളുടെ സ്റ്റേറ്റ്\u200cമെന്റാണിത്.'), ('V', 'wide', 'ഇത് സാധാരണ ഒരു ചാർട്ടേഡ് അക്കൗണ്ടന്റ് ആണ് തയ്യാറാക്കി നൽകുന്നത്.')],
 'വർക്കിംഗ് ക്യാപിറ്റലിന്\nസിഎംഎ ഡാറ്റ വേണം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബിസിനസ്സ് ആവശ്യങ്ങൾക്ക് വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ എടുക്കുമ്പോൾ ബാങ്ക് സിഎംഎ ഡാറ്റ ചോദിക്കാറുണ്ട്. ഇത് സാമ്പത്തിക നില വ്യക്തമാക്കാനാണ്. ഇത് അറിയാത്തവർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en="Banks ask for CMA data when you apply for working capital loans. This is to clarify your financial standing. Send this video to those who don't know this.",
 cap_mg='Business avashyangalkku working capital loan edukumpol bank CMA data chodikkarundu. Ithu ariyathavarkku ee video ayachu kodukku.')

duo('dpd351', 'pmegp_dpr', 'A', 'library', 'റിപ്പോർട്ടിലെ\nനമ്പറുകൾ തെറ്റിയാൽ\nലോൺ കിട്ടില്ലേ?', [('A', 'wide', 'അനൂപേ, പ്രൊജക്ട് റിപ്പോർട്ടിൽ കാണിച്ച സെയിൽസ് കണക്കുകൾ ബാങ്കിന് സംശയമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അവർ എന്താണ് ചോദിക്കുന്നത്? കൂടുതൽ തുക കാണിച്ചാൽ നല്ലതല്ലേ?'), ('A', 'A', 'യാഥാർത്ഥ്യവുമായി ബന്ധമില്ലാത്ത കണക്കുകൾ കാണിച്ചാൽ റിപ്പോർട്ട് തള്ളിക്കളയും.'), ('V', 'wide', 'എല്ലാ കണക്കുകളും പരസ്പരം യോജിക്കുന്ന രീതിയിൽ വേണം തയ്യാറാക്കാൻ.')],
 'കണക്കുകൾ എപ്പോഴും\nകൃത്യമായിരിക്കണം', topics.CTAS['dpr'][0], theme='faq',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിൽ അമിതമായ ലാഭമോ വിൽപ്പനയോ കാണിക്കുന്നത് ലോൺ നിരസിക്കാൻ കാരണമാകും. കണക്കുകൾ എപ്പോഴും വിശ്വസനീയമായിരിക്കണം. നിങ്ങളുടെ റിപ്പോർട്ട് തയ്യാറാണോ?',
 cap_en='Showing inflated sales or profit in a project report can lead to loan rejection. Numbers must always be realistic. Is your report ready?',
 cap_mg='Project reportil amithamaya labhamo vilpanayo kanikkunnath loan nirassikkan karanamakum. Kanakkukal eppozhum vishwasaneeyam ayirikkanam. Ningalude report thayyaraano?')
