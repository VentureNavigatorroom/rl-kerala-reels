# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd180', 'manufacturer', 'B', 'office', 'ഉദ്യമിൽ നിർമ്മാണ യൂണിറ്റ്\nരജിസ്റ്റർ ചെയ്തോ?', [('A', 'wide', 'രാഹുലേ, ഉദ്യമിൽ നിർമ്മാണ യൂണിറ്റ് രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'നേഹ, ഇതിന് എന്തെങ്കിലും പുതുക്കൽ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഇല്ല, ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല.'), ('V', 'wide', 'എന്നാൽ വിവരങ്ങൾ എപ്പോഴും കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം.')],
 'പുതുക്കൽ ആവശ്യമില്ല,\nവിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യുക.', topics.CTAS['ud'][1], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല. എന്നാൽ വിവരങ്ങൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം. ഇത് സംബന്ധിച്ച് നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Udyam registration does not require renewal, but details must be kept updated. Comment your doubts below.',
 cap_mg='Udyam registration-nu renewal venda. Ennal vivarangal update cheyyanam. Sambandhicha samshyangal comment cheyyoo.')

duo('yd181', 'service_unit', 'B', 'library', 'സർവീസ് യൂണിറ്റിന് ബയർ\nപണം വൈകിപ്പിച്ചാൽ?', [('A', 'wide', 'അനൂപേ, സർവീസ് യൂണിറ്റിന് ബയർ പണം നൽകാൻ വൈകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിന് എന്തെങ്കിലും നിയമപരമായ പരിരക്ഷയുണ്ടോ?'), ('A', 'A', 'പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകണമെന്നാണ് നിയമം.'), ('V', 'wide', 'വൈകിയാൽ റിസർവ് ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി പലിശ നൽകണം.')],
 'പണം വൈകിയാൽ പലിശ,\nഎംഎസ്എംഇ സമാധാനിൽ പരാതി നൽകാം.', topics.CTAS['ud'][0], theme='crm',
 cap_ml='സർവീസ് യൂണിറ്റുകൾക്ക് ബയർ പണം വൈകിച്ചാൽ റിസർവ് ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി പലിശ നൽകേണ്ടി വരും. ഈ നിയമം അറിഞ്ഞിരിക്കുക.',
 cap_en='Service units can claim compound interest at three times the RBI bank rate if buyers delay payment. Know the rules.',
 cap_mg='Service unit-nupanam vayikichal RBI rate-nte moonnirati pilsa labhikkum. ee niyamam arinjirikkanam.')

duo('yd182', 'trader_ud', 'B', 'rooftop', 'വ്യാപാരികൾക്ക് ഉദ്യം\nരജിസ്ട്രേഷൻ കിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാൻ സാധിക്കുമോ?'), ('V', 'V', 'ആര്യേ, റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് രജിസ്ട്രേഷൻ ലഭിക്കും.'), ('A', 'A', 'എന്നാൽ ഇത് പ്രയോരിറ്റി സെക്ടർ ലെന്നിംഗിന് മാത്രമാണ്.'), ('V', 'wide', 'വ്യാപാരികൾക്ക് നാൽപ്പത്തിയഞ്ച് ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം കിട്ടില്ല.')],
 'വ്യാപാരികളുടെ ഉദ്യത്തിന്\nപേയ്മെന്റ് സംരക്ഷണം ഇല്ല.', topics.CTAS['ud'][1], theme='faq',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ വഴി പ്രയോരിറ്റി സെക്ടർ ലെന്നിംഗ് ലഭിക്കും. എന്നാൽ നാൽപ്പത്തിയഞ്ച് ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം ഇതിൽ ലഭ്യമല്ല.',
 cap_en='Traders can get Udyam registration for priority sector lending, but 45-day payment protection does not apply to them.',
 cap_mg='Vyaparikalukku Udyam registration vazhi priority sector lending kittum. Ennal 45 divasathe payment samrakshanam kittilla.')

