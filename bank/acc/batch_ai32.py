# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act154', 'small_trader_acc', 'B', 'library', '3 കാര്യം:\nബില്ലുകൾ സൂക്ഷിക്കാൻ\nവേണ്ടി ശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'അനൂപേ, കടയിലെ എല്ലാ ചെറിയ വരവും ചെലവും കണക്കിൽ വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ബില്ലുകൾ കൃത്യമായി സൂക്ഷിച്ചില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഓരോ രേഖയും അക്കൗണ്ടിൽ കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'വ്യക്തമായ കണക്കുകൾ ബിസിനസിന് സുരക്ഷിതത്വമാണ്.')],
 'കണക്കുകൾ സൂക്ഷിക്കൂ\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കൂ', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ബിസിനസിലെ ചെറിയ ബില്ലുകളും വരവ് ചെലവുകളും കൃത്യമായി സൂക്ഷിക്കേണ്ടതിന്റെ പ്രാധാന്യം. നിങ്ങളുടെ അഭിപ്രായം പങ്കുവെക്കൂ.',
 cap_en='Keep every single receipt and invoice safely for your business accounts to avoid future troubles.',
 cap_mg='Kanakukal thettathe sookshikkuka. Ellaa billsum accountsil add cheyyuka.')

duo('acd155', 'notice_holder', 'B', 'rooftop', 'മൂന്ന് വർഷം കഴിഞ്ഞു\nപോർട്ടൽ തുറക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, പഴയ റിട്ടേൺ ഫയൽ ചെയ്യാൻ നോക്കിയപ്പോൾ പോർട്ടൽ എടുക്കുന്നില്ല.'), ('V', 'V', 'ആര്യേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യപ്പെടും.'), ('A', 'A', 'സമയപരിധി കഴിഞ്ഞാൽ റിട്ടേൺ സമർപ്പിക്കാൻ സാധിക്കില്ല.'), ('V', 'wide', 'വൈകിക്കാതെ കൃത്യസമയത്ത് തന്നെ ഫയൽ ചെയ്യുക.')],
 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nപോർട്ടൽ കിട്ടില്ല', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ വഴി റിട്ടേൺ ഫയൽ ചെയ്യാൻ കഴിയാത്ത സാഹചര്യം വരാം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='The portal blocks returns once 3 years have passed from the due date. Send this to a friend.',
 cap_mg='Moonu varsham kazhinjal GST portal block aakum. Friendinu ithu send cheyyu.')

duo('acd157', 'new_company_acc', 'A', 'home', 'പുതിയ നിയമം:\nനികുതിയേക്കുറിച്ച്\nഅറിഞ്ഞിരിക്കേണ്ടത്.', [('A', 'wide', 'അരുണേ, പുതിയ നിയമപ്രകാരം ടാക്സ് ഇയർ കണക്കാക്കുന്നത് എങ്ങനെ?'), ('V', 'V', 'സ്നേഹേ, പഴയ നിയമങ്ങൾ മാറി പുതിയ വ്യവസ്ഥകൾ വന്നു.'), ('A', 'A', 'സെക്ഷൻ നമ്പറുകളിലും മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്.'), ('V', 'wide', 'പുതിയ നിയമങ്ങൾ അറിഞ്ഞ് പ്രവർത്തിക്കുക.')],
 'പുതിയ നിയമങ്ങൾ\nമനസ്സിലാക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='വന്ന പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങളെക്കുറിച്ചും ടാക്സ് ഇയറിനെക്കുറിച്ചും അറിയുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Learn the new income tax rules and tax year changes to stay compliant with regulations.',
 cap_mg='Puthiya income tax niyamangal manassilakkuka. Acounts samshyangal chodikkuka.')

