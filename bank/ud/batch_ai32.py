# ud: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('yd201', 'loan_seeker', 'A', 'office', 'ബാങ്ക് ലോണിന്\nഉദ്യം രജിസ്ട്രേഷൻ\nനിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, ലോണിന് അപേക്ഷിക്കാൻ ചെന്നപ്പോൾ ബാങ്ക് മാനേജർ ആദ്യം ചോദിച്ചത് ഉദ്യം നമ്പർ ആണ്.'), ('V', 'V', 'നേഹ, എന്റെ കയ്യിൽ ട്രേഡ് ലൈസൻസ് ഉണ്ടല്ലോ, ഇത് എന്തിനാണ്?'), ('A', 'A', 'ബാങ്കുകൾക്ക് പ്രയോറിറ്റി സെക്ടർ ലോണുകൾ നൽകാൻ ഉദ്യം രജിസ്ട്രേഷൻ ഇപ്പോൾ നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ബാങ്ക് ലോണിന്\nഉദ്യം നിർബന്ധമാണ്', topics.CTAS['ud'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ ഉദ്യം നമ്പർ ചോദിക്കുന്നുണ്ടോ? പ്രയോറിറ്റി സെക്ടർ ലെൻഡിംഗിന് ഇത് അത്യാവശ്യമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Is the bank asking for an Udyam number for your loan? It is essential for priority sector lending. What are your doubts regarding this? Comment below, we will make reels for good questions.',
 cap_mg='Bank loaninu apekshikkumpol Udyam number chodikkunnundo? Priority sector lendinginu ithu athyavashyamannu. Ningalkku ithil enthu samshayamannu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('yd202', 'supplier_unpaid', 'A', 'beach', 'ബയർ പണം തരാൻ\nവൈകിച്ചാൽ\nപലിശ കിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, സാധനം കൊടുത്തിട്ട് മാസങ്ങളായി, ബയർ പണം തരാതെ ഓരോ കാരണങ്ങൾ പറയുകയാണ്.'), ('V', 'V', 'ദിവ്യേ, ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള യൂണിറ്റാണോ നിങ്ങളുടെ ബിസിനസ്?'), ('A', 'A', 'എങ്കിൽ വൈകുന്ന ഓരോ ദിവസത്തിനും ബാങ്ക് റേറ്റിന്റെ മൂന്നിരട്ടി പലിശ ബയർ നൽകണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വൈകുന്ന പണത്തിന്\nപലിശ വാങ്ങാം', topics.CTAS['ud'][0], theme='new',
 cap_ml='ബയർമാർ പണം തരാൻ വൈകിക്കുന്നുണ്ടോ? ഉദ്യം ഉള്ള മൈക്രോ സ്മോൾ യൂണിറ്റുകൾക്ക് നിയമപരമായ സംരക്ഷണമുണ്ട്. നിങ്ങളുടെ അനുഭവം കമന്റ് ചെയ്യൂ.',
 cap_en='Are buyers delaying your payments? Micro and small units with Udyam have legal protection. Comment your experience.',
 cap_mg='Buyer panam tharan vaikikkunnundo? Udyam ulla micro small unitukalkku niyamaparamaya samrakshanamundu. Ningalude anubhavam comment cheyyoo.')

