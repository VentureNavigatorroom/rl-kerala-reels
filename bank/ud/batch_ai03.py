# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd066', 'service_unit', 'A', 'library', 'സേവന സ്ഥാപനത്തിന് ഉദ്യം മതിയോ?', [('A', 'wide', 'അനൂപേ, സേവനങ്ങൾക്ക് ഉദ്യം എടുക്കാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആധാർ മാത്രം മതിയോ?'), ('A', 'A', 'ഓൺലൈൻ ആയി ചെയ്യാൻ പറ്റും.'), ('V', 'wide', 'പാൻ കാർഡും വേണം.')],
 'ലളിതമാണ് എല്ലാ\nനടപടിക്രമങ്ങളും.', topics.CTAS['ud'][0], theme='faq',
 cap_ml='സേവന മേഖലയിലുള്ള സ്ഥാപനങ്ങൾക്കും ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം. രേഖകൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='Service sector businesses can also get Udyam registration. Do you know what documents are needed?',
 cap_mg='Sevana mekhalayulla sthapanangalkum udyam registration edukam. Rekhakal enthokkeyananu ariyamo?')

duo('yd067', 'trader_ud', 'B', 'rooftop', 'വ്യാപാരികൾക്ക് ഉദ്യം കിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, കടയ്ക്ക് ഉദ്യം എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആര്യേ, ചില്ലറ വ്യാപാരികൾക്ക് കിട്ടുമോ?'), ('A', 'A', 'മുൻഗണനാ വായ്പയ്ക്ക് നടക്കും.'), ('V', 'wide', 'എന്നാൽ പരിധി വ്യത്യാസമുണ്ട്.')],
 'വ്യാപാരികൾക്ക് അറിയേണ്ട\nപ്രധാന കാര്യം.', topics.CTAS['ud'][1], theme='new',
 cap_ml='ചില്ലറ, മൊത്ത വ്യാപാരികൾക്കും ഉദ്യം രജിസ്ട്രേഷൻ ചെയ്യാം. ഇത് എന്തിനാണ് പ്രയോജനപ്പെടുന്നത്?',
 cap_en='Retail and wholesale traders can also get Udyam registration. How is this helpful?',
 cap_mg='Chillara, motha vyaparikalum udyam registration cheyyam. Ithu enthinanu proyojanappadunnathu?')

duo('yd068', 'supplier_unpaid', 'A', 'home', '45 ദിവസം കഴിഞ്ഞും ബില്ല് കിട്ടിയില്ല.', [('A', 'wide', 'അരുണേ, ബയർ പണം തരാൻ വൈകുന്നു.'), ('V', 'V', 'സ്നേഹേ, എവിടെയാണ് പരാതിപ്പെടേണ്ടത്?'), ('A', 'A', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ.'), ('V', 'wide', 'അവിടെ പരാതി രജിസ്റ്റർ ചെയ്യാം.')],
 'നിയമപരമായ വഴി\nതിരഞ്ഞെടുക്കൂ.', topics.CTAS['ud'][1], theme='crm',
 cap_ml='പണം തരാൻ വൈകുന്ന ബയർമാർക്കെതിരെ പോർട്ടലിൽ പരാതി നൽകാം. ഈ നിയമം നിങ്ങൾ അറിഞ്ഞിരുന്നോ?',
 cap_en='You can file a complaint on the portal against buyers delaying payments. Did you know this rule?',
 cap_mg='Panam tharan vaikunna buyermarkethire portalil parathi nalkam. Ee niyamam ningal arinjirunno?')

duo('yd069', 'manufacturer', 'A', 'classroom', 'ടേൺഓവർ കൂടിയാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ആദർശേ, സ്ഥാപനം വലുതായാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നിമ്മീ, പരിധി കഴിഞ്ഞാൽ മാറ്റം വരും.'), ('A', 'A', 'പുതിയ തരംഗത്തിലേക്ക് മാറും.'), ('V', 'wide', 'വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യണം.')],
 'കണക്കുകൾ കൃത്യമായി\n സൂക്ഷിക്കുക.', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ടേൺഓവർ വർദ്ധിക്കുമ്പോൾ ഉദ്യം വിവരങ്ങൾ മാറ്റേണ്ടതുണ്ട്. നിങ്ങളുടെ സ്ഥാപനം ഏത് വിഭാഗത്തിലാണ്?',
 cap_en='Udyam details must be updated when turnover increases. Which category does your business fall into?',
 cap_mg='Turnover vardhikkumbol udyam vivarangal matendatundu. Ningalude sthapanam ethu vibhagathilanu?')