duo('yd183', 'loan_seeker', 'A', 'hospital', 'ലോൺ ചോദിക്കുമ്പോൾ\nഉദ്യം നമ്പർ ചോദിക്കുന്നുണ്ടോ?', [('A', 'wide', 'ജോസഫേ, ബാങ്കിൽ ലോണിനായി അപേക്ഷിക്കുമ്പോൾ ഉദ്യം ചോദിക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എന്തിനാണ് ബാങ്ക് ആവശ്യപ്പെടുന്നത്?'), ('A', 'A', 'ആധാർ നമ്പറും പാനും അടിസ്ഥാനമാക്കിയാണ് ഇത് എടുക്കുന്നത്.'), ('V', 'wide', 'കൊളാറ്ററൽ ഇല്ലാത്ത ലോണുകൾക്ക് ഇത് വളരെ പ്രധാനമാണ്.')],
 'ഉദ്യം നമ്പർ ഉണ്ടെങ്കിൽ\nബാങ്ക് ലോണുകൾ എളുപ്പമാകും.', topics.CTAS['ud'][0], theme='new',
 cap_ml='ബാങ്കുകളിൽ നിന്ന് കൊളാറ്ററൽ ഇല്ലാത്ത ലോണുകൾക്ക് അപേക്ഷിക്കുമ്പോൾ ഉദ്യം രജിസ്ട്രേഷൻ സഹായകരമാകും.',
 cap_en='Udyam registration helps when applying for collateral-free bank loans and priority sector lending.',
 cap_mg='Bank-il ninnu collateral-free loan apekshikkumbol Udyam registration sahayakaramakum.')

desk('yk014', 'trader_ud', 'A', 'വ്യാപാരികൾക്ക് ഉദ്യം\nസംരക്ഷണം തരുമോ?', [('W', 'wide', 'സത്യം പറ, കടയ്ക്ക് ഉദ്യം എടുത്താൽ 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അനു മനസ്സിലാക്കിയതുപോലെ വ്യാപാരികൾക്ക് മറ്റൊരു നിയമമാണ്.'), ('W', 'close', 'വ്യാപാരികൾക്ക് ഇതിൽ എന്താണ് വ്യത്യാസം?'), ('K', 'panel:shop', 'ചില്ലറ, മൊത്ത വ്യാപാര സ്ഥാപനങ്ങൾക്കും ഉദ്യം എടുക്കാം.'), ('K', 'panel:bank', 'എന്നാൽ അത് മുൻഗണനാ മേഖലയിലെ വായ്പകൾക്ക് മാത്രമാണ്.'), ('W', 'think:cross', 'അപ്പോൾ 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം കിട്ടില്ലേ?'), ('K', 'wide', 'ഇല്ല, വ്യാപാരികൾക്ക് ഈ നിയമപരമായ സംരക്ഷണം ബാധകമല്ല.'), ('K', 'panel:search', 'അത് നിർമ്മാണ, സേവന യൂണിറ്റുകൾക്ക് മാത്രമുള്ളതാണ്.'), ('W', 'gag:shake', 'ഇത് എനിക്ക് അറിയാതെ പോയല്ലോ!'), ('K', 'react:smile', 'വ്യക്തിപരമായ കാര്യങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.'), ('W', 'wide', 'തീർച്ചയായും, ഇനി ശ്രദ്ധിക്കാം.')],
 'വ്യാപാരികൾക്ക് ഉദ്യം കിട്ടും,\n45 ദിവസ സംരക്ഷണമില്ല.', topics.CTAS['ud'][0], example='അനു', theme='faq', opener='shop',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ വഴി മുൻഗണനാ വായ്പകൾ ലഭിക്കുമെങ്കിലും 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം ബാധകമല്ല. ഉദ്യമ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Traders can get Udyam registration for priority loans, but 45-day payment protection does not apply to them. Comment ഉദ്യമ.',
 cap_mg='Traders, Udyam registration, priority loans, payment protection, ഉദ്യമ')

