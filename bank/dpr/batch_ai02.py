# dpr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd223', 'pmegp_dpr', 'A', 'home', 'സബ്സിഡി ലോണിന്\nഫോം മാത്രം മതിയോ?', [('A', 'wide', 'അരുണേ, PMEGP വഴി ലോണിന് അപേക്ഷിച്ചു. പക്ഷെ റിപ്പോർട്ട് ശരിയല്ലെന്ന് പറഞ്ഞു.'), ('V', 'V', 'സ്നേഹേ, അതിലെ അക്കങ്ങൾ തമ്മിൽ ചേരുന്നില്ലേ? പ്രൊജക്ട് കോസ്റ്റ് നോക്കിയോ?'), ('A', 'A', 'മെഷീനും വർക്കിംഗ് ക്യാപിറ്റലും കൂട്ടി എഴുതിയതിൽ തെറ്റുപറ്റി കാണും.'), ('V', 'wide', 'PMEGP പോർട്ടലിൽ അപ്\u200cലോഡ് ചെയ്യാൻ കൃത്യമായ റിപ്പോർട്ട് തന്നെ വേണം.')],
 'അക്കങ്ങൾ തമ്മിൽ\nപൊരുത്തപ്പെടണം', topics.CTAS['dpr'][0], theme='crm',
 cap_ml='PMEGP അപേക്ഷകളിൽ ഏറ്റവും കൂടുതൽ ചോദ്യങ്ങൾ വരുന്നത് പ്രൊജക്ട് റിപ്പോർട്ടിലെ പിഴവുകൾ കാരണമാണ്. മെഷീൻ ചിലവും പ്രവർത്തന മൂലധനവും കൃത്യമായി രേഖപ്പെടുത്തണം. നിങ്ങൾ അപേക്ഷിച്ചോ?',
 cap_en='Common mistakes in PMEGP applications happen in the project report. Ensure project cost and working capital numbers match perfectly. Are you applying for this scheme?',
 cap_mg='PMEGP apekshayil mukhya prashnam project reportile pizhavaanu. Numbers ellam thammil match aakanam. Ningal apply cheytho?')

duo('dpd224', 'working_capital', 'A', 'metro', 'സിസി ലോണിന്\nഎന്തിനാണ് ഈ\nCMA ഡാറ്റ?', [('A', 'wide', 'കിരണേ, കടയിലേക്ക് സ്റ്റോക്ക് എടുക്കാൻ ലോൺ ചോദിച്ചപ്പോൾ ബാങ്ക് CMA ഡാറ്റ ചോദിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, അത് വലിയ ലോണുകൾക്കും വർക്കിംഗ് ക്യാപിറ്റലിനും ചോദിക്കുന്നതാണ്.'), ('A', 'A', 'ഇതിൽ കഴിഞ്ഞ കൊല്ലത്തെ കണക്കും വരും കൊല്ലത്തെ പ്ലാനും വേണം.'), ('V', 'wide', 'സാധാരണയായി ഒരു CA ആണ് ഈ കണക്കുകൾ സാക്ഷ്യപ്പെടുത്തുന്നത്.')],
 'വർക്കിംഗ് ക്യാപിറ്റലിന്\nCMA ഡാറ്റ', topics.CTAS['dpr'][1], theme='new',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ അല്ലെങ്കിൽ വലിയ ലോണുകൾക്ക് ബാങ്കുകൾ ആവശ്യപ്പെടുന്ന ഒന്നാണ് CMA ഡാറ്റ. ഇതിൽ നിങ്ങളുടെ ബിസിനസ്സിന്റെ സാമ്പത്തിക സ്ഥിതി വ്യക്തമായിരിക്കണം. ഇത് കേട്ടിട്ടുണ്ടോ?',
 cap_en='Banks ask for CMA data for working capital and larger loans. It includes past performance and future projections certified by a professional. Do you need a CC loan?',
 cap_mg='Working capital loanu bank CMA data chodhikkum. Ithil pazhaya kanakkum puthiya planum venam. Ningalude bank idhu chodicho?')

