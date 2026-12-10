# fp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd066', 'early_revenue', 'B', 'home', 'ബിസിനസ് ലാഭത്തിലാണ്\nഎന്നിട്ടും ശമ്പളം കൊടുക്കാൻ കാശില്ല', [('A', 'wide', 'അരുണേ, ബുക്കിൽ നോക്കുമ്പോൾ ലാഭമുണ്ട്, പക്ഷേ ബാങ്കിൽ കാശില്ല.'), ('V', 'V', 'സ്നേഹേ, ക്യാഷ് ഫ്ലോ പ്രൊജക്ഷൻ ഇല്ലാത്തതുകൊണ്ടാണ് ഇങ്ങനെ സംഭവിക്കുന്നത്.'), ('A', 'A', 'പണം കയ്യിൽ വരുന്നതും സാധനങ്ങൾ വാങ്ങുന്നതും മുൻകൂട്ടി കാണണം.'), ('V', 'wide', 'ബ്രേക്ക് ഈവൻ എപ്പോഴാണെന്ന് അറിഞ്ഞാൽ ഈ ബുദ്ധിമുട്ട് ഒഴിവാക്കാം.')],
 'ലാഭം വേറെ\nകയ്യിലെ പണം വേറെ', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ബിസിനസ് ലാഭത്തിലായാലും കയ്യിൽ പണമില്ലാത്ത അവസ്ഥ വരാം. ക്യാഷ് ഫ്ലോ കൃത്യമായി പ്ലാൻ ചെയ്താൽ ഈ പ്രതിസന്ധി ഒഴിവാക്കാം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് സംഭവിക്കാറുണ്ടോ?',
 cap_en='Profit is different from cash flow. Planning your cash flow helps avoid running out of money for salaries. Do you track your monthly cash flow?',
 cap_mg='Business labhathil aayalum kayyil panamillatha avastha varam. Cash flow krithyamayi plan cheythal ee prathisandhi ozhivakkam. Ningalude businessil ith sambhavikkarundo?')

duo('fpd067', 'pre_revenue', 'A', 'beach', 'വരുമാനം തുടങ്ങിയില്ല\nപിന്നെന്തിനാണ് പ്രൊജക്ഷൻ?', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് തുടങ്ങിയിട്ടല്ലേ ഉള്ളൂ, ഇപ്പോൾ എന്തിനാണ് കണക്ക്?'), ('V', 'V', 'ദിവ്യേ, തുടങ്ങുന്നതിന് മുൻപേ എത്ര ചിലവ് വരുമെന്ന് അറിഞ്ഞിരിക്കണം.'), ('A', 'A', 'കസ്റ്റമേഴ്സിനെ കിട്ടാൻ എത്ര പണം ചിലവാകും എന്ന് എഴുതി വെക്കണം.'), ('V', 'wide', 'റിയലിസ്റ്റിക് ആയ നമ്പറുകൾ ഇൻവെസ്റ്റർക്ക് വലിയ വിശ്വാസം നൽകും.')],
 'തുടങ്ങും മുൻപേ\nകണക്കുകൾ കയ്യിൽ വേണം', topics.CTAS['fp'][1], theme='crm',
 cap_ml='വരുമാനം തുടങ്ങുന്നതിന് മുൻപേ പ്രൊജക്ഷൻ തയ്യാറാക്കുന്നത് വലിയ തെറ്റുകൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഇത് ഇൻവെസ്റ്റർമാർക്ക് നിങ്ങളുടെ പ്ലാനിലുള്ള വ്യക്തത കാണിക്കുന്നു. നിങ്ങൾ പ്രൊജക്ഷൻ തയ്യാറാക്കിയോ?',
 cap_en='Preparing projections before earning revenue helps avoid big mistakes. It shows investors your clarity of plan. Have you prepared your projections?',
 cap_mg='Varumanam thudangunnathinu munpe projection thayyarakkunnath valiya thettukal ozhivakkan sahayikkum. Ith investor-markk ningalude planilulla vyakthatha kanikkunnu.')

