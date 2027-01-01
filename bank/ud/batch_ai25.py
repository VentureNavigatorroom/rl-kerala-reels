# ud: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd164', 'manufacturer', 'B', 'office', 'കമ്പനിയുടെ\nMSME രജിസ്ട്രേഷൻ\nമാറ്റണോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ഉദ്യം രജിസ്ട്രേഷൻ ഓരോ വർഷവും പുതുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'നേഹ, ഇല്ല, ഉദ്യം രജിസ്ട്രേഷന് കാലാവധി എന്നൊന്നില്ല, ഇത് ഒരിക്കൽ എടുത്താൽ മതി.'), ('A', 'A', 'പക്ഷേ ബിസിനസ്സിലെ മാറ്റങ്ങൾ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യുന്നത് നിർബന്ധമാണ്.'), ('V', 'wide', 'വിവരങ്ങൾ കൃത്യമായി നിലനിർത്തിയാൽ മാത്രം മതി, പുതുക്കേണ്ടതില്ല.')],
 'വിവരങ്ങൾ എപ്പോഴും\nഅപ്ഡേറ്റ് ചെയ്യൂ', topics.CTAS['ud'][1], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഓരോ വർഷവും പുതുക്കേണ്ടതില്ല. എന്നാൽ ബിസിനസ് വിവരങ്ങളിൽ മാറ്റം വന്നാൽ അത് പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം. നിങ്ങളുടെ രജിസ്ട്രേഷൻ കൃത്യമാണോ?',
 cap_en='Udyam registration does not require annual renewal. However, you must keep your business details updated on the portal. Is your registration current?',
 cap_mg='Udyam registration oro varshavum puthukkenda avashyamilla. Ennal business vivarangal update cheyyanam. Ningalude registration krithyamano?')

duo('yd166', 'trader_ud', 'A', 'beach', 'വ്യാപാരികൾക്ക്\nഉദ്യം കൊണ്ട്\nഗുണമുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം എടുത്താൽ പേയ്മെന്റ് സംരക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, ഇല്ല, വ്യാപാരികൾക്ക് 45 ദിവസത്തെ പേയ്മെന്റ് നിയമം ബാധകമല്ല.'), ('A', 'A', 'പക്ഷേ ബാങ്ക് ലോണുകൾ മുൻഗണനാ അടിസ്ഥാനത്തിൽ ലഭിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'wide', 'ലോൺ ആവശ്യങ്ങൾക്കായി മാത്രം വ്യാപാരികൾക്ക് ഉദ്യം ഉപയോഗിക്കാം.')],
 'ലോൺ എടുക്കാൻ\nവ്യാപാരികൾക്കും ഉദ്യം', topics.CTAS['ud'][1], theme='new',
 cap_ml='റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ ലോൺ ലഭിക്കാൻ സഹായിക്കും. എന്നാൽ ഇവർക്ക് 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം ലഭിക്കില്ല. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Retail and wholesale traders can get Udyam for priority sector lending benefits. However, they do not get the 45-day payment protection. What is your doubt? Comment below, we will make a reel for good questions.',
 cap_mg='Vyaparikalkku udyam vazhi loan labhikkan sahayam kittum. Ennal payment protection labhikkilla. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')

duo('yd167', 'loan_seeker', 'B', 'library', 'ഈട് ഇല്ലാതെ\nലോൺ കിട്ടാൻ\nഎന്ത് വേണം?', [('A', 'wide', 'അനൂപേ, മെഷീൻ വാങ്ങാൻ ലോൺ വേണം, പക്ഷേ ഈട് നൽകാൻ ഒന്നുമില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഉദ്യം ഉണ്ടെങ്കിൽ CGTMSE സ്കീം വഴി ഈട് ഇല്ലാതെ ലോൺ നോക്കാവുന്നതാണ്.'), ('A', 'A', 'ബാങ്കുകൾക്ക് സർക്കാർ ഗ്യാരണ്ടി നൽകുന്ന സ്കീം ആണിത്.'), ('V', 'wide', 'ബിസിനസ് പ്ലാൻ കൃത്യമാണെങ്കിൽ ബാങ്കിനെ സമീപിച്ച് നോക്കാം.')],
 'ഈട് ഇല്ലാതെ\nലോൺ നോക്കാം', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള ചെറുകിട ബിസിനസ്സുകൾക്ക് CGTMSE സ്കീം വഴി ഈട് ഇല്ലാതെ ലോൺ ലഭിക്കാൻ അവസരമുണ്ട്. ഇതിനായി ഒരു നല്ല പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കിനെ സമീപിക്കാം. ഈ സ്കീമിനെക്കുറിച്ച് കേട്ടിട്ടുണ്ടോ?',
 cap_en='Small businesses with Udyam can explore collateral-free loans under the CGTMSE scheme. Prepare a solid project report and talk to your bank. Have you heard of this scheme?',
 cap_mg='Udyam undengil CGTMSE vazhi collateral illathe loan nokkam. Oru nalla project report thayyarakki bankine samipikkuka. Ithyinekkurichu kettittundo?')

duo('yd169', 'loan_seeker', 'B', 'home', 'PMEGP ലോൺ\nഇപ്പോൾ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ പുതിയ യൂണിറ്റ് തുടങ്ങാൻ PMEGP ലോണിന് അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, ഇപ്പോൾ പുതിയ അപേക്ഷകൾ സ്വീകരിക്കുന്നത് നിർത്തി വച്ചിരിക്കുകയാണ്.'), ('A', 'A', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ കാത്തിരിക്കേണ്ടി വരും.'), ('V', 'wide', 'പകരം മുദ്ര ലോണുകളെക്കുറിച്ച് ബാങ്കുമായി സംസാരിക്കാവുന്നതാണ്.')],
 'PMEGP കാത്തിരിക്കൂ\nമുദ്ര നോക്കാവുന്നതാണ്', topics.CTAS['ud'][1], theme='faq',
 cap_ml='PMEGP സ്കീമിലേക്കുള്ള പുതിയ അപേക്ഷകൾ ഇപ്പോൾ താൽക്കാലികമായി നിർത്തി വച്ചിരിക്കുകയാണ്. പകരം മുദ്ര അല്ലെങ്കിൽ CGTMSE ബാക്കപ്പുള്ള ലോണുകളെക്കുറിച്ച് ബാങ്കിനോട് ചോദിക്കാം. പുതിയ അപ്ഡേറ്റിനായി കാത്തിരിക്കുക.',
 cap_en='Fresh applications for the PMEGP scheme are currently paused. Meanwhile, you can ask your bank about Mudra or CGTMSE-backed loans. Stay tuned for updates.',
 cap_mg='PMEGP puthiya apekshakal ippol sweekarikkunnilla. Pakaram Mudra allengil CGTMSE loans bankinodu chodikkyam. Puthiya updateinu kathirikkuka.')
