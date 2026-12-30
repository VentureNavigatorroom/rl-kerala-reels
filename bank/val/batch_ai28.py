# val: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd140', 'raising_round', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ വാല്യുവേഷൻ ചോദിച്ചാൽ\nഎന്ത് പറയും?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്ററെ കാണാൻ പോകുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് കയ്യിൽ വേണോ?'), ('V', 'V', 'ആര്യേ, ആദ്യം അവർക്ക് ബിസിനസ് മോഡലും പ്രൊജക്ഷൻസും കാണിച്ച് കൊടുക്കൂ.'), ('A', 'A', 'റിപ്പോർട്ട് ഇല്ലാതെ അവർക്ക് എങ്ങനെ വിശ്വാസം വരും?'), ('V', 'wide', 'അവർക്ക് താൽപ്പര്യമുണ്ടെങ്കിൽ റിപ്പോർട്ട് പിന്നീട് എടുത്താൽ മതിയാകും.')],
 'ബിസിനസ് സാധ്യത ആദ്യം പറയൂ\nറിപ്പോർട്ട് പിന്നീട് മതി', topics.CTAS['val'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് മോഡലും പ്രൊജക്ഷൻസും ആദ്യം ഇൻവെസ്റ്റർക്ക് വ്യക്തമാക്കുക. അവർക്ക് താൽപ്പര്യമുണ്ടെങ്കിൽ മാത്രം വാല്യുവേഷൻ റിപ്പോർട്ട് എടുത്താൽ മതിയാകും. നിങ്ങൾ ഇപ്പോൾ ഇൻവെസ്റ്ററെ കാണാൻ ഒരുങ്ങുകയാണോ?',
 cap_en='Focus on your business model and projections when meeting investors. A formal valuation report can follow once there is genuine interest. Are you preparing for an investor pitch?',
 cap_mg='Ningalude business modelum projectionsum adyam investor-kku vyakthamakkuka. Avarkku thalparyamundenkil mathram valuation report eduthal mathiyakum. Ningal ippo investor-e kaanan orungukayano?')

duo('qvd141', 'esop_plan', 'B', 'office', 'ജീവനക്കാർക്ക് ഷെയർ നൽകുമ്പോൾ\nഈ റിപ്പോർട്ട് വേണം', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ടീമിന് ESOP നൽകാൻ തീരുമാനിച്ചു, ഇതിന് വാല്യുവേഷൻ വേണോ?'), ('V', 'V', 'നേഹ, അതെ, ഷെയറുകൾ ഇഷ്യൂ ചെയ്യുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് നിർബന്ധമാണ്.'), ('A', 'A', 'ആരാണ് ഈ റിപ്പോർട്ട് നൽകേണ്ടത്?'), ('V', 'wide', 'രജിസ്റ്റേർഡ് വാല്യുവർ അല്ലെങ്കിൽ ഒരു CA റിപ്പോർട്ട് നൽകണം.')],
 'ESOP നൽകാൻ\nവാല്യുവേഷൻ നിർബന്ധം', topics.CTAS['val'][1], theme='faq',
 cap_ml='ജീവനക്കാർക്ക് ESOP നൽകുമ്പോൾ ഷെയറുകളുടെ മൂല്യം നിശ്ചയിക്കാൻ വാല്യുവേഷൻ റിപ്പോർട്ട് ആവശ്യമാണ്. ഇത് നിയമപരമായ നടപടികളുടെ ഭാഗമാണ്. നിങ്ങളുടെ കമ്പനിയിൽ ESOP പ്ലാൻ ഉണ്ടോ?',
 cap_en='A valuation report is mandatory when issuing ESOPs to employees. This is a key part of the legal process. Does your company have an ESOP plan?',
 cap_mg='Jeevanakkarkku ESOP nalkumpol share-ukalude moolyam nishchayikkan valuation report avashyamannu. Ithu niyamaparamaya nadapadikalude bhagamannu. Ningalude company-il ESOP plan undo?')

duo('qvd142', 'partner_exit', 'B', 'beach', 'പാർട്ണർ പിരിയുമ്പോൾ\nതർക്കം ഒഴിവാക്കാം', [('A', 'wide', 'നിഖിലേ, പാർട്ണർ ബിസിനസ് വിട്ടുപോകുമ്പോൾ ഷെയറിന് എത്ര പണം നൽകണം?'), ('V', 'V', 'ദിവ്യേ, അന്ന് വാല്യുവേഷൻ റിപ്പോർട്ടിൽ കണ്ട തുക കൊടുത്താൽ മതിയോ?'), ('A', 'A', 'പോരാ, അദ്ദേഹം പോകുന്ന സമയത്തെ വാല്യുവേഷൻ നോക്കണം.'), ('V', 'wide', 'അപ്പോൾ തർക്കങ്ങൾ ഇല്ലാതെ കൃത്യമായി സെറ്റിൽ ചെയ്യാം.')],
 'പിരിയുമ്പോൾ പുതിയ\nവാല്യുവേഷൻ വേണം', topics.CTAS['val'][0], theme='crm',
 cap_ml='പാർട്ണർമാർ പിരിയുമ്പോൾ ബിസിനസിന്റെ നിലവിലെ മൂല്യം കണക്കാക്കുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. കൃത്യമായ റിപ്പോർട്ട് ഇതിന് ആവശ്യമാണ്. നിങ്ങൾക്ക് പാർട്ണർഷിപ്പ് ബിസിനസ് ഉണ്ടോ?',
 cap_en='Valuing the business at the time a partner exits helps avoid disputes. A fresh report ensures a fair settlement. Do you run a partnership business?',
 cap_mg='Partner-mar piriyumpol business-inte nilavile moolyam kanakkakkunnathu tharkkangalkku ozhivakkan sahayikkum. Krithyamaya report ithinu avashyamannu. Ningalkku partnership business undo?')

