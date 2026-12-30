# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd229', 'small_trader_acc', 'B', 'home', '3 വർഷമായി പോർട്ടൽ\nതുറക്കാൻ കഴിയുന്നില്ലേ?', [('A', 'wide', 'അരുണേ, പഴയ റിട്ടേണുകൾ ഒന്നും ഫയൽ ചെയ്തിരുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ഇപ്പോൾ പോർട്ടൽ തുറക്കാൻ നോക്കിയപ്പോൾ ബ്ലോക്ക് ആയിരിക്കുന്നു.'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ വഴി റിട്ടേൺ നൽകാൻ സാധിക്കില്ല.'), ('V', 'wide', 'കാലാവധി കഴിഞ്ഞാൽ പിന്നീട് വലിയ ബുദ്ധിമുട്ടാകും.')],
 'കാലാവധി കഴിഞ്ഞാൽ\nപോർട്ടൽ ബ്ലോക്ക് ആകും', topics.CTAS['acc'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ വഴി പഴയ റിട്ടേണുകൾ ഫയൽ ചെയ്യാൻ സാധിക്കില്ല. സമയബന്ധിതമായി അക്കൗണ്ടുകൾ ശരിയാക്കുക.',
 cap_en='Three years past due, the GST portal blocks old returns. Keep your filings up to date.',
 cap_mg='Moonu varsham kazhinjal GST portal vazhi pazhaya returns file cheyyan sadikkilla. Samayabandhitamayi accounts shariyakkuka.')

duo('acd231', 'freelancer_itr', 'B', 'rooftop', 'ഫ്രീലാൻസ് വരുമാനത്തിന്\nഐ.ടി.ആർ നൽകുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ശ്യാമേ, ലഭിച്ച വരുമാനത്തിന് അനുസരിച്ച് ടാക്സ് കണക്കാക്കണം.'), ('V', 'V', 'ആര്യേ, വൈകി നൽകിയാൽ പിഴ വരുമോ?'), ('A', 'A', 'വരുമാന പരിധി അനുസരിച്ച് ലേറ്റ് ഫീ ബാധകമാണ്.'), ('V', 'wide', 'കൃത്യസമയത്ത് റിട്ടേൺ നൽകി പിഴ ഒഴിവാക്കുക.')],
 'വൈകി നൽകിയാൽ\nപിഴ വരാം', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസ് വരുമാനത്തിന് ഐ.ടി.ആർ ഫയൽ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? വൈകിയാൽ വരുന്ന പിഴകളെക്കുറിച്ചറിയാം.',
 cap_en='Things to know while filing ITR for freelance income and avoiding late fees.',
 cap_mg='Freelance varumanathinu ITR file cheyyumbol arinjirikkendatha karyangal enthennu? Vaikiyal varunna pizhakalukkurichariyam.')

duo('acd234', 'new_company_acc', 'B', 'office', 'ബിസിനസ് അക്കൗണ്ടുകൾ\nകൃത്യമായി സൂക്ഷിക്കാൻ\nഈ വഴി നോക്കൂ', [('A', 'wide', 'രാഹുലേ, എല്ലാ വരവും ചെലവും കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('V', 'V', 'നേഹ, ചെറിയ ബില്ലുകൾ പോലും മാറ്റിവെക്കരുത്.'), ('A', 'A', 'ഓരോ രേഖയും കൃത്യമായി സൂക്ഷിച്ചാൽ ഓഡിറ്റ് എളുപ്പമാകും.'), ('V', 'wide', 'രേഖകൾ സൂക്ഷിക്കുന്നത് ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കും.')],
 'അക്കൗണ്ടുകൾ സൂക്ഷിക്കാൻ ഇത്\nഅയച്ചു കൊടുക്കൂ കൂടെയുള്ള\nസുഹൃത്തിന്', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസ് അക്കൗണ്ടുകൾ കൃത്യമായി സൂക്ഷിക്കേണ്ടതിന്റെ പ്രാധാന്യത്തെക്കുറിച്ചറിയാം. ഇത് പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn the importance of maintaining business accounts properly. Send this reel to your friend who is starting a business.',
 cap_mg='Business accounts krithyamaya sookshikkendathinte pradhanyathe kurichariyam. Ithu puthiyayi business thudangunna ningalude suhruthinu ayachu kodukkoo.')
