# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd214', 'nil_filer', 'A', 'office', 'കച്ചവടമില്ലാത്ത മാസം\nGST റിട്ടേൺ ചെയ്യണോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസിൽ കച്ചവടമില്ലാത്ത മാസം GST റിട്ടേൺ കൊടുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'നേഹ, ഒരു വിൽപനയും നടന്നില്ലെങ്കിൽ പിന്നെ എന്തിന് ഫയൽ ചെയ്യണം?'), ('A', 'A', 'വിൽപന ഇല്ലെങ്കിലും പോർട്ടലിൽ നിൽ റിട്ടേൺ കൊടുക്കണം.'), ('V', 'wide', 'ചെയ്തില്ലെങ്കിൽ ലേറ്റ് ഫീ വരികയും സിസ്റ്റം ബ്ലോക്കാവുകയും ചെയ്യും.')],
 'കച്ചവടമില്ലെങ്കിലും\nറിട്ടേൺ നൽകണം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസിൽ കച്ചവടം ഒന്നും നടക്കാത്ത മാസങ്ങളിലും GST റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. നിൽ റിട്ടേൺ നൽകിയില്ലെങ്കിൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. തുടർച്ചയായി മുടങ്ങിയാൽ പോർട്ടൽ ബ്ലോക്കാവാൻ സാധ്യതയുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='GST returns must be filed even if there are no sales in a month. Failing to file nil returns leads to late fees and portal blocking. Comment your questions below and we will make reels on good ones.',
 cap_mg='Business-il kachavadam onnum nadakkatha masangalilum GST return file cheyyendathund. Nil return nalkiyallengil late fee nalkendiyavarum. Ningalkk ithil enth samshayam aanu? Comment cheyyu, nalla chodyangalkk njangal reel cheyyum.')

duo('acd215', 'notice_holder', 'B', 'rooftop', 'പഴയ GST റിട്ടേൺ\nഇപ്പോൾ കൊടുക്കാനാകുമോ?', [('A', 'wide', 'ശ്യാമേ, പഴയ GST റിട്ടേൺ പോർട്ടലിൽ ഫയൽ ചെയ്യാൻ പറ്റുന്നില്ലല്ലോ.'), ('V', 'V', 'ആര്യേ, എത്ര വർഷത്തെ റിട്ടേൺ ആണ് ബാക്കിയുള്ളത്?'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'wide', 'സമയത്ത് ചെയ്യതിരുന്നാൽ പിന്നീട് ഫയൽ ചെയ്യാൻ കഴിയില്ല.')],
 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nപോർട്ടൽ അടയും', topics.CTAS['acc'][1], theme='faq',
 cap_ml='GST പോർട്ടലിൽ റിട്ടേൺ ഫയൽ ചെയ്യാനുള്ള കാലാവധി മൂന്ന് വർഷമായി പരിമിതപ്പെടുത്തിയിട്ടുണ്ട്. ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് മൂന്ന് വർഷം പൂർത്തിയായാൽ പോർട്ടൽ ബ്ലോക്കാകും. സമയബന്ധിതമായി ഫയലിംഗ് പൂർത്തിയാക്കൂ. ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST portal blocks return filing once 3 years have passed from the due date. Ensure all your pending compliance is completed on time. Send this to a friend running a business.',
 cap_mg='GST portal-il return file cheyyanulla kalavadhi moonnu varshamayi perimithappeduthiyittund. Due date kazhinj moonnu varsham poorthiyayal portal block aakum. Business cheyyunna koottukaranu ith ayachu kodukku.')

duo('acd216', 'small_trader_acc', 'B', 'metro', 'GSTR-1 തെറ്റിയാൽ\n3B മാറ്റി എഴുതാമോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ GSTR-1 ലെ തെറ്റ് 3B-യിൽ മാറ്റാൻ പറ്റുന്നില്ലല്ലോ.'), ('V', 'V', 'അഞ്ജലീ, പോർട്ടലിൽ അത് ലോക്ക് ആയിട്ടാണോ കാണിക്കുന്നത്?'), ('A', 'A', '3B-യിലെ കണക്കുകൾ GSTR-1-ൽ നിന്ന് നേരിട്ട് ലോക്കാവുന്നതാണ്.'), ('V', 'wide', 'മാറ്റം വരുത്താൻ GSTR-1A ഫോം ഉപയോഗിച്ച് തിരുത്തണം.')],
 'തെറ്റുകൾ തിരുത്താൻ\nGSTR-1A ഉപയോഗിക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='GSTR-3B ഫയൽ ചെയ്യുമ്പോൾ കണക്കുകൾ GSTR-1 അടിസ്ഥാനമാക്കി ലോക്ക് ചെയ്ത നിലയിലാണ് വരുന്നത്. ഇതിൽ മാറ്റം വരുത്താൻ ഫയലിംഗിന് മുൻപ് GSTR-1A ഫോം ഉപയോഗിച്ച് തിരുത്തൽ വരുത്തണം. കൃത്യമായ കണക്കുകൾ നൽകാൻ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='GSTR-3B figures come locked based on GSTR-1. Any corrections must be made using GSTR-1A before filing 3B. Always verify sales figures before submitting returns. Comment ACCOUNTS to know more.',
 cap_mg='GSTR-3B file cheyyumbol kanakkukal GSTR-1 adisthanamaakki lock cheytha nilayilanu varunnath. Ithil maattam varuthhan filing-nu munp GSTR-1A form upayogich thiruthal varuthanam. Kooduthal vivarangalkk ACCOUNTS enn comment cheyyu.')