duo('dpd225', 'expansion', 'B', 'beach', 'രണ്ടാമത്തെ ബ്രാഞ്ച്\nതുടങ്ങാൻ ലോൺ\nകിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, ഒരു യൂണിറ്റ് നന്നായി നടക്കുന്നുണ്ട്. ഒരെണ്ണം കൂടി തുടങ്ങാൻ ലോൺ വേണം.'), ('V', 'V', 'ദിവ്യേ, അതിന് നിലവിലെ ലാഭവും പുതിയ പ്രൊജക്ടിന്റെ റിപ്പോർട്ടും ബാങ്കിന് നൽകണം.'), ('A', 'A', 'പഴയ റിപ്പോർട്ട് തന്നെ മതിയോ? പുതിയത് വേറെ വേണോ?'), ('V', 'wide', 'വിപുലീകരണം ആയതുകൊണ്ട് രണ്ടും ചേർത്തുള്ള റിപ്പോർട്ട് ആണ് വേണ്ടത്.')],
 'വിപുലീകരണത്തിന്\nപുതിയ റിപ്പോർട്ട്', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='രണ്ടാമത്തെ ബ്രാഞ്ച് തുടങ്ങുമ്പോൾ നിലവിലെ ബിസിനസ്സിന്റെ പ്രകടനവും പുതിയ യൂണിറ്റിന്റെ സാധ്യതയും റിപ്പോർട്ടിൽ വരണം. ബാങ്കിന് നിങ്ങളുടെ വളർച്ച ബോധ്യപ്പെടണം. വിപുലീകരിക്കാൻ പ്ലാൻ ഉണ്ടോ?',
 cap_en='When expanding to a second branch, the project report must include existing performance and new projections. The bank needs to see growth. Planning to expand?',
 cap_mg='Randamathe branch thudangan pazhaya performanceum puthiya planum ulla report venam. Expansion plan undo?')

duo('dpd226', 'term_loan', 'A', 'rooftop', 'ലോൺ തിരിച്ചടയ്ക്കാൻ\nകഴിയുമോ എന്ന്\nബാങ്ക് നോക്കുന്നത്?', [('A', 'wide', 'ശ്യാമേ, റിപ്പോർട്ടിൽ ലാഭം മാത്രം കാണിച്ചാൽ ബാങ്ക് ലോൺ നൽകുമോ?'), ('V', 'V', 'ആര്യേ, പോരാ. തിരിച്ചടവ് ശേഷി അളക്കുന്ന DSCR അവർ പ്രത്യേകം നോക്കും.'), ('A', 'A', 'അതെന്താണ്? ലാഭത്തിൽ നിന്ന് ലോൺ അടയ്ക്കാൻ പറ്റുമോ എന്നാണോ?'), ('V', 'wide', 'അതെ. ആ അനുപാതം ശരിയല്ലെങ്കിൽ ലോൺ തരാൻ ബാങ്ക് മടിക്കും.')],
 'തിരിച്ചടവ് ശേഷിയാണ്\nപ്രധാനം', topics.CTAS['dpr'][1], theme='new',
 cap_ml='ബാങ്ക് ലോൺ നൽകുമ്പോൾ നിങ്ങളുടെ ലാഭത്തേക്കാൾ കൂടുതൽ തിരിച്ചടവ് ശേഷി (DSCR) ആണ് ശ്രദ്ധിക്കുന്നത്. റിപ്പോർട്ട് ഉണ്ടാക്കുമ്പോൾ ഇത് കൃത്യമായിരിക്കണം. ഇതിനെക്കുറിച്ച് അറിയാമോ?',
 cap_en='Banks prioritize your Debt Service Coverage Ratio (DSCR) over just profit. It shows if you can repay the loan. Send this to someone planning a business loan.',
 cap_mg='Bank loan tharunnathinu munpu ningalude thirichadavu sheshi parishodhikkum. Idhine kurichu arivundo? Send this to a friend starting a shop.')