duo('fpt068', 'early_revenue', 'A', 'library', '3 കാര്യം:\nപ്രൊജക്ഷനിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അനൂപേ, ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, മൂന്ന് വർഷത്തെ കണക്കും ആദ്യ വർഷം മാസക്കണക്കും വേണം.'), ('A', 'A', 'പി ആൻഡ് എൽ, ക്യാഷ് ഫ്ലോ, ബ്രേക്ക് ഈവൻ എന്നിവ നിർബന്ധമാണ്.'), ('V', 'wide', 'എല്ലാ കണക്കുകൾക്കും വ്യക്തമായ അസംപ്ഷൻസ് എഴുതി വെക്കണം.')],
 'കൃത്യമായ കണക്ക്\nബിസിനസ് വളർത്തും', topics.CTAS['fp'][1], theme='tip',
 cap_ml='ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. ഇത് ബാങ്ക് ലോണിനും ഇൻവെസ്റ്റർമാർക്കും ഒരുപോലെ ആവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസ് റിപ്പോർട്ട് തയ്യാറാണോ?',
 cap_en='Here are 3 key things to focus on while preparing financial projections. Both banks and investors require these. Is your business report ready?',
 cap_mg='Financial projection thayyarakkumpol shraddhikkenda 3 pradhana karyangal ivayanu. Ith bank loan-um investor-markkum orupole aavashyamanu. Ningalude business report thayyarano?')

desk('fpk001', 'investor_pitch', 'A', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\nഎങ്ങനെയാണ് ഈ ലാഭം?', [('W', 'wide', 'സത്യം പറ, എന്റെ ബിസിനസ് പ്ലാൻ കണ്ട് ഇൻവെസ്റ്റർ ചിരിക്കുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ തന്നെ എഴുതിയ ഈ നമ്പറുകൾക്ക് വ്യക്തമായ കാരണങ്ങൾ വേണം.'), ('W', 'close', 'അതെന്താ? ഈ വർഷം ഇത്ര ലാഭം കിട്ടും എന്ന് എഴുതിയാൽ പോരേ?'), ('K', 'panel:growth', 'യൂസഫ് ചെയ്തത് നോക്ക്. അവൻ ഓരോ മാസത്തെയും വരുമാനം കൃത്യമായി പ്ലാൻ ചെയ്തു.'), ('K', 'panel:docs', 'ആദ്യ വർഷം മാസം തോറും, പിന്നെ രണ്ട് വർഷത്തേക്ക് ആകെ ഉള്ള കണക്കും വെച്ചു.'), ('W', 'think:chat', 'വെറുതെ ഒരു നമ്പർ ഇട്ടാൽ അവർക്ക് മനസ്സിലാകുമോ?'), ('K', 'panel:search', 'ഇൻവെസ്റ്റർമാർ നോക്കുന്നത് നിന്റെ കസ്റ്റമേഴ്സ് എങ്ങനെ കൂടും എന്നാണ്.'), ('K', 'panel:scale', 'വില, വളർച്ച, ചെലവ്, സ്റ്റാഫിനെ എടുക്കുന്ന രീതി എല്ലാം ഇതിൽ വേണം.'), ('W', 'gag:papers', 'ഒരു കണക്ക് ചോദിച്ചതിന് ഇത്രയും പേപ്പറുകൾ വേണോ?'), ('K', 'react:laugh', 'വിശ്വസിക്കാൻ പറ്റുന്ന കണക്കുകൾ ഉണ്ടെങ്കിൽ മാത്രമേ അവർ പണം മുടക്കൂ.'), ('W', 'close', 'എന്നാൽ ശരിയായ രീതിയിൽ തന്നെ ഇത് തയ്യാറാക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nവിശ്വാസ്യത നൽകുന്നു', topics.CTAS['fp'][1], example='യൂസഫ്', theme='new', opener='growth',
 cap_ml='ബിസിനസ് പിച്ചുകളിൽ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ എങ്ങനെ നൽകണം എന്ന് നോക്കാം. ആദ്യ വർഷം മാസം തോറും കണക്കുകൾ നൽകുന്നത് വിശ്വാസ്യത കൂട്ടും. നിങ്ങളുടെ വരുമാനവും ചെലവും കൃത്യമായി പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Learn how to present financial projections for investor pitches. Monthly data for the first year increases credibility. Do you have a realistic plan for your revenue and costs?',
 cap_mg='investor pitch financial projections malayalam business tips')

