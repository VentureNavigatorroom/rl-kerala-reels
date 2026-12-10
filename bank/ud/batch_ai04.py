# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd071', 'manufacturer', 'B', 'office', 'പത്ത് കോടി ടേൺഓവർ കടന്നു,\nമൈക്രോ കാറ്റഗറി മാറുമോ?', [('A', 'wide', 'രാഹുലേ, മെഷീൻ ഇൻവെസ്റ്റ്മെന്റ് രണ്ടര കോടിയായി.'), ('V', 'V', 'നേഹ, ടേൺഓവർ ഇപ്പോൾ പത്ത് കോടി.'), ('A', 'A', 'രണ്ട് ലിമിറ്റും ഒരേസമയം നോക്കണം.'), ('V', 'wide', 'ഒന്ന് കൂടിയാൽ കാറ്റഗറി മാറും.')],
 'രണ്ട് ലിമിറ്റും നോക്കൂ,\nകൃത്യമായി അപ്ഡേറ്റ് ചെയ്യൂ.', topics.CTAS['ud'][1], theme='crm',
 cap_ml='മൈക്രോ അല്ലെങ്കിൽ സ്മോൾ കാറ്റഗറി അറിയാൻ നിക്ഷേപവും ടേൺഓവറും നോക്കണം. ഈ ലിമിറ്റുകൾ കൃത്യമായി പാലിക്കുക. നിങ്ങളുടെ ബിസിനസ് കാറ്റഗറി ഏതാണ്?',
 cap_en='Check both investment and turnover limits for MSME classification. Know your category to avoid issues. What is your business category?',
 cap_mg='Micro or small category ariyan investmentum turnoverum nokkanam. Ee limits koodiyal category maarum. Ningalude business category ethaanu?')

duo('yd072', 'trader_ud', 'A', 'library', 'വ്യാപാരികൾക്ക് ഉദ്യം\nകൊടുക്കാൻ തുടങ്ങിയിട്ട്...', [('A', 'wide', 'അനൂപേ, ചില്ലറ വ്യാപാര കടയ്ക്ക് ഉദ്യം കിട്ടുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, മുമ്പ് കിട്ടില്ലായിരുന്നു, ഇപ്പോൾ കിട്ടും.'), ('A', 'A', 'പക്ഷേ പ്രയോറിറ്റി ലോണിന് മാത്രമാണ്.'), ('V', 'wide', 'നാൽപ്പത്തഞ്ച് ദിവസത്തെ പരിരക്ഷ കിട്ടില്ല.')],
 'വ്യാപാരികൾ അറിയുക,\nനിയമം വ്യക്തമാണ്.', topics.CTAS['ud'][1], theme='new',
 cap_ml='ചില്ലറ, മൊത്ത വ്യാപാര സ്ഥാപനങ്ങൾക്ക് ഇപ്പോൾ ഉദ്യം രജിസ്ട്രേഷൻ ലഭിക്കും. എന്നാൽ ഇത് മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ്. ഈ വ്യവസ്ഥ അറിയാമോ?',
 cap_en='Retail and wholesale traders can now get Udyam registration, mainly for priority sector lending. Did you know this rule?',
 cap_mg='Retail, wholesale traders innu Udyam registration kittum. Pakshe ithu priority lendingkku maathramaanu. Ee vyavastha ariyamo?')

duo('yd073', 'loan_seeker', 'B', 'rooftop', 'ബാങ്ക് ലോൺ ചോദിച്ചപ്പോൾ\nഉദ്യം നമ്പർ ചോദിച്ചു!', [('A', 'wide', 'ശ്യാമേ, ബാങ്കിൽ ചെന്നപ്പോൾ ഉദ്യം സർട്ടിഫിക്കറ്റ് ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, ഇതുവരെ ആരും ഇത് ആവശ്യപ്പെട്ടിരുന്നില്ല.'), ('A', 'A', 'കൊലാറ്ററൽ ഇല്ലാത്ത ലോണുകൾക്ക് ഇത് വേണം.'), ('V', 'wide', 'ആധാർ പാൻ വെച്ച് ഉടൻ എടുക്കാം.')],
 'ബാങ്ക് ആവശ്യപ്പെട്ടാൽ,\nഉദ്യം ഉടൻ എടുക്കൂ.', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ബാങ്കുകളിൽ നിന്നും കൊലാറ്ററൽ ഇല്ലാത്ത വായ്പകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ ആവശ്യമാണ്. ഇത് ഓൺലൈനായി എളുപ്പത്തിൽ ചെയ്യാം. നിങ്ങളുടെ കൈവശം ഈ സർട്ടിഫിക്കറ്റ് ഉണ്ടോ?',
 cap_en='Banks ask for Udyam registration for collateral-free loans. You can get it online easily. Do you have this certificate ready?',
 cap_mg='Banksil ninnu collateral illatha loankalukku Udyam registration aavasyamanu. Ithu online aayi edukkuka. Ningalude kayyil ee certificate undo?')