duo('dpt227', 'term_loan', 'B', 'classroom', '3 കാര്യം:\nപ്രൊജക്ട് റിപ്പോർട്ട്\nതയ്യാറാക്കുമ്പോൾ', [('A', 'wide', 'ആദർശേ, പ്രൊജക്ട് റിപ്പോർട്ട് ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യത്തേത് പ്രൊജക്ട് കോസ്റ്റ്. മെഷീനും ഫർണിച്ചറും എല്ലാം ഇതിൽ വരണം.'), ('A', 'A', 'പിന്നെയോ? മീൻസ് ഓഫ് ഫിനാൻസ് കൂടി വേണം അല്ലെ?'), ('V', 'wide', 'അതെ. നിങ്ങളുടെ വിഹിതവും ബാങ്ക് ലോണും അതിൽ കൃത്യമായി കാണിക്കണം.')],
 'വിവരങ്ങൾ\nകൃത്യമായിരിക്കണം', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ഒരു പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ പ്രൊജക്ട് കോസ്റ്റ്, മീൻസ് ഓഫ് ഫിനാൻസ്, മാർക്കറ്റ് സാധ്യതകൾ എന്നിവ കൃത്യമായിരിക്കണം. ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിച്ചോ?',
 cap_en='When preparing a project report, focus on project cost, means of finance, and market potential. Are these 3 things ready in your plan?',
 cap_mg='Project report thayarakan 3 karyangal shradhikkuka: cost, finance, market. Ningalude report ready aano?')

desk('dpk001', 'pmegp_dpr', 'A', 'PMEGP ലോണിന് അപേക്ഷിക്കാൻ\nഎന്തൊക്കെ രേഖകൾ വേണം?', [('W', 'wide', 'സത്യം പറ, ഈ PMEGP ലോണിന് അപേക്ഷിക്കാൻ വെറും ആധാർ മാത്രം പോരേ?'), ('K', 'react:shock', 'പോരാ. നിനക്ക് കൃത്യമായ ഒരു പ്രോജക്ട് റിപ്പോർട്ട് അഥവാ DPR നിർബന്ധമാണ്.'), ('W', 'close', 'പക്ഷേ ഗവൺമെന്റ് സൈറ്റിൽ ഫോം ഉണ്ടല്ലോ, അത് പോരേ?'), ('K', 'panel:docs', 'അനൂപ് ചെയ്തത് പോലെ നിന്റെ ബിസിനസ് പ്ലാൻ അക്കങ്ങൾ സഹിതം എഴുതണം.'), ('K', 'panel:bakery', 'അവൻ മെഷീൻ വാങ്ങുന്നതും സ്റ്റോക്കിനുള്ള തുകയും അതിൽ കൃത്യമായി കാണിച്ചു.'), ('W', 'think:calendar', 'അപ്പോൾ അടുത്ത കുറച്ച് വർഷം എത്ര ലാഭം കിട്ടും എന്നും എഴുതണോ?'), ('K', 'wide', 'അതെ. നിന്റെ വിൽപ്പനയും ചെലവും ലാഭവും എല്ലാം അതിൽ ഉണ്ടാവണം.'), ('K', 'panel:tick', 'ബാങ്ക് മാനേജർക്ക് നിന്റെ തിരിച്ചടവ് ശേഷി ബോധ്യപ്പെടാൻ ഇത് വേണം.'), ('W', 'gag:papers', 'ഇത്രയും കണക്കുകൾ ഞാൻ എങ്ങനെ ശരിയാക്കും? പേപ്പർ കൊണ്ട് പുതക്കേണ്ടി വരുമോ?'), ('K', 'react:laugh', 'പേടിക്കണ്ട. ബിസിനസ് ഐഡിയ നിന്റേതല്ലേ? കണക്കുകൾ റിയലിസ്റ്റിക് ആയാൽ മതി.'), ('W', 'close', 'ശരിയാണ്. ഞാൻ ഇപ്പോൾ തന്നെ ആ പ്ലാൻ ഒന്ന് എഴുതി നോക്കാം.')],
 'PMEGP ലോണിന് കൃത്യമായ\nപ്രോജക്ട് റിപ്പോർട്ട് വേണം', topics.CTAS['dpr'][0], example='അനൂപ്', theme='faq', opener='docs',
 cap_ml='PMEGP സ്കീമിൽ അപേക്ഷിക്കുമ്പോൾ പ്രോജക്ട് റിപ്പോർട്ട് അഥവാ DPR നിർബന്ധമാണ്. ബിസിനസ് ചെലവ്, ലാഭം, തിരിച്ചടവ് ശേഷി എന്നിവ ഇതിൽ കൃത്യമായിരിക്കണം. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ തയ്യാറാണോ?',
 cap_en='A detailed project report (DPR) is mandatory for PMEGP applications. It must clearly show project costs, projected sales, and loan repayment capacity. Is your business plan ready?',
 cap_mg='PMEGP ലോൺ അപേക്ഷയ്ക്ക് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെ തയ്യാറാക്കാം എന്ന് നോക്കാം. കൃത്യമായ അക്കങ്ങൾ നൽകേണ്ടത് അത്യാവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.')

