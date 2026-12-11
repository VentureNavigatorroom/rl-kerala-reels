# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd234', 'term_loan', 'B', 'classroom', 'റിപ്പോർട്ടിലെ അങ്കങ്ങൾ\nതെറ്റിയാൽ പണി കിട്ടും', [('A', 'wide', 'ആദർശേ, വിൽപ്പന കണക്കുകൾ ഒക്കെ\nഞാൻ വെറുതെ കൂട്ടി എഴുതി.'), ('V', 'V', 'നിമ്മീ, ബാങ്ക് മാനേജർ അത് കണ്ട്\nസംശയം ചോദിച്ചു.'), ('A', 'A', 'റിപ്പോർട്ടിലെ നമ്പറുകൾ\nതമ്മിൽ പൊരുത്തപ്പെടണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ ലോൺ നടപടികൾ\nവൈകും.')],
 'റിയലിസ്റ്റിക് ആയ\nനമ്പറുകൾ നൽകുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടിൽ നൽകുന്ന കണക്കുകൾ റിയലിസ്റ്റിക് ആയിരിക്കണം. അല്ലാത്തപക്ഷം ബാങ്കിൽ നിന്ന് ചോദ്യങ്ങൾ വരാം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Numbers in the project report must be realistic and match properly. Otherwise, banks will raise questions. Share this with others.',
 cap_mg='Project reportil nalkunna kanakkukal realistic aayirikkanam. Allathapaksham bankil nunchi chodyangal varam. Ee vivaram mattullavarikkechikkuka.')

toon('dpx11', 'pmegp_dpr', 'B', {'A': 'ജോബി', 'B': 'അമ്മൂമ്മ'}, 'DPR എന്നാൽ എന്ത്?\nബാങ്കിന് ഇത് വേണോ?', [('A', 'അമ്മൂമ്മേ, DPR എന്നാൽ എന്താണ്?'), ('B', 'ജോബീ, ബാങ്കിനും സ്കീമുകൾക്കും കൊടുക്കുന്ന ബിസിനസ് പ്ലാൻ ആണ് ഡി.പി.ആർ.'), ('A', 'ഇതിൽ എന്തൊക്കെയാണ് ഉണ്ടാകേണ്ടത്?'), ('B', 'പ്രൊമോട്ടർ, ബിസിനസ്, മാർക്കറ്റ്, പ്രൊജക്ട് ചെലവ് എന്നിവയെല്ലാം ഇതിൽ ചേരണം.')],
 {'title': 'DPR പ്രധാന വിവരങ്ങൾ', 'rows': [('പ്രൊമോട്ടർ', 'വിവരങ്ങൾ'), ('മാർക്കറ്റ്', 'പഠനം'), ('ചെലവ്', 'കണക്കുകൾ')], 'total': ('രൂപരേഖ', 'തയ്യാറാക്കണം')},
 ['പ്രൊമോട്ടറും ബിസിനസും വ്യക്തമാക്കുക.', 'മാർക്കറ്റ് വിശകലനം ഉൾപ്പെടുത്തുക.'],
 'ഡി.പി.ആർ എന്നാൽ ബിസിനസ് പ്ലാൻ.\nബാങ്കിന് ഇത് നിർബന്ധമാണ്.', topics.CTAS['dpr'][1], mentor='B', series='ജോബിയുടെ ലോൺ ഫയൽ', ep=11, next='റിപ്പോർട്ടിലെ പ്രധാന ഭാഗങ്ങൾ', scene='shop', theme='faq',
 cap_ml='ജോബിയുടെ ലോൺ ഫയൽ, എപ്പിസോഡ് 11: DPR എന്നാൽ എന്താണെന്നും അതിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണമെന്നും അമ്മൂമ്മ ജോബിക്ക് പറഞ്ഞു കൊടുക്കുന്നു. ബാങ്കിന് നൽകുന്ന പ്രൊജക്ട് റിപ്പോർട്ട് എങ്ങനെ തയ്യാറാക്കണം? DPR എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en='Jobiyude Loan File, episode 11: Ammumma explains what a DPR is and what it contains for Joby. How to prepare a project report for the bank? Comment DPR!',
 cap_mg='Jobiyude Loan File, episode 11: Ammumma explains DPR details. Comment DPR!')