duo('yd074', 'supplier_unpaid', 'A', 'home', 'ബിൽ തുക നൽകാൻ\nനൽകിയിരിക്കുന്ന സമയം എത്ര?', [('A', 'wide', 'അരുണേ, സാധനം കൊടുത്തിട്ട് നാൽപ്പത് ദിവസമായി.'), ('V', 'V', 'സ്നേഹേ, പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'പരമാവധി നാൽപ്പത്തഞ്ച് ദിവസമാണ്.'), ('V', 'wide', 'വൈകിയാൽ വലിയ പലിശ നൽകേണ്ടിവരും.')],
 'സമയപരിധി പാലിക്കുക,\nനിയമം ശ്രദ്ധിക്കുക.', topics.CTAS['ud'][1], theme='faq',
 cap_ml='രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് ബിൽ തുക കൃത്യസമയത്ത് നൽകണം. വൈകിയാൽ ചട്ടപ്രകാരം പലിശ നൽകേണ്ടി വരും. ഇത് ബാധകമായത് അറിയാമോ?',
 cap_en='Registered units must receive payments within the set time limits, or interest applies. Do you track your payment cycles?',
 cap_mg='Register cheytha stapanangalkku bill thuka krithyasamayathu nalkanam. Vangiyavar samayam paalichillel peril varum. Ithariyamo?')

duo('yd075', 'supplier_unpaid', 'A', 'office', 'ബയർ പണം തരാൻ വൈകിയാൽ\nആരെ സമീപിക്കണം?', [('A', 'wide', 'രാഹുലേ, മൂന്ന് മാസം കഴിഞ്ഞു പണം തന്നില്ല.'), ('V', 'V', 'നേഹ, ഇനി എവിടെയാണ് പരാതി നൽകേണ്ടത്?'), ('A', 'A', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ നോക്കൂ.'), ('V', 'wide', 'ഫെസിലിറ്റേഷൻ കൗൺസിലിനെ സമീപിക്കാം.')],
 'പണം വൈകിയാൽ,\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിൽ തുക നൽകാതെ വൈകിയാൽ സമാധാൻ പോർട്ടൽ വഴി പരാതി നൽകാം. ഈ നിയമം അറിയാത്ത സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='If buyers delay payment beyond limits, you can raise a complaint on the Samadhaan portal. Send this to a friend who needs to know this.',
 cap_mg='Bill thuka nalkathe vaikiyaal Samadhaan portal vazhi parathi nalkam. Ee vivaram ariyatha, pudhiya business thudangunna aa frindinu ithu anuppu.')

desk('yk005', 'manufacturer', 'A', 'ഉമ, ബിൽ തുക തരാതെ ബയർ മുങ്ങി!\nഇനി എന്ത് ചെയ്യും?', [('W', 'wide', 'സത്യം പറ, ഉമ പണം തരാത്ത ബയർക്കെതിരെ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അവൾ തന്നെ നിയമം നോക്കണം.'), ('W', 'close', 'നിയമം അറിഞ്ഞിട്ടും കാര്യമില്ലല്ലോ.'), ('K', 'panel:calendar', 'രേഖകൾ പ്രകാരം പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകണം.'), ('K', 'panel:bank', 'അല്ലെങ്കിൽ നാല്പത്തിയഞ്ച് ദിവസം വരെ കൂട്ടാം.'), ('W', 'think:warning', 'വൈകിയാൽ പിന്നെ എന്ത് കിട്ടും?'), ('K', 'panel:shield', 'ആർബിഐ നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടുപലിശ നൽകണം.'), ('K', 'panel:notice', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ പരാതിയും നൽകാം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ഉണ്ടായിരുന്നോ?'), ('K', 'react:laugh', 'ഉദ്യം രജിസ്ട്രേഷനിൽ കൃത്യമായ വിവരങ്ങൾ നൽകുക.'), ('W', 'close', 'ശരി, ഉടൻ നോക്കാം!')],
 'വൈകിയ പണത്തിന്\nകൂട്ടുപലിശ നിയമമുണ്ട്.', topics.CTAS['ud'][0], example='ഉമ', theme='faq', opener='notice',
 cap_ml='ബയർ പണം തരാൻ വൈകിയാൽ ഉദ്യം രജിസ്ട്രേഷൻ വഴി എങ്ങനെ പരിഹാരം കാണാം എന്ന് അറിയാമോ? വിശദമായി കാണൂ.',
 cap_en='Learn how Udyam registration helps manufacturers handle delayed payments legally.',
 cap_mg='ഉദ്യമിൽ എന്തൊക്കെ ചെയ്യാം?')

desk('yk006', 'supplier_unpaid', 'A', 'ജോബി പണം കിട്ടാതെ കഷ്ടപ്പെടുന്നു!\nഇനി എന്ത് ചെയ്യും?', [('W', 'wide', 'സത്യം പറ, ജോബി പുതിയ ഓർഡർ എടുക്കുന്നത് നിർത്തേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അവൻ തന്നെ നിയമം പഠിക്കണം.'), ('W', 'close', 'പണം വൈകിയാൽ ആര് ചോദിക്കും?'), ('K', 'panel:calendar', 'പതിനഞ്ച് ദിവസത്തിനുള്ളിൽ പണം നൽകണമെന്നാണ് നിയമം.'), ('K', 'panel:bank', 'പരമാവധി നാല്പത്തിയഞ്ച് ദിവസം വരെയാകാം.'), ('W', 'think:clock', 'അതിലും വൈകിയാൽ എന്ത് നടക്കും?'), ('K', 'panel:shield', 'ആർബിഐ ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടുപലിശ ഈടാക്കാം.'), ('K', 'panel:notice', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാം.'), ('W', 'gag:shake', 'ഇതുവരെ ഇതെന്തേ അറിഞ്ഞില്ല!'), ('K', 'wide', 'ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ എളുപ്പമാണ്.'), ('W', 'close', 'തീർച്ചയായും ഇത് പരിശോധിക്കാം.')],
 'പണം വൈകിയാൽ\nപലിശ ചോദിക്കാം.', topics.CTAS['ud'][1], example='ജോബി', theme='faq', opener='phone',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് പണം വൈകിയാൽ ലഭിക്കുന്ന നിയമപരമായ പരിഹാരങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Know your rights for timely payments with Udyam registration.',
 cap_mg='പണം വൈകിയാൽ എന്ത് ചെയ്യണം?')