duo('yt070', 'trader_ud', 'B', 'beach', '3 കാര്യം: ഉദ്യം രജിസ്ട്രേഷന്.', [('A', 'wide', 'നിഖിലേ, ആധാർ കാർഡ് നിർബന്ധമാണ്.'), ('V', 'V', 'ദിവ്യേ, പാൻ കാർഡും വേണം.'), ('A', 'A', 'സ്വയം സാക്ഷ്യപ്പെടുത്താം.'), ('V', 'wide', 'സൗജന്യമായി ചെയ്യാം.')],
 'ബിസിനസ് തുടങ്ങാൻ\nആദ്യ പടി.', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഈ വിവരങ്ങൾ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Let's look at how to do Udyam registration. Send this information to your friends.",
 cap_mg='Udyam registration cheyyendathu eppadiyennu nokkam. Ee vivarangal kootukarku ayachu kodukku.')

desk('yk003', 'supplier_unpaid', 'A', 'ബിൽ കൊടുത്തിട്ട് 90 ദിവസം.\nബയർ ഫോൺ എടുക്കുന്നില്ല!', [('W', 'wide', 'സത്യം പറ, ഈ പണം കിട്ടാൻ ഞാൻ ഇനി കോടതി കയറേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ MSME നൽകുന്ന ഈ സംരക്ഷണം നീ ഉപയോഗിക്കണം.'), ('W', 'close', 'പണം ചോദിച്ചാൽ ബിസിനസ് പോകും എന്നാണ് ഞാൻ കരുതിയത്.'), ('K', 'panel:office', 'യൂസഫ് അവൻ നൽകിയ ഉൽപ്പന്നത്തിന് 45 നാളിൽ പണം വാങ്ങി.'), ('K', 'panel:bank', 'അവൻ ഉദ്യം രജിസ്ട്രേഷൻ എടുത്തത് കൊണ്ടാണ് അത് നടന്നത്.'), ('W', 'think:shield', 'ഉദ്യം ഉണ്ടെങ്കിൽ പണം ചോദിക്കാൻ ഇത്ര എളുപ്പമാണോ?'), ('K', 'panel:clock', 'അതെ, 45 ദിവസത്തിൽ കൂടിയാൽ അവർ മൂന്നിരട്ടി പലിശ തരണം.'), ('K', 'panel:notice', 'MSME സമാധാൻ പോർട്ടൽ വഴി പരാതി നൽകാനും സാധിക്കും.'), ('W', 'gag:papers', 'ഇത് അറിയാതെ ഞാൻ വെറുതെ പേടിച്ച് ഇരിക്കുകയായിരുന്നു!'), ('K', 'react:laugh', 'വൈകുന്ന പണം വാങ്ങി എടുക്കാൻ ഈ വഴി നീ ഉപയോഗിക്കൂ.')],
 'കൃത്യസമയത്ത് പണം വാങ്ങാൻ\nഉദ്യം മറക്കാതിരിക്കൂ', topics.CTAS['ud'][1], example='യൂസഫ്', theme='faq', opener='notice',
 cap_ml='നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾക്കോ സേവനങ്ങൾക്കോ ഉള്ള പണം കൃത്യസമയത്ത് ലഭിക്കുന്നില്ലേ? ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള മൈക്രോ സ്മോൾ സ്ഥാപനങ്ങൾക്ക് 45 ദിവസത്തിനുള്ളിൽ പണം ലഭിക്കാൻ നിയമപരമായ അവകാശമുണ്ട്. പണം വൈകിയാൽ ബാങ്ക് റേറ്റിന്റെ മൂന്നിരട്ടി പലിശ ലഭിക്കാനും വ്യവസ്ഥയുണ്ട്. ഇതിനായി നിങ്ങൾ രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Are you facing payment delays from buyers? Udyam registered micro and small units are legally entitled to receive payments within 45 days. Buyers owe 3x RBI bank rate as compound interest for delays. Have you protected your business with Udyam registration?',
 cap_mg='Vaikkiya panam thirike kittan enthu cheyyum? MSME Samadhaan portal vazhi parathi nalkam. Udyam registration undo?')