desk('dpk004', 'pmegp_dpr', 'A', 'ലോൺ തുക മാത്രം\nചോദിച്ചാൽ പോരായോ?', [('W', 'wide', 'സത്യം പറ, കാവ്യ ലോൺ തുക മാത്രം ചോദിച്ചാൽ പോരായോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അവൾ പ്രോജക്ട് റിപ്പോർട്ട് വെക്കണം.'), ('W', 'close', 'വെറുതെ ഒരു കടലാസ് കൊടുത്താൽ പോരെ?'), ('K', 'wide', 'PMEGP അപേക്ഷയ്ക്ക് ഡീറ്റെയിൽഡ് പ്രോജക്ട് റിപ്പോർട്ട് വേണം.'), ('K', 'panel:bank', 'പ്രൊമോട്ടർ, മെഷീൻ, വർക്കിംഗ് കാപ്പിറ്റൽ എല്ലാം വേണം.'), ('W', 'think:laptop', 'ഇന്റർനെറ്റിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്താൽ പോരെ?'), ('K', 'panel:cross', 'അവിടുത്തെ കണക്കുകൾ തമ്മിൽ പൊരുത്തപ്പെടണം.'), ('K', 'wide', 'ബാങ്ക് നോക്കുന്നത് തിരിച്ചടവ് ശേഷിയാണ്.'), ('W', 'gag:shake', 'എല്ലാം മാറ്റി എഴുതേണ്ടി വരുമോ?'), ('K', 'wide', 'കണക്കുകൾ കൃത്യമായി നൽകുക.')],
 'കണക്കുകൾ കൃത്യം;\nബാങ്ക് തൃപ്തി', topics.CTAS['dpr'][1], example='കാവ്യ', theme='faq', opener='docs',
 cap_ml='PMEGP ലോണിന് ഡീറ്റെയിൽഡ് പ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണ്. പ്രൊമോട്ടർ, മെഷീൻ, വർക്കിംഗ് കാപ്പിറ്റൽ വിവരങ്ങൾ അതിൽ വേണം.',
 cap_en='PMEGP loans need a detailed project report. Promoter, machinery and working capital details must be included.',
 cap_mg='PMEGP ലോണുകൾക്ക് പ്രോജക്ട് റിപ്പോർട്ട് ആവശ്യമുണ്ടോ?')

desk('dpk005', 'working_capital', 'A', 'ബാങ്ക് ലോണിന്\nസിഎംഎ വേണോ?', [('W', 'wide', 'സത്യം പറ, റോയ് ലോണിന് സിഎംഎ ഡാറ്റ നൽകേണ്ടതുണ്ടോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അവൻ കൃത്യമായ വിവരങ്ങൾ നൽകണം.'), ('W', 'close', 'അത് എന്തിനാണ് ബാങ്ക് ആവശ്യപ്പെടുന്നത്?'), ('K', 'wide', 'വർക്കിംഗ് കാപ്പിറ്റൽ ലോണുകൾക്ക് ഇത് വേണം.'), ('K', 'panel:signature', 'ചാർട്ടേഡ് അക്കൗണ്ടന്റ് ഇത് സാക്ഷ്യപ്പെടുത്തണം.'), ('W', 'think:search', 'വിൽപ്പന പെരുപ്പിച്ചു കാണിച്ചാൽ തടസ്സപ്പെടുമോ?'), ('K', 'panel:warning', 'വലിയ വിൽപ്പന കണക്കുകൾ ബാങ്ക് ചോദ്യം ചെയ്യും.'), ('K', 'panel:scale', 'കണക്കുകൾ തമ്മിൽ കൃത്യമായ പൊരുത്തം വേണം.'), ('W', 'gag:shake', 'ഇത് പരിശോധിക്കാൻ വലിയ താമസം വരുമോ?'), ('K', 'wide', 'ലെൻഡറുടെ ചെക്ക്ലിസ്റ്റ് ആണ് ആദ്യം നോക്കേണ്ടത്.')],
 'യഥാർത്ഥ കണക്കുകൾ;\nകൃത്യമായ പരിശോധന.', topics.CTAS['dpr'][1], example='റോയ്', theme='faq', opener='bank',
 cap_ml='വർക്കിംഗ് കാപ്പിറ്റൽ ലോണുകൾക്ക് സിഎംഎ ഡാറ്റ ആവശ്യമാണ്. ചാർട്ടേഡ് അക്കൗണ്ടന്റ് സാക്ഷ്യപ്പെടുത്തിയ കണക്കുകൾ നൽകണം.',
 cap_en='Working capital loans require CMA data. Figures must be certified by a chartered accountant.',
 cap_mg='വർക്കിംഗ് കാപ്പിറ്റൽ ലോണുകൾക്ക് സിഎംഎ ഡാറ്റ വേണോ?')

