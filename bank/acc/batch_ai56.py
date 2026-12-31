# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd266', 'notice_holder', 'B', 'home', '3 വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ\nബ്ലോക്ക് ആകാം', [('A', 'wide', 'അരുണേ, പഴയ റിട്ടേൺ ഫയൽ ചെയ്യാൻ നോക്കി.'), ('V', 'V', 'സ്നേഹേ, പോർട്ടൽ എറർ കാണിക്കുന്നു.'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'wide', 'കാലാവധി തീരും മുൻപ് ഫയൽ ചെയ്യുക.')],
 'കാലാവധി കഴിഞ്ഞാൽ പോർട്ടൽ\nപൂട്ടും, സമയത്തിന് കണക്കുകൾ\nതീർക്കുക.', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞ ജി.എസ്.ടി റിട്ടേണുകൾ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും. ഈ പ്രശ്നം ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?',
 cap_en='The portal blocks GST returns after three years. Clear your pending filings before time runs out.',
 cap_mg='MOODU VARSHAM KAZHINJAL GST PORTAL BLOCK AKUM. PENDING RETURNS TIME KAZHIYUM MUMP FILE CHEYYUKA.')

duo('acd267', 'new_company_acc', 'B', 'library', 'ഇൻകം ടാക്സ് ആക്ട് മാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'അനൂപേ, പുതിയ നിയമം വന്നിട്ടുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി മുതൽ പഴയ സെക്ഷൻ അല്ല.'), ('A', 'A', 'ടാക്സ് ഇയർ എന്നാണ് പറയുക.'), ('V', 'wide', 'പുതിയ മാറ്റങ്ങൾ അറിഞ്ഞ് ഫയൽ ചെയ്യുക.')],
 'നിയമങ്ങൾ മാറുമ്പോൾ,\nകണക്കുകൾ സൂക്ഷ്മമായി ചെയ്യുക.', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങളും മാറ്റങ്ങളും അറിഞ്ഞിരിക്കുക. ഇത് ബിസിനസിനെ എങ്ങനെ ബാധിക്കും?',
 cap_en='Understand the new income tax rules and tax year changes to stay compliant.',
 cap_mg='PUTHIYA INCOME TAX NIYAMANGAL ARIYUKA. TAX YEAR MATANGAL MANASSILAKKUKA.')

duo('acd268', 'freelancer_itr', 'A', 'rooftop', 'ഐ.ടി.ആർ വൈകിയാൽ ലേറ്റ് ഫീ എത്ര?', [('A', 'wide', 'ശ്യാമേ, സമയത്തിന് ഐ.ടി.ആർ നൽകിയില്ലെങ്കിൽ.'), ('V', 'V', 'ആര്യേ, പിഴ തുക എത്ര വരും?'), ('A', 'A', 'വരുമാനത്തിന് അനുസരിച്ച് മാറാം.'), ('V', 'wide', 'ആയിരം മുതൽ അയ്യായിരം വരെ.')],
 'വൈകും തോറും പിഴ കൂടും,\nസമയത്തിന് ഫയൽ ചെയ്യുക.', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഐ.ടി.ആർ വൈകിപ്പിച്ചാൽ വലിയ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. സമയപരിധിക്ക് മുൻപ് ഫയൽ ചെയ്യാൻ ശ്രദ്ധിക്കുക.',
 cap_en='Delayed ITR filing attracts late fees up to five thousand rupees based on income.',
 cap_mg='ITR VAIKIYAL LATE FEE VARUM. INCOME ANUSARICHIYUM KUDAM.')

duo('act269', 'small_trader_acc', 'B', 'metro', '3 കാര്യം: അക്കൗണ്ട്സ് കൃത്യമാക്കാൻ', [('A', 'wide', 'കിരണേ, ബില്ലുകൾ സൂക്ഷിക്കുക പ്രധാനമാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഓരോ വരവും ചെലവും എഴുതണം.'), ('A', 'A', 'കൃത്യമായ സമയത്ത് റിട്ടേൺ നൽകുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കൂ.')],
 'കണക്കുകൾ വ്യക്തമായാൽ,\nബിസിനസ് സുരക്ഷിതമാകും.', topics.CTAS['acc'][1], theme='tip',
 cap_ml='അക്കൗണ്ട്സ് കൃത്യമായി സൂക്ഷിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ പാലിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Follow these three simple tips to keep your business accounts clean and error-free.',
 cap_mg='ACCOUNTS KRITHYAMAYI SOOKSHIKKAN EE MOODU KARIYANGAL PALIKKUKA.')

duo('acd270', 'new_company_acc', 'A', 'home', 'GSTR-1 ലും 3B ലും വ്യത്യാസമുണ്ട്', [('A', 'wide', 'അരുണേ, സെയിൽസ് ഡാറ്റ നൽകുന്നത് എവിടെയാണ്?'), ('V', 'V', 'സ്നേഹേ, GSTR-1 ലാണ് നൽകുന്നത്.'), ('A', 'A', 'ഇത് 3B യെ ബാധിക്കുമോ?'), ('V', 'wide', 'ഇപ്പോൾ 3B ഡാറ്റ ലോക്ക് ആകും.')],
 'ജി.എസ്.ടി റിട്ടേണുകൾ\nനൽകുമ്പോൾ, തെറ്റുകൾ വരാതെ\nനോക്കുക.', topics.CTAS['acc'][1], theme='crm',
 cap_ml='GSTR-1 ഉം GSTR-3B ഉം തമ്മിലുള്ള വ്യത്യാസവും പുതിയ ലോക്കിംഗ് രീതിയും അറിയുക.',
 cap_en='Know how GSTR-1 locks your 3B sales figures and why accuracy matters.',
 cap_mg='GSTR-1 UMM GSTR-3B UMM THAMMILULLA VYTHYASAM ARIYUKA.')