desk('dpk002', 'working_capital', 'A', 'ബാങ്ക് ലോൺ കിട്ടാൻ\nDPR വേണോ?', [('W', 'wide', 'ബാങ്ക് ലോണിന് DPR വേണമെന്ന് പറയുന്നു. ഇത് ഇല്ലാതെ ലോൺ കിട്ടില്ലേ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഇത് വെച്ചാണ് ബാങ്ക് ബിസിനസ് പ്ലാൻ കാണുന്നത്.'), ('W', 'close', 'ഇതിൽ എന്തൊക്കെ വിവരങ്ങളാണ് പ്രധാനമായും ചേർക്കേണ്ടത്?'), ('K', 'panel:office', 'ബെറ്റി തന്റെ ബിസിനസ് പ്രൊപ്പോസലിനായി ഇത് കൃത്യമായി തയ്യാറാക്കി.'), ('K', 'panel:laptop', 'പ്രൊമോട്ടർ, മാർക്കറ്റ്, പ്രോജക്ട് കോസ്റ്റ്, പ്രൊജക്ഷൻ വേണം.'), ('W', 'think:search', 'സെയിൽസ് കണക്കുകൾ ഒക്കെ നമ്മൾ കൂട്ടിയാൽ പോരേ?'), ('K', 'panel:cross', 'അരുത്. കണക്കുകൾ റിയലിസ്റ്റിക് അല്ലെങ്കിൽ ബാങ്ക് തള്ളും.'), ('K', 'panel:signature', 'വലിയ ലോണുകൾക്ക് CA സാക്ഷ്യപ്പെടുത്തൽ ആവശ്യമായി വരാം.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ച് വേണം തയ്യാറാക്കാൻ!'), ('K', 'wide', 'ശരിയാണ്. കൃത്യമായ ഡാറ്റ നൽകിയാൽ കാര്യങ്ങൾ എളുപ്പമാകും.')],
 'കൃത്യമായ പ്രോജക്ട് റിപ്പോർട്ട്\nബാങ്ക് ലോണിന് ആവശ്യം', topics.CTAS['dpr'][1], example='ബെറ്റി', theme='new', opener='bank',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും സ്കീമുകൾക്കും പ്രോജക്ട് റിപ്പോർട്ട് അഥവാ DPR അത്യാവശ്യമാണ്. പ്രൊമോട്ടർ, മാർക്കറ്റ്, ചെലവുകൾ എന്നിവ ഇതിൽ ഉൾപ്പെടുത്തണം. കണക്കുകൾ റിയലിസ്റ്റിക് ആയിരിക്കണം.',
 cap_en='A project report brings your business proposal together for a bank or scheme. Ensure your sales and cost projections are realistic and consistent.',
 cap_mg='ബാങ്ക് ലോണിന് DPR എങ്ങനെ തയ്യാറാക്കണം? ബിസിനസ് പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യാം.')