desk('fpk002', 'bank_loan', 'A', 'ലോണിന് പോയപ്പോൾ\nപ്രൊജക്റ്റ് റിപ്പോർട്ട് ചോദിച്ചു!', [('W', 'wide', 'ബാങ്കിൽ പോയപ്പോൾ പ്രൊജക്റ്റ് റിപ്പോർട്ട് ചോദിച്ചു. ഞാൻ പെട്ടുപോകുമോ?'), ('K', 'react:shock', 'ഇല്ല. ലോൺ കിട്ടാൻ മൂന്ന് വർഷത്തെ വരുമാന കണക്കുകൾ ബാങ്കിന് ആവശ്യമാണ്.'), ('W', 'close', 'ഇത്രയും നാളത്തെ കണക്ക് എന്റെ കയ്യിൽ ഇല്ലല്ലോ!'), ('K', 'panel:bakery', 'ഫിലിപ്പ് ചെയ്തത് നോക്ക്. അവൻ തന്റെ കടയുടെ വരും വർഷത്തെ വരുമാനം പ്ലാൻ ചെയ്തു.'), ('K', 'panel:calendar', 'ഓരോ മാസവും എത്ര കസ്റ്റമേഴ്സ് വരുമെന്ന് അവൻ കൃത്യമായി എഴുതി വെച്ചു.'), ('W', 'think:phone', 'ഇതൊക്കെ വെറുതെ ഊഹിച്ചു എഴുതിയാൽ മതിയോ?'), ('K', 'panel:approved', 'പോര. നിന്റെ ബിസിനസിലെ മുൻപത്തെ വളർച്ചയുമായി ഇത് ചേർന്ന് നിൽക്കണം.'), ('K', 'panel:bank', 'ക്യാഷ് ഫ്ലോ, ലാഭം, തിരിച്ചടവ് ശേഷി എന്നിവ ബാങ്ക് പ്രത്യേകം പരിശോധിക്കും.'), ('W', 'gag:shake', 'ഈ നമ്പറുകൾ എല്ലാം കൂട്ടിമുട്ടിക്കാൻ വലിയ പാടാണല്ലോ!'), ('K', 'react:smile', 'യാഥാർത്ഥ്യത്തോട് ചേർന്ന കണക്കുകൾ ഉണ്ടെങ്കിൽ ലോൺ നടപടികൾ എളുപ്പമാകും.'), ('W', 'close', 'ശരിയാണ്, ഇനി കൃത്യമായി കണക്കുകൾ നോക്കാം.')],
 'ബാങ്ക് ലോണിന്\nകൃത്യമായ കണക്കുകൾ നിർബന്ധം', topics.CTAS['fp'][0], example='ഫിലിപ്പ്', theme='faq', opener='bank',
 cap_ml='ബാങ്ക് ലോണുകൾക്ക് അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്റ്റ് റിപ്പോർട്ടും മൂന്ന് വർഷത്തെ കണക്കുകളും പ്രധാനമാണ്. നിങ്ങളുടെ ബിസിനസിന്റെ വരുമാനവും തിരിച്ചടവ് ശേഷിയും ഇതിലൂടെ ബാങ്ക് വിലയിരുത്തുന്നു. റിപ്പോർട്ട് തയ്യാറാണോ?',
 cap_en='Project reports and three-year financial projections are essential for bank loans. Banks evaluate your revenue and repayment capacity through these. Is your report ready?',
 cap_mg='bank loan project report financial projections malayalam')