duo('acd217', 'new_company_acc', 'A', 'classroom', 'ഇൻകം ടാക്സ് നിയമത്തിൽ\nവന്ന മാറ്റം അറിയാമോ?', [('A', 'wide', 'ആദർശേ, ഇൻകം ടാക്സ് റിട്ടേൺ നോക്കുമ്പോൾ പുതിയ സെക്ഷനുകൾ കാണുന്നു.'), ('V', 'V', 'നിമ്മീ, പഴയ 1961-ലെ നിയമം മാറിയത് അറിഞ്ഞില്ലേ?'), ('A', 'A', 'പുതിയ ഇൻകം ടാക്സ് ആക്ട് പ്രകാരം ടാക്സ് ഇയർ എന്നാണ് അറിയപ്പെടുക.'), ('V', 'wide', 'പഴയ സെക്ഷനുകൾക്ക് പകരം പുതിയ നിയമത്തിലെ വ്യവസ്ഥകൾ പഠിക്കണം.')],
 'നിയമ മാറ്റങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് ആക്ട് നടപ്പിലായതോടെ അസസ്മെന്റ് ഇയറിന് പകരം ടാക്സ് ഇയർ എന്ന രീതി വന്നിട്ടുണ്ട്. പഴയ സെക്ഷനുകളിൽ മാറ്റങ്ങൾ വന്നതിനാൽ റിട്ടേൺ ചെയ്യുമ്പോൾ ശ്രദ്ധ വേണം. കൃത്യമായ അക്കൗണ്ടിംഗ് രീതികൾ പിന്തുടരുക. കൂടുതൽ അറിയാൻ ITR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='With the implementation of the new Income-tax Act, terms and sections have been updated. Ensure you are following the latest rules for Tax Year filings. Comment ITR to get assistance.',
 cap_mg='Puthiya Income-tax Act nadappilayathode assessment year-nu pakaram Tax Year ennath vannittund. Puthiya rules anusarich venam filing nadathan. Kooduthal ariyan ITR enn comment cheyyu.')

duo('act218', 'small_trader_acc', 'A', 'home', '3 കാര്യം:\nഅക്കൗണ്ട് പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ', [('A', 'wide', 'അരുണേ, ബിസിനസിൽ അക്കൗണ്ട് പ്രശ്നങ്ങൾ വരാതിരിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ കൃത്യമായി നടത്തിയാൽ മതി.'), ('A', 'A', 'നിൽ റിട്ടേണുകൾ മുടക്കരുത്, GSTR-1 ശ്രദ്ധിച്ചു ഫയൽ ചെയ്യുക, ITR വൈകിക്കരുത്.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ ചെയ്താൽ നോട്ടിസുകൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ അക്കൗണ്ടിംഗ്\nബിസിനസിന് സുരക്ഷിതം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ബിസിനസ് ചെയ്യുമ്പോൾ അക്കൗണ്ടിംഗ് നോട്ടീസുകൾ ഒഴിവാക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക: കച്ചവടമില്ലെങ്കിലും നിൽ റിട്ടേൺ സമർപ്പിക്കുക, GSTR-1 ഫയൽ ചെയ്യുമ്പോൾ തെറ്റുകൾ വരാതെ നോക്കുക, ITR ലേറ്റ് ഫീ ഒഴിവാക്കാൻ സമയത്ത് ചെയ്യുക. നിങ്ങളുടെ കൂട്ടത്തിലുള്ള പ്രവാസി ബിസിനസുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep 3 things in mind to avoid tax notices: file nil returns on time, avoid mistakes in GSTR-1, and file ITR before the due date. Send this to your NRI friend starting a business.',
 cap_mg='Business cheyyumbol accounting notices ozhivakkan ee 3 karyangal orkkuka: nil returns samayath samarpikkuka, GSTR-1-il thettukal ozhivakkuka, ITR samayath file cheyyuka. Ningalude koottululla Pravasi businesskaranu ith ayachu kodukku.')

desk('ack012', 'nil_filer', 'A', 'ജി.എസ്.ടി റിട്ടേൺ വൈകിയാൽ\nപൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'ജി.എസ്.ടി റിട്ടേൺ സെയിൽസ് ഇല്ലെങ്കിലും കൊടുത്തില്ലെങ്കിൽ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നിൽ റിട്ടേൺ നീ കൃത്യമായി കൊടുക്കണം.'), ('W', 'close', 'കച്ചവടം ഇല്ലാത്ത മാസവും എന്തിന് റിട്ടേൺ നൽകണം?'), ('K', 'panel:shop', 'നമ്മുടെ അഖിൽ കച്ചവടം ഇല്ലെങ്കിലും റിട്ടേൺ മുടക്കിയില്ല.'), ('K', 'panel:laptop', 'അവൻ എല്ലാ മാസവും നിൽ റിട്ടേൺ നൽകി നമ്പർ സുരക്ഷിതമാക്കി.'), ('W', 'think:warning', 'മൂന്ന് വർഷം വൈകിയാൽ റിട്ടേൺ പോർട്ടൽ അടഞ്ഞുപോകുമോ?'), ('K', 'panel:notice', 'അതെ. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പഴയ റിട്ടേൺ പോർട്ടൽ തടയും.'), ('K', 'panel:tick', 'GSTR-1A വഴി തെറ്റുകൾ 3B-ക്ക് മുമ്പ് തിരുത്താം.'), ('W', 'gag:papers', 'വിൽപന ഇല്ലെങ്കിലും പേപ്പർ കൊടുക്കണമെന്ന് ഇപ്പോൾ മനസ്സിലായി!'), ('K', 'react:laugh', 'കൃത്യമായ കണക്കുകൾ ഉണ്ടെങ്കിൽ ബിസിനസ്സ് സുരക്ഷിതമാണ്.'), ('W', 'close', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, മറുപടി നൽകാം.')],
 'നിൽ റിട്ടേണും കൃത്യമായി\nഫയൽ ചെയ്യൂ', topics.CTAS['acc'][1], example='അഖിൽ', theme='faq', opener='laptop',
 cap_ml='കച്ചവടം ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ കൃത്യസമയത്ത് നൽകണം. മൂന്ന് വർഷം വൈകിയാൽ പോർട്ടലിൽ റിട്ടേൺ സമർപ്പിക്കാൻ കഴിയില്ല. നിങ്ങളുടെ റിട്ടേണുകൾ കൃത്യമാണോ?',
 cap_en='Nil GST returns must be filed even if there are no sales. The portal blocks returns after three years from the due date. Are your GST filings up to date?',
 cap_mg='Kachavadam illengilum GST return krithyamayi nalkanam. 3 varsham vaukiyal portal block aakum. Ningalude GST filings krithyamano?')