duo('acd158', 'small_trader_acc', 'A', 'classroom', 'GSTR-1 ശരിയായാൽ\n3B എഡിറ്റ് ചെയ്യാം.', [('A', 'wide', 'ആദർശേ, ജി.എസ്.ടി റിട്ടേണിലെ സെയിൽസ് വിവരങ്ങൾ ലോക്ക് ആകുന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, GSTR-1 ലെ വിവരങ്ങളാണ് 3B യിലേക്ക് വരുന്നത്.'), ('A', 'A', 'തെറ്റുകൾ ഉണ്ടെങ്കിൽ GSTR-1A ൽ തിരുത്തണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായി പരിശോധിച്ച ശേഷം ഫയൽ ചെയ്യുക.')],
 'തെറ്റുകൾ തിരുത്തുക\nറിട്ടേൺ നൽകുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ GSTR-1 ഉം 3B ഉം തമ്മിലുള്ള ബന്ധം മനസ്സിലാക്കുക. ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Sales figures in GSTR-3B come locked from GSTR-1. Fix errors in GSTR-1A first.',
 cap_mg='GSTR-1 thettiyal 3Byilum thettu varum. GSTR-1A thiruthuka.')

duo('acd159', 'nil_filer', 'A', 'hospital', 'കട പൂട്ടിയിട്ടും\nGST നമ്പർ ബാക്കി', [('A', 'wide', 'ജോസഫേ, ബിസിനസ് നിർത്തിയിട്ടും ജി.എസ്.ടി നമ്പർ ക്യാൻസൽ ചെയ്തില്ലേ?'), ('V', 'V', 'ലക്ഷ്മീ, സ്ഥാപനം പൂട്ടിയാലും റിട്ടേൺ കൊടുക്കേണ്ടി വരും.'), ('A', 'A', 'റിട്ടേൺ നൽകാതിരുന്നാൽ വലിയ പിഴ വരാം.'), ('V', 'wide', 'പ്രവർത്തിക്കാത്ത സ്ഥാപനത്തിന്റേയും ജി.എസ്.ടി കാൻസൽ ചെയ്യുക.')],
 'ബിസിനസ് പൂട്ടിയില്ലേ\nനമ്പർ ക്യാൻസൽ ചെയ്യൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കട പൂട്ടിയതിന് ശേഷം ജി.എസ്.ടി നമ്പർ ക്യാൻസൽ ചെയ്യാൻ മറന്ന സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Did you close your shop but keep the GST number active? Send this to your friend.',
 cap_mg='Kada poottiyenkilum GST number ullavarkku ithu send cheyyu.')

desk('ack009', 'nil_filer', 'A', 'GST റിട്ടേൺ വൈകിയാൽ\nഅക്കൗണ്ട് പൂട്ടി പോകുമോ?', [('W', 'wide', 'കമ്പനിയുടെ GST റിട്ടേൺ വൈകിയാൽ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ വഴി ഫയൽ ചെയ്യാൻ പറ്റില്ല.'), ('W', 'close', 'സെയിൽസ് ഒന്നും ഇല്ലാത്ത മാസവും റിട്ടേൺ നൽകണോ?'), ('K', 'panel:shop', 'കച്ചവടം ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി കൊടുക്കണം.'), ('K', 'panel:calendar', 'രശ്മി മാസങ്ങളോളം സെയിൽസ് ഇല്ലാത്തപ്പോഴും റിട്ടേൺ മുടക്കിയില്ല.'), ('W', 'think:notice', 'പോർട്ടൽ ബ്ലോക്ക് ആയാൽ പിന്നെ കാര്യങ്ങൾ എങ്ങനെ ശരിയാക്കും?'), ('K', 'panel:laptop', '2025 ജൂലൈ മുതൽ മൂന്ന് വർഷം പഴയ റിട്ടേൺ പോർട്ടലിൽ നടക്കില്ല.'), ('K', 'panel:docs', 'GSTR-1 ഫയൽ ചെയ്ത ശേഷമേ 3B ശരിയാക്കാൻ സാധിക്കൂ.'), ('W', 'gag:shake', 'അപ്പോ കച്ചവടം ഇല്ലെങ്കിലും ഓരോ മാസവും പോർട്ടൽ നോക്കണം!'), ('K', 'wide', 'അതെ. കൃത്യമായി കണക്കുകൾ നൽകിയാൽ ഒരു ബുദ്ധിമുട്ടും വരില്ല.')],
 'GST റിട്ടേൺ മുടക്കരുത്\nപോർട്ടൽ ബ്ലോക്ക് ഒഴിവാക്കൂ', topics.CTAS['acc'][1], example='രശ്മി', theme='faq', opener='phone',
 cap_ml='കച്ചവടം ഇല്ലെങ്കിലും GST നിൽ റിട്ടേണുകൾ കൃത്യസമയത്ത് ഫയൽ ചെയ്യണം. മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേണുകൾ പോർട്ടലിൽ ബ്ലോക്ക് ആകാൻ സാധ്യതയുണ്ട്. കൂടുതൽ അറിയാൻ ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even with zero sales, GST nil returns must be filed on time. Returns older than 3 years get blocked on the portal. Comment ACCOUNTS to know more.',
 cap_mg='Kachavadam illelum GST nil returns krithyamayi file cheyyanam. 3 varsham kazhinja returns portal-il block aakam. Kooduthal ariyaan ACCOUNTS enn comment cheyyu.')