desk('yk004', 'loan_seeker', 'A', 'ബാങ്ക് ലോൺ ചോദിച്ചപ്പോൾ\nമാനേജർ ഉദ്യം നമ്പർ ചോദിക്കുന്നു!', [('W', 'wide', 'സത്യം പറ, ഉദ്യം ഇല്ലെങ്കിൽ എന്റെ ബിസിനസ് ലോൺ അപേക്ഷ തള്ളിക്കളയുമോ?'), ('K', 'react:mouth', 'ബാങ്കുകൾ ഇപ്പോൾ ആദ്യം ചോദിക്കുന്നത് ഈ നമ്പറാണ്.'), ('W', 'close', 'ആധാർ ഉണ്ടല്ലോ, അത് പോരെ ബിസിനസ് തെളിവായിട്ട്?'), ('K', 'panel:bakery', 'രേഷ്മ അവൾ തുടങ്ങിയ ബേക്കറി യൂണിറ്റിന് ഈ സർട്ടിഫിക്കറ്റ് എടുത്തു.'), ('K', 'panel:growth', 'അവൾക്ക് CGTMSE വഴി സഹായം ലഭിക്കാൻ ഇത് സഹായിച്ചു.'), ('W', 'think:search', 'ഇത് എടുക്കാൻ വലിയ നൂലാമാലകൾ ഉണ്ടോ?'), ('K', 'panel:phone', 'ഇത് ഓൺലൈൻ ആണ്, ആധാർ പാൻ കാർഡുകൾ മാത്രം മതി.'), ('K', 'panel:certificate', 'ഇത് ഒരിക്കൽ എടുത്താൽ പുതുക്കേണ്ടതില്ല.'), ('W', 'gag:shake', 'ഞാൻ കരുതിയത് ഓരോ വർഷവും പുതുക്കണം എന്നാണ്!'), ('K', 'wide', 'ഗവൺമെന്റ് ടെൻഡറുകളിൽ മുൻഗണന ലഭിക്കാനും ഇത് സഹായിക്കും.'), ('W', 'close', 'എങ്കിൽ വൈകിക്കണ്ട, ഇന്ന് തന്നെ ഞാൻ ഇത് ചെയ്യാം.')],
 'ബിസിനസ് ലോൺ എളുപ്പമാക്കാൻ\nഉദ്യം രജിസ്ട്രേഷൻ ചെയ്യൂ', topics.CTAS['ud'][0], example='രേഷ്മ', theme='new', opener='bank',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും ഗവൺമെന്റ് ടെൻഡറുകൾക്കും ഉദ്യം രജിസ്ട്രേഷൻ ഇപ്പോൾ നിർബന്ധമാണ്. ആധാർ ഉപയോഗിച്ച് സ്വയം സാക്ഷ്യപ്പെടുത്തി ബിസിനസ് വിവരങ്ങൾ നൽകി ഇത് എടുക്കാം. ഈ രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ കൊളാറ്ററൽ സെക്യൂരിറ്റി ഇല്ലാതെ ലോൺ ലഭിക്കുന്ന CGTMSE പോലുള്ള പദ്ധതികൾക്ക് അർഹതയുണ്ടാകും. നിങ്ങൾ ഇത് എടുത്തിട്ടുണ്ടോ?',
 cap_en='Udyam registration is essential for priority sector lending and government tenders. It is an Aadhaar-based self-declaration process for MSMEs. This registration helps in accessing collateral-free loans under schemes like CGTMSE. Is your business registered on the Udyam portal?',
 cap_mg='Business loan kittan udyam nirbandhamano? Aadhaar upayogichu online ayi ithu edukkam. Ningal register cheytho?')