duo('qvd143', 'nri_share_issue', 'A', 'metro', 'ഗൾഫിലുള്ളവർ ഷെയർ വാങ്ങുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'കിരണേ, ഗൾഫിലുള്ള സുഹൃത്ത് കമ്പനിയിൽ ഇൻവെസ്റ്റ് ചെയ്യുന്നു, ഷെയർ നൽകാൻ എളുപ്പമാണോ?'), ('V', 'V', 'അഞ്ജലീ, NRI ഇൻവെസ്റ്റ്മെന്റ് വരുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് നിർബന്ധമാണ്.'), ('A', 'A', 'ഫെയർ വാല്യുവിന് താഴെ ഷെയർ ഇഷ്യൂ ചെയ്യാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പറ്റില്ല, CA നൽകുന്ന റിപ്പോർട്ട് പ്രകാരമുള്ള വാല്യുവേഷൻ വേണം.')],
 'വിദേശ നിക്ഷേപത്തിന്\nവാല്യുവേഷൻ റിപ്പോർട്ട്', topics.CTAS['val'][1], theme='new',
 cap_ml='വിദേശത്ത് നിന്നോ NRIകളിൽ നിന്നോ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് നിർബന്ധമാണ്. ഫെയർ വാല്യു പ്രകാരം മാത്രമേ ഷെയർ നൽകാവൂ. ഈ വിവരം ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='A valuation report is mandatory when accepting foreign or NRI investments. Shares must be issued at fair value. Send this to your friend in the Gulf.',
 cap_mg='Videshathu ninno NRI-kalil ninno nikshepam sweekarikjumpol valuation report nirbandhamannu. Fair value prakaram mathrame share nalkavu. Ee vivaram Gulf-ilulla ningalude suhruthinu ayachu kodukkoo.')

duo('qvd144', 'share_transfer', 'B', 'home', 'ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ\nറിപ്പോർട്ട് വേണോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയിലെ പകുതി ഷെയർ മറ്റൊരാൾക്ക് വിൽക്കുമ്പോൾ വാല്യുവേഷൻ വേണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ഷെയർ ട്രാൻസ്ഫർ ചെയ്യുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് കരുതുന്നത് നല്ലതാണ്.'), ('A', 'A', 'പഴയ റിപ്പോർട്ട് ഉപയോഗിച്ചാൽ മതിയോ?'), ('V', 'wide', 'ഇല്ല, ഒരു പ്രത്യേക തിയതിയിലെ റിപ്പോർട്ട് ഏതാനും മാസമേ ഉപയോഗിക്കാവൂ.')],
 'പഴയ റിപ്പോർട്ടിന്\nകാലാവധി കുറവാണ്', topics.CTAS['val'][0], theme='faq',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് ആവശ്യമാണ്. പഴയ റിപ്പോർട്ടുകൾക്ക് കാലാവധി കുറവായതിനാൽ പുതിയത് എടുക്കുന്നതാണ് ഉചിതം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Valuation reports are necessary during share transfers. Old reports have limited validity, so get a fresh one. What doubts do you have? Comment below and we will make a reel for good questions.',
 cap_mg='Share transfer cheyyumpol valuation report avashyamannu. Pazhaya reportukalkku kalavadhi kuravayathinal puthiyathu edukkunnathannu uchitham. Ningalkku ithil enthu samshayamannu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum')

duo('qvt146', 'raising_round', 'A', 'library', '3 കാര്യം:\nവാല്യുവേഷൻ ചെയ്യുന്നതിന് മുൻപ്', [('A', 'wide', 'അനൂപേ, വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കുന്നതിന് മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യം നിങ്ങളുടെ 3 വർഷത്തെ പ്രൊജക്ഷൻസ് തയ്യാറാക്കി വെക്കുക.'), ('A', 'A', 'പിന്നെ സമാനമായ മറ്റ് കമ്പനികളുടെ ഡാറ്റ കൂടെ നോക്കണോ?'), ('V', 'wide', 'അതെ, മാർക്കറ്റ് വാല്യൂവും കമ്പനിയുടെ ആസ്തികളും കൂടെ നോക്കണം.')],
 'പ്രൊജക്ഷൻസ് ആദ്യം\nതയ്യാറാക്കി വെക്കൂ', topics.CTAS['val'][0], theme='tip',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കുന്നതിന് മുൻപ് പ്രൊജക്ഷൻസ്, മാർക്കറ്റ് ഡാറ്റ, ആസ്തികൾ എന്നിവ കൃത്യമായി തയ്യാറാക്കി വെക്കുക. ഇത് മികച്ച റിപ്പോർട്ട് ലഭിക്കാൻ സഹായിക്കും. നിങ്ങളുടെ പ്രൊജക്ഷൻസ് തയ്യാറാണോ?',
 cap_en='Prepare your projections, market data, and asset details before getting a valuation report. This ensures a better valuation. Are your projections ready?',
 cap_mg='Valuation report edukkunnathinu munpu projections, market data, asthikul enniva krithyamayi thayyarakki vekkuka. Ithu mikacha report labhikkan sahayikkum. Ningalude projections thayyarano?')

