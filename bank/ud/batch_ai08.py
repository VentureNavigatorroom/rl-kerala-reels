# ud: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd088', 'supplier_unpaid', 'A', 'metro', '45 ദിവസം കഴിഞ്ഞിട്ടും\nബയർ പണം തന്നില്ലേ?', [('A', 'wide', 'കിരണേ, ഉദ്യം ഉള്ള സപ്ലയർക്ക് ബയർ പണം തരാൻ വൈകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, നിയമപ്രകാരം 45 ദിവസത്തിനകം പണം നൽകേണ്ടതുണ്ട്.'), ('A', 'A', 'വൈകിയാൽ ബാങ്ക് പലിശയുടെ മൂന്നിരട്ടി പലിശ നൽകണം.'), ('V', 'wide', 'MSME സമാധാൻ പോർട്ടൽ വഴി പരാതി നൽകാം.')],
 'വൈകുന്ന പണത്തിന്\nനിയമപരമായ പലിശ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനുള്ള മൈക്രോ, സ്മോൾ സ്ഥാപനങ്ങൾ നൽകുന്ന ഉൽപ്പന്നങ്ങൾക്ക് 45 ദിവസത്തിനകം പണം ലഭിക്കണം. വൈകിയാൽ MSME സമാധാൻ വഴി പരാതിപ്പെടാം. നിങ്ങളുടെ പണം ലഭിക്കാൻ വൈകാറുണ്ടോ?',
 cap_en='Micro and small enterprises with Udyam registration must be paid within 45 days by buyers. Delayed payments invite heavy compound interest. Are your client payments getting delayed?',
 cap_mg='Udyam registration-ulla micro, small sthapanangal nalkunna products-nu 45 divasathinakam panam labhikkanam. Vaikiyal MSME Samadhaan vazhi parathi petam. Ningalute panam labhikkan vaikaarundo?')

duo('yd089', 'manufacturer', 'B', 'home', 'ബിസിനസ് ലിമിറ്റ് മാറിയത്\nനിങ്ങൾ അറിഞ്ഞോ?', [('A', 'wide', 'അരുണേ, MSME പരിധി മാറിയ വിവരം مളയാളികൾ അറിഞ്ഞോ?'), ('V', 'V', 'സ്നേഹേ, ഇન્വെസ്റ്റ്മെന്റും ടേൺഓവറും ഒരുപോലെ നോക്കണം.'), ('A', 'A', 'രണ്ട് കോടിയര വരെ മുടക്കും പത്ത് കോടി ടേൺഓവറും മൈക്രോയാണ്.'), ('V', 'wide', 'പരിധി കടന്നാൽ അടുത്ത കാറ്റഗറിയിലേക്ക് മാറും.')],
 'ബിസിനസ് കാറ്റഗറി\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['ud'][1], theme='new',
 cap_ml='MSME ക്ലാസിഫിക്കേഷൻ നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കാം. ഇമ്പോർട്ട് ലെവലും ടേൺഓവറും അനുസരിച്ചാണ് മൈക്രോ, സ്മോൾ, മീഡിയം എന്ന് തിരിക്കുന്നത്. നിങ്ങളുടെ കാറ്റഗറി ഏതാണെന്ന് അറിയാമോ?',
 cap_en='Learn the official MSME classification limits for investment and turnover. Crossing either limit moves your unit to the next category. Do you know your business category?',
 cap_mg='MSME classification niyamangal krithyamayi manassilakkam. Investment-um turnover-um anusarichanu Micro, Small, Medium enn thirikunnath. Ningalute category ethathann ariyaamo?')

duo('yd090', 'trader_ud', 'A', 'beach', 'കടക്കാർക്ക് ഉദ്യം\nഎടുത്താൽ ആനുകൂല്യമുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ ലഭിക്കുമോ?'), ('V', 'V', 'ദിവ്യേ, വ്യാപാരികൾക്കും ഇപ്പോൾ ഉദ്യമിൽ രജിസ്റ്റർ ചെയ്യാം.'), ('A', 'A', 'പക്ഷേ മുൻഗണനാ വായ്പകൾ ലഭിക്കാൻ മാത്രമേ ഇത് സഹായിക്കൂ.'), ('V', 'wide', '45 ദിവസത്തെ പെയ്മെന്റ് പരിരക്ഷ വ്യാപാരികൾക്കില്ല.')],
 'വ്യാപാരികൾക്ക് ലഭിക്കും\nലോൺ മുൻഗണന മാത്രം', topics.CTAS['ud'][0], theme='faq',
 cap_ml='റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഉദ്യമിൽ രജിസ്റ്റർ ചെയ്യാൻ സാധിക്കും. എന്നാൽ ഇത് ബാങ്ക് വായ്പകൾക്കുള്ള പ്രയോരിറ്റി സെക്ടർ പദവിക്ക് മാത്രമാണ്. കട നടത്തുന്ന കൂട്ടുകാർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Retail and wholesale traders can register on Udyam for priority sector lending benefits. However, payment protection rights do not apply to them. Send this to a friend who runs a shop.',
 cap_mg='Retail, wholesale vyaparikalkku Udyam-il register cheyyaam. Ennal ithu bank loan-kalulla priority sector labhathinu mathramanu. Kada nadathunna koottukaarkk ithu send cheyyoo.')

