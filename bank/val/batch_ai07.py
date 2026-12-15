# val: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd038', 'esop_plan', 'A', 'home', 'ജീവനക്കാർക്കുള്ള ESOP:\nവാല്യുവേഷൻ നിർബന്ധമാണോ?', [('A', 'wide', 'അരുണേ, ജീവനക്കാർക്ക് ESOP നൽകാൻ വാല്യുവേഷൻ റിപ്പോർട്ട് വേണോ?'), ('V', 'V', 'സ്നേഹേ, സ്ഥാപനത്തിലെ ആളുകൾക്ക് നൽകാൻ എന്തിനാണ് വാല്യുവേഷൻ?'), ('A', 'A', 'ESOP നൽകുന്ന തീയതിയിലെ കൃത്യമായ ഷെയർ മൂല്യം വാല്യുവേഷൻ വഴി ഉറപ്പാക്കണം.'), ('V', 'wide', 'നിയമപരമായ വാല്യുവേഷൻ ഇല്ലാതെ ESOP അനുവദിക്കാൻ കഴിയില്ല.')],
 'നിയമപരമായ മൂല്യം\nESOP-ന് വേണം', topics.CTAS['val'][1], theme='faq',
 cap_ml='ജീവനക്കാർക്ക് ESOP അതായത് എംപ്ലോയി സ്റ്റോക്ക് ഓപ്ഷൻ പ്ലാൻ നൽകാൻ കമ്പനി വാല്യുവേഷൻ നിർബന്ധമാണ്. കൃത്യമായ തീയതിയിലെ ഷെയർ മൂല്യം ഇതിനായി കണ്ടെത്തണം. നിങ്ങളുടെ കമ്പനിയിൽ ESOP പ്ലാൻ ഉണ്ടോ?',
 cap_en='Valuation is mandatory before granting ESOPs to employees. The share value as of a specific date must be certified. Are you planning an ESOP scheme for your team?',
 cap_mg='Employees-inu ESOP nalkaan company valuation nirbandhamaanu. Specific date-ile share value kandethanam. Ningalude company-yil ESOP plan undo?')

duo('qvt039', 'share_transfer', 'A', 'library', '3 കാര്യം:\nഷെയർ വാല്യുവേഷൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'അനൂപേ, ഷെയർ വാല്യുവേഷൻ ചെയ്യുമ്പോൾ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഏതെല്ലാം കാര്യങ്ങളാണ് പ്രധാനമായി നോക്കേണ്ടത്?'), ('A', 'A', 'ഏത് ആവശ്യത്തിന്, ഏത് തീയതിയിൽ, ഏത് രീതിയിൽ ചെയ്യുന്നു എന്ന് കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'വാല്യുവേഷൻ റിപ്പോർട്ടിന് കുറച്ചു മാസത്തെ കാലാവധി മാത്രമേ കാണൂ.')],
 'ഉദ്ദേശവും തീയതിയും\nവ്യക്തമായിരിക്കണം', topics.CTAS['val'][0], theme='tip',
 cap_ml='കമ്പനി വാല്യുവേഷൻ ഓരോ പ്രത്യേക ആവശ്യത്തിനും തീയതിക്കും അനുസരിച്ചാണ് തയ്യാറാക്കുന്നത്. ബിസിനസ് മുന്നോട്ട് പോകുമ്പോൾ പഴയ റിപ്പോർട്ട് പുതുക്കേണ്ടി വരും. വാല്യുവേഷനെക്കുറിച്ച് കൂടുതൽ അറിയേണ്ടേ?',
 cap_en='Company valuation is context and date specific. As your business progresses, older valuation reports need to be updated. Do you need help with share valuation?',
 cap_mg='Company valuation oro aavashyathinum date-inum anusarichaanu tayaraakkunnath. Pazhaya report puthukkendi varum. Valuation-e kurichu kooduthal ariyendey?')