duo('yd203', 'manufacturer', 'B', 'metro', 'ബിൽ തുക\n45 ദിവസത്തിനുള്ളിൽ\nകിട്ടുന്നില്ലേ?', [('A', 'wide', 'കിരണേ, മാനുഫാക്ചറിംഗ് യൂണിറ്റിലെ പണം മൊത്തം മാർക്കറ്റിൽ കുടുങ്ങിക്കിടക്കുകയാണ്, ശമ്പളം കൊടുക്കാൻ പോലുമില്ല.'), ('V', 'V', 'അഞ്ജലീ, ബയറുമായി സംസാരിച്ചപ്പോൾ എന്ത് പറഞ്ഞു?'), ('A', 'A', 'ഉദ്യം ഉണ്ടെങ്കിൽ 45 ദിവസത്തിനുള്ളിൽ പണം തന്നില്ലെങ്കിൽ ബയർക്ക് ടാക്സ് ആനുകൂല്യം നഷ്ടമാകും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 '45 ദിവസത്തെ\nപേയ്മെന്റ് സംരക്ഷണം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ പണം മാർക്കറ്റിൽ കുടുങ്ങിക്കിടക്കുകയാണോ? സെക്ഷൻ 43B(h) പ്രകാരം കൃത്യസമയത്ത് പണം ലഭിക്കാൻ വഴിയുണ്ട്. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is your money stuck in the market? There is a way to get paid on time under Section 43B(h). Send this to a friend who wants to start a business.',
 cap_mg='Ningalude panam marketil kudungikkidakkukayano? Section 43B(h) prakaram krithyasamayathu panam labhikkan vazhiyundu. Business thudangan agrahikkunna suhruthinu ithu ayachu kodukkoo.')

duo('yd204', 'trader_ud', 'B', 'library', 'കടകൾക്ക്\nഉദ്യം എടുത്താൽ\nഎന്ത് ഗുണം?', [('A', 'wide', 'അനൂപേ, ഞാൻ ഒരു തുണിക്കട നടത്തുകയാണ്, എനിക്കും ഈ ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, തീർച്ചയായും, റീട്ടെയിൽ ഹോൾസെയിൽ വ്യാപാരികൾക്കും ഇത് എടുക്കാം.'), ('A', 'A', 'പക്ഷേ ലോൺ ആവശ്യങ്ങൾക്കല്ലാതെ പണം തിരിച്ചുപിടിക്കാനുള്ള 45 ദിവസത്തെ സംരക്ഷണം വ്യാപാരികൾക്കില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വ്യാപാരികൾക്കും\nഉദ്യം എടുക്കാം', topics.CTAS['ud'][0], theme='faq',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് എന്തൊക്കെ ഗുണങ്ങളുണ്ടെന്ന് അറിയാമോ? പ്രധാനമായും ബാങ്ക് ലോണുകൾക്ക് ഇത് സഹായിക്കും. കട നടത്തുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the benefits of Udyam registration for traders? It mainly helps with bank loans. Send this to those running a shop.',
 cap_mg='Vyaparaikalkku Udyam registration kondu enthokke gunangalundennu ariyamoo? Pradhanamayum bank loanukalkku ithu sahayikkum. Kada nadathunnavarkku ithu ayachu kodukkoo.')

duo('yd205', 'service_unit', 'B', 'rooftop', 'ഉദ്യം ലിമിറ്റ്\n2025 ഏപ്രിലിൽ\nമാറുന്നുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ ബിസിനസ് ഇപ്പോൾ മൈക്രോ യൂണിറ്റിലാണ്, അടുത്ത വർഷം ഇത് മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഉണ്ട്, 2025 ഏപ്രിൽ മുതൽ പുതിയ ലിമിറ്റുകൾ നിലവിൽ വരും.'), ('A', 'A', 'ഇൻവെസ്റ്റ്മെന്റും ടേൺഓവറും ഒരുമിച്ച് കണക്കാക്കിയാണ് ഇനി മൈക്രോ, സ്മോൾ യൂണിറ്റുകളെ തീരുമാനിക്കുന്നത്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'പുതിയ ലിമിറ്റുകൾ\nശ്രദ്ധിക്കുക', topics.CTAS['ud'][1], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് മൈക്രോ ആണോ സ്മോൾ ആണോ? 2025 ഏപ്രിൽ മുതൽ വരുന്ന പുതിയ മാറ്റങ്ങൾ ശ്രദ്ധിക്കണം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Is your business micro or small? Pay attention to the new changes coming from April 2025. Message us to know more.',
 cap_mg='Ningalude business micro aano small aano? 2025 April muthal varunna puthiya mathangal shraddhikkanam. Kooduthal ariyan message cheyyoo.')

duo('yd206', 'loan_seeker', 'A', 'home', 'PMEGP ലോൺ\nഇപ്പോൾ കിട്ടില്ലേ?', [('A', 'wide', 'അരുണേ, പുതിയ യൂണിറ്റ് തുടങ്ങാൻ PMEGP ലോണിന് അപേക്ഷിക്കാൻ നോക്കിയിട്ട് പോർട്ടൽ കിട്ടുന്നില്ലല്ലോ.'), ('V', 'V', 'സ്നേഹേ, സ്കീം നിർത്തിയതല്ല, പുതിയ ഗൈഡ്ലൈൻസ് വരുന്നത് വരെ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്.'), ('A', 'A', 'പകരം ബാങ്കുമായി സംസാരിച്ച് മുദ്ര അല്ലെങ്കിൽ CGTMSE വഴി ലോണിന് ശ്രമിക്കാവുന്നതാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'മറ്റ് ലോണുകൾ\nശ്രമിക്കാവുന്നതാണ്', topics.CTAS['ud'][0], theme='new',
 cap_ml='PMEGP ലോൺ അപേക്ഷകൾ ഇപ്പോൾ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്. പകരം മുദ്ര ലോണുകളെക്കുറിച്ച് ബാങ്കിനോട് ചോദിക്കാവുന്നതാണ്. നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസികൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='PMEGP loan applications are currently paused. You can ask the bank about Mudra loans instead. Send this to expats planning to start a business back home.',
 cap_mg='PMEGP loan apekshakal ippol thalkkalikamayittu nirthivechirikkukayannu. Pakaram Mudra loanukale kurichu bankinodu chodikkavunnathannu. Nattil business thudangan agrahikkunna pravasikalkku ithu ayachu kodukkoo.')

duo('yt207', 'manufacturer', 'B', 'classroom', '3 കാര്യം:\nഉദ്യം പേയ്മെന്റ്\nസുരക്ഷിതമാക്കാൻ', [('A', 'wide', 'ആദർശേ, മാനുഫാക്ചറിംഗ് യൂണിറ്റുകൾ പണം കൃത്യമായി കിട്ടാൻ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യം നിങ്ങളുടെ എല്ലാ ബില്ലുകളിലും ഉദ്യം നമ്പർ കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('A', 'A', 'പണം തരാൻ 45 ദിവസം കഴിഞ്ഞാൽ എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ വഴി പരാതി നൽകാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ബില്ലിൽ ഉദ്യം\nനമ്പർ ചേർക്കുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='നിങ്ങളുടെ മാനുഫാക്ചറിംഗ് ബിസിനസ്സിലെ പണം സുരക്ഷിതമാക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഉദ്യം രജിസ്ട്രേഷൻ ഇതിൽ പ്രധാനമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Follow these 3 things to secure payments in your manufacturing business. Udyam registration is key. What are your doubts regarding this? Comment below.',
 cap_mg='Ningalude manufacturing businessile panam surakshithamakkan ee 3 karyangal shraddhikkoo. Udyam registration ithil pradhanannu. Ningalkku ithil enthu samshayamannu? Comment cheyyoo.')

desk('yk017', 'supplier_unpaid', 'A', 'കസ്റ്റമർ ബില്ല്\nതരാതെ വൈകിയോ?', [('W', 'wide', 'കസ്റ്റമർ ബില്ല് തരാതെ ഇങ്ങനെ വൈകിച്ചാൽ എന്റെ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നിന്റെ ഉദ്യം രജിസ്ട്രേഷൻ നീ കൃത്യമായി ഉപയോഗിക്കണം.'), ('W', 'close', 'ഉദ്യം ഉണ്ടെങ്കിൽ 45 ദിവസത്തിനുള്ളിൽ പണം കിട്ടുമെന്ന് ഉറപ്പാണോ?'), ('K', 'panel:docs', 'ഷമീർ തന്റെ ഉൽപ്പന്നങ്ങൾ വിറ്റപ്പോൾ കൃത്യമായി ഉദ്യം വിവരങ്ങൾ നൽകി.'), ('K', 'panel:approved', 'നിയമപ്രകാരം അവൻ നൽകിയ സാധനങ്ങൾക്ക് 45 ദിവസത്തിനകം പണം നൽകണം.'), ('W', 'think:clock', 'അപ്പോൾ സമയത്തിന് പണം തന്നില്ലെങ്കിൽ എനിക്ക് പലിശ കിട്ടുമോ?'), ('K', 'panel:notice', 'വൈകിയാൽ RBI ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി പലിശ ബയർ നൽകേണ്ടി വരും.'), ('K', 'panel:shield', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ വഴി പരാതി നൽകാനും ഷമീറിന് സാധിക്കും.'), ('W', 'gag:shake', 'ഇത്രയും കാലം ഇത് അറിയാതെ ഞാൻ പണത്തിനായി വിഷമിച്ചല്ലോ!'), ('K', 'react:laugh', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്, വിളിക്കൂ!')],
 'ബില്ല് വൈകിയാൽ\nഉദ്യം സംരക്ഷണം!', topics.CTAS['ud'][1], example='ഷമീർ', theme='faq', opener='rejected',
 cap_ml='മാനുഫാക്ചറിംഗ്, സർവീസ് യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ബയർമാർ 45 ദിവസത്തിനകം പണം നൽകണം. വൈകുന്ന തുകയ്ക്ക് കോമ്പൗണ്ട് പലിശ ലഭിക്കാൻ നിയമപരമായ വകുപ്പുണ്ട്. നിങ്ങളുടെ ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഉദ്യം രജിസ്ട്രേഷൻ എടുത്തോ എന്ന് പരിശോധിക്കൂ.',
 cap_en='Are your buyers delaying payments beyond 45 days? MSME registered manufacturing and service units have legal protection for timely payments under the MSMED Act. Is your business registered on Udyam?',
 cap_mg='നിങ്ങളുടെ ബില്ലുകൾ വൈകുന്നുണ്ടോ? MSME നിയമപ്രകാരം 45 ദിവസത്തിനുള്ളിൽ പേയ്മെന്റ് ലഭിക്കാൻ ഉദ്യം സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ!')