duo('yd091', 'service_unit', 'A', 'rooftop', 'ഉദ്യം രജിസ്ട്രേഷൻ\nവർഷവും പുതുക്കേണ്ടതുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ഉദ്യം സർട്ടിഫിക്കറ്റ് എല്ലാ വർഷവും പുതുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഒരിക്കൽ എടുത്താൽ വീണ്ടും പുതുക്കേണ്ട ആവശ്യമില്ല.'), ('A', 'A', 'പക്ഷേ ടേൺഓവറിലെ മാറ്റങ്ങൾ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'സൗജന്യമായ ഈ രജിസ്ട്രേഷന് കാലാവധിയില്ല.')],
 'ഒരിക്കൽ എടുത്താൽ മതി\nരജിസ്ട്രേഷൻ ആജീവനാന്തം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് റീന്യൂവൽ ആവശ്യമില്ല. എന്നാൽ സ്ഥാപനത്തിലെ മാറ്റങ്ങൾ പോർട്ടലിൽ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ സർട്ടിഫിക്കറ്റിലെ വിവരങ്ങൾ കൃത്യമാണോ?',
 cap_en='Udyam registration requires no renewal and stays valid permanently. However, details should be updated when business scale changes. Are your Udyam portal details up to date?',
 cap_mg='Udyam registration-u renewal aavasyamilla. Ennal sthapanathile maattangal portal-il krithyamayi update cheyyendathund. Ningalute certificate-ile vivarangal krithyamaano?')

duo('yd092', 'loan_seeker', 'A', 'library', 'PMEGP ലോൺ അപേക്ഷ\nഇപ്പോൾ സാധിക്കുമോ?', [('A', 'wide', 'അനൂപേ, PMEGP വായ്പയ്ക്ക് ഇപ്പോൾ പുതിയ അപേക്ഷ നൽകാൻ കഴിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, പദ്ധതിയുടെ പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ നിർത്തിവെച്ചു.'), ('A', 'A', 'നിലവിൽ സമർപ്പിച്ച അപേക്ഷകളുടെ നടപടികൾ തുടരും.'), ('V', 'wide', 'പകരം മുദ്ര അല്ലെങ്കിൽ CGTMSE വായ്പകൾ നോക്കാം.')],
 'നിങ്ങൾക്ക് ഇതിൽ എന്ത്\nസംശയമാണ്? കമന്റ് ചെയ്യൂ', topics.CTAS['ud'][0], theme='faq',
 cap_ml='PMEGP സ്കീമിലെ പുതിയ അപേക്ഷകൾ നിലവിൽ താത്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്. പ്രൊജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കി മറ്റ് ലോണുകൾക്ക് ശ്രമിക്കാവുന്നതാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Fresh applications for PMEGP are currently paused on the portal until revised guidelines are released. Existing applications will proceed. What questions do you have on this? Comment below!',
 cap_mg='PMEGP scheme-ile puthiya apekshakal nilavil thaathkaalikamayi nirthivechiriukkayanu. Project report thayaarakki matte loan-kalkku sramikkaavunnathanu. Ningalkku ithil enth samshayamaanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('yt093', 'trader_ud', 'B', 'gym', 'ഉദ്യം എപ്പോൾ എടുക്കണം\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ഉദ്യം എടുക്കുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'റിയാ, ആധാർ നമ്പറും പാൻ കാർഡും കൃത്യമായി നൽകണം.'), ('A', 'A', 'ജിഎസ്ടി ഉണ്ടെങ്കിൽ ആ വിവരങ്ങളും ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ്സ് സുരക്ഷിതമായി മുന്നോട്ട് കൊണ്ടുപോകാം.')],
 'കൃത്യമായ വിവരങ്ങൾ നൽകി\nരജിസ്ട്രേഷൻ പൂർത്തിയാക്കൂ', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ സമയത്ത് ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ ഇതാ. വിവരങ്ങൾ തെറ്റില്ലാതെ നൽകുന്നത് ഭാവിയിലെ ആനുകൂല്യങ്ങൾക്ക് സഹായിക്കും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Here are the important details to remember while registering on Udyam. Accurate information helps you avail government benefits easily. What are your doubts regarding MSME?',
 cap_mg='Udyam registration samayathu sraddhikkenda pradhana karyangal ithaa. Vivarangal thettillathe nalkunnath bhaaviyile aanukoolyangalkku sahayikkum. Ningalute samsayangal comment cheyyoo.')