duo('qvd040', 'partner_exit', 'A', 'rooftop', 'പാർട്ണർ പിരിയുമ്പോൾ\nകമ്പനി വാല്യുവേഷൻ', [('A', 'wide', 'ശ്യാമേ, പാർട്ണർ പിരിയുമ്പോൾ കമ്പനി വാല്യുവേഷൻ ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'ആര്യേ, പരസ്പരം സംസാരിച്ച് പിരിഞ്ഞാൽ പോരേ?'), ('A', 'A', 'ന്യായമായ ഷെയർ മൂല്യം നിശ്ചയിക്കാൻ വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ കൃത്യമായ വാല്യുവേഷൻ സഹായിക്കും.')],
 'ബിസിനസ് പങ്കാളി പിരിയുമ്പോൾ\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['val'][1], theme='crm',
 cap_ml='കമ്പനിയിൽ നിന്ന് ഒരു പാർട്ണർ പിരിഞ്ഞുപോകുമ്പോൾ ഷെയറുകളുടെ കൃത്യമായ മൂല്യം കണ്ടെത്താൻ വാല്യുവേഷൻ വേണം. ഇത് ഭാവിയിലെ നിയമ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. പുതിയ പങ്കാളികൾ വരുന്ന സുഹൃത്തിന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='When a partner exits, a proper company valuation determines the fair value of shares. This prevents future disputes between founders. Send this to a founder friend.',
 cap_mg='Company-yil ninnu partner piriyumbol shares-inte exact value kandethaan valuation venam. Tharkangal ozhivakkan ithu sahayikkum. Ithu ningalude founder friend-inu ayachu kodukkoo.')

duo('qvd041', 'nri_share_issue', 'A', 'metro', 'NRI നിക്ഷേപത്തിന്\nഷെയർ വാല്യുവേഷൻ', [('A', 'wide', 'കിരണേ, NRI നിക്ഷേപം സ്വീകരിക്കാൻ ഷെയർ വാല്യുവേഷൻ വേണം.'), ('V', 'V', 'അഞ്ജലീ, വിദേശത്തുനിന്ന് നിക്ഷേപം വരുമ്പോൾ വാല്യുവേഷൻ ആര് ചെയ്യും?'), ('A', 'A', 'CA അല്ലെങ്കിൽ SEBI രജിസ്റ്റർ ചെയ്ത മർച്ചന്റ് ബാങ്കറുടെ റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'ന്യായമായ മൂല്യത്തിൽ കുറഞ്ഞ തുകയ്ക്ക് ഷെയർ നൽകാൻ കഴിയില്ല.')],
 'വിദേശ നിക്ഷേപത്തിന്\nകൃത്യമായ നിയമമുണ്ട്', topics.CTAS['val'][0], theme='new',
 cap_ml='വിദേശ മലയാളി നിക്ഷേപകരിൽ നിന്ന് ഫണ്ട് സ്വീകരിക്കുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് നിർബന്ധമാണ്. സ്വീകാര്യമായ മാർഗ്ഗത്തിലൂടെയുള്ള മൂല്യ നിർണ്ണയം ഇതിന് ആവശ്യമാണ്. ഇതിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Issuing shares to foreign or NRI investors requires a formal valuation report. Shares cannot be issued below fair value. Planning to raise funds from foreign investors?',
 cap_mg='Foreign alleyengil NRI investors-il ninnu fund sweekarikkumbol valuation report nirbandhamaanu. Shares fair value-il kuranju nalkaan kazhiyilla. Ningalkku doubts undo?')

duo('qvd042', 'raising_round', 'A', 'beach', 'കമ്പനി വാല്യുവേഷൻ:\nപഴയ റിപ്പോർട്ട് മതിയോ?', [('A', 'wide', 'നിഖിലേ, കമ്പനി വാല്യുവേഷൻ റിപ്പോർട്ട് എത്ര കാലം ഉപയോഗിക്കാം?'), ('V', 'V', 'ദിവ്യേ, പോയ വർഷത്തെ റിപ്പോർട്ട് വെച്ച് പുതിയ നിക്ഷേപം വാങ്ങാമോ?'), ('A', 'A', 'വാല്യുവേഷൻ റിപ്പോർട്ട് ഏതാനും മാസങ്ങൾ മാത്രമേ ഉപയോഗിക്കാൻ കഴിയൂ.'), ('V', 'wide', 'ബിസിനസ് മാറുമ്പോൾ പുതിയ വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കണം.')],
 'മാറുന്ന ബിസിനസിന്\nപുതിയ വാല്യുവേഷൻ', topics.CTAS['val'][1], theme='faq',
 cap_ml='ഒരു വാല്യുവേഷൻ റിപ്പോർട്ട് ഒരു പ്രത്യേക തീയതിയിലേക്കുള്ളതാണ്. മാസങ്ങൾ കഴിയുമ്പോഴോ പുതിയ ഫണ്ടിംഗ് റൗണ്ട് വരുമ്പോഴോ വാല്യുവേഷൻ പുതുക്കേണ്ടി വരും. നിങ്ങളുടെ വാല്യുവേഷൻ റിപ്പോർട്ട് എപ്പോഴാണ് എടുത്തത്?',
 cap_en='A valuation report is valid for a specific date and limited timeframe. It needs an update when a new funding round happens. When was your last valuation done?',
 cap_mg='Oru valuation report specific date-ilekkullathaanu. Maasangal kazhiyumbol update cheyyendi varum. Ningalude valuation report eppozhanu eduthath?')