desk('ack013', 'freelancer_itr', 'A', 'ITR ഫയലിംഗ് വൈകിയാൽ\nവലിയ തുക നഷ്ടപ്പെടുമോ?', [('W', 'wide', 'ഇൻകം ടാക്സ് ITR സമർപ്പിക്കൽ വൈകിയാൽ വൻ തുക അധികം നൽകേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ സമയത്ത് നൽകിയില്ലെങ്കിൽ അധിക തുക നൽകേണ്ടി വരും.'), ('W', 'close', 'കൃത്യമായി ഫയൽ ചെയ്തില്ലെങ്കിൽ എത്ര തുക അധികം വരും?'), ('K', 'panel:docs', 'നമ്മുടെ ഗോവിന്ദൻ തന്റെ ITR കൃത്യസമയത്ത് ഫയൽ ചെയ്തു.'), ('K', 'panel:tick', 'അവൻ തീയതി ഓർത്തുവെച്ച് അധിക തുക ഒഴിവാക്കി മുന്നേറി.'), ('W', 'think:calendar', 'സമയപരിധി കഴിഞ്ഞാൽ അധികമായി എത്ര നൽകേണ്ടി വരും?'), ('K', 'panel:notice', 'വരുമാനം അഞ്ച് ലക്ഷം വരെ ആയിരവും മുകളിൽ അയ്യായിരവും വരും.'), ('K', 'panel:certificate', 'പുതിയ ആക്ട് അനുസരിച്ച് ടാക്സ് ഇയർ എന്നാണ് അറിയപ്പെടുന്നത്.'), ('W', 'gag:shake', 'ഐടിആർ കൃത്യസമയത്ത് നൽകിയില്ലെങ്കിൽ പണം നഷ്ടമാകുമല്ലോ!'), ('K', 'react:laugh', 'തീയതികൾ ശ്രദ്ധിച്ച് റിട്ടേൺ നൽകിയാൽ സമാധാനമായിരിക്കാം.')],
 'തീയതി ഓർത്തുവെച്ച്\nITR സമർപ്പിക്കൂ', topics.CTAS['acc'][0], example='ഗോവിന്ദൻ', theme='new', opener='docs',
 cap_ml='ആദായനികുതി റിട്ടേൺ തീയതിക്ക് ശേഷം സമർപ്പിച്ചാൽ അധിക തുക നൽകേണ്ടി വരും. വരുമാനം അഞ്ച് ലക്ഷം വരെ ആയിരവും അതിനു മുകളിൽ അയ്യായിരവുമാണ് വരുന്നത്. നിങ്ങൾ ITR സമർപ്പിച്ചോ?',
 cap_en='Late ITR filing attracts an additional amount of 1000 for income up to 5 lakh and 5000 for higher income. Have you filed your ITR for this year?',
 cap_mg='Income tax return vaukiyal adhika thuka nalkandi varum. 5 lakh vare 1000 rupayum mukalil 5000 rupayum aanu varunnath. Ningal ITR file cheytho?')