desk('ack010', 'freelancer_itr', 'A', 'ITR ഫയലിംഗ് വൈകിയാൽ\nഅനാവശ്യ തുക നൽകേണ്ടി വരുമോ?', [('W', 'wide', 'പേഴ്സണൽ ITR ഫയലിംഗ് വൈകിയാൽ വലിയ തുക കൊടുക്കേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'അതെ. സമയം കഴിഞ്ഞാൽ 1000 അല്ലെങ്കിൽ 5000 നൽകേണ്ടി വരും.'), ('W', 'close', 'വൈകി ഫയൽ ചെയ്താൽ ഇത്രയും വലിയ തുക നൽകണമോ?'), ('K', 'panel:docs', 'നീതു ടാക്സ് തീയതികൾക്ക് മുന്നേ തന്നെ ഫയലിംഗ് പൂർത്തിയാക്കി.'), ('K', 'panel:calendar', 'അവൾ വരുമാനം കൃത്യമായി കാണിച്ച് അനാവശ്യ തുക ഒഴിവാക്കി.'), ('W', 'think:notice', 'പുതിയ ഇൻകം ടാക്സ് നിയമത്തിൽ എന്തെങ്കിലും മാറ്റമുണ്ടോ?'), ('K', 'panel:laptop', '2026 ഏപ്രിൽ 1 മുതൽ പുതിയ ടാക്സ് ഇയർ രീതിയാണ് വരുന്നത്.'), ('K', 'panel:certificate', 'കൃത്യമായി സാമ്പത്തിക വർഷത്തെ വിവരങ്ങൾ സമയത്ത് സമർപ്പിക്കണം.'), ('W', 'gag:papers', 'അയ്യോ! എന്നാൽ ഉടൻ തന്നെ കണക്കുകൾ എല്ലാം റെഡിയാക്കാം!'), ('K', 'react:laugh', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ് ഉള്ളത്? താഴെ കമന്റ് ചെയ്യൂ!')],
 'ITR സമയത്ത് നൽകാം\nലേറ്റ് തുകകൾ ഒഴിവാക്കാം', topics.CTAS['acc'][0], example='നീതു', theme='new', opener='docs',
 cap_ml='ITR ഫയലിംഗ് വൈകിയാൽ 1,000 അല്ലെങ്കിൽ 5,000 നൽകേണ്ടി വരാം. 2026 ഏപ്രിൽ 1 മുതൽ പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങൾ പ്രാബല്യത്തിൽ വരുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ് ഉള്ളത്? കമന്റ് ചെയ്യൂ!',
 cap_en='Delaying ITR filing can lead to additional payments of Rs 1,000 or Rs 5,000. New Income-tax rules apply from 1 April 2026. What doubts do you have? Comment below!',
 cap_mg='ITR filing vaikiyaal 1,000 allengil 5,000 nalkendiyavaral. 2026 April 1 muthal puthiya Income Tax niyamangal varunnu. Ngalute samshayam enthaanu? Comment cheyyu!')

