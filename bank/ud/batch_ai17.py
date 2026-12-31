# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd129', 'manufacturer', 'B', 'office', 'ഉദ്യം രജിസ്ട്രേഷൻ\nചെയ്യാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'രാഹുലേ, ഉദ്യം രജിസ്ട്രേഷന് എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'V', 'നേഹ, ആധാർ മാത്രം മതിയോ അതോ പാൻ വേണോ?'), ('A', 'A', 'ആധാറും പാനും ജിഎസ്ടി ഉണ്ടെങ്കിൽ അതും വേണം.'), ('V', 'wide', 'സ്വയം സാക്ഷ്യപ്പെടുത്തി ഓൺലൈൻ വഴി സൗജന്യമായി ചെയ്യാം.')],
 'രേഖകൾ തയ്യാറാക്കി\nഉദ്യം എടുക്കൂ', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.\nആധാർ, പാൻ എന്നിവയാണ് പ്രധാനമായും വേണ്ടത്.\nനിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Check the documents required for Udyam registration.\nAadhaar and PAN are the main requirements.\nComment your doubts below.',
 cap_mg='Udyam registrationinu vendiulla documents enthennu nokam.\nAadhaar, PAN pinne GST ennaitha thevandi.\nNingalude samshyangal comment cheyyoo.')

duo('yt130', 'service_unit', 'B', 'library', '3 കാര്യം:\nഉദ്യം ഉണ്ടെങ്കിൽ\nഎന്ത് കിട്ടും?', [('A', 'wide', 'അനൂപേ, ഉദ്യം എടുത്തതുകൊണ്ട് ചെറിയ സ്ഥാപനങ്ങൾക്ക് എന്ത് ഗുണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, സർക്കാർ ടെൻഡറുകളിലും മറ്റും മുൻഗണന കിട്ടുമോ?'), ('A', 'A', 'പ്രാഥമിക വായ്പകൾക്കും സർക്കാർ ടെൻഡറുകൾക്കും ഇത് സഹായിക്കും.'), ('V', 'wide', 'ചെറുകിട യൂണിറ്റുകൾക്ക് ഇത് വലിയൊരു ആനുകൂല്യമാണ്.')],
 'ബിസിനസിന്\nഉദ്യം നിർബന്ധം', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് സ്ഥാപനത്തിന് കിട്ടുന്ന പ്രധാന നേട്ടങ്ങൾ.\nസർക്കാർ ടെൻഡറുകളിൽ മുൻഗണന ലഭിക്കാൻ ഇത് സഹായിക്കും.\nഇതുപോലുള്ള വിവരങ്ങൾക്ക് ഈ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en='Key benefits of having an Udyam registration for your business.\nIt helps in getting priority in government tenders.\nFollow this page for more business tips.',
 cap_mg='Udyam registration kondu stapanathinu kittunna nettangal.\nGovernment tendersil munnurima labhikkan ithu sahayamakkum.\nIthupolaulla vivarangalkku ee page follow cheyyoo.')

duo('yd132', 'supplier_unpaid', 'B', 'metro', 'പണം വൈകിയാൽ\nഎവിടെ പരാതി\nപറയും?', [('A', 'wide', 'കിരണേ, സാധനം കൊടുത്തിട്ടും പണം തരാത്ത ബയർമാർക്ക് എന്ത് ചെയ്യും?'), ('V', 'V', 'അഞ്ജലീ, ഇതിനുള്ള പരാതി എവിടെയാണ് നൽകേണ്ടത്?'), ('A', 'A', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ ആണ് പരാതി നൽകേണ്ടത്.'), ('V', 'wide', 'നിശ്ചിത ദിവസത്തിനകം പണം നൽകിയില്ലെങ്കിൽ നിയമനടപടി വരും.')],
 'കുരുക്കുകൾ\nഒഴിവാക്കൂ', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ബയർമാർ പണം തരാൻ വൈകിയാൽ എവിടെയാണ് പരാതിപ്പെടേണ്ടത്?\nഎംഎസ്എംഇ സമാധാൻ പോർട്ടൽ വഴിയാണ് ഇതിനുള്ള പരിഹാരം കാണേണ്ടത്.\nഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Where to complain if buyers delay payment?\nMSME Samadhaan portal is where you should raise the issue.\nShare this information with others.',
 cap_mg='Buyers panam tharan vaikiyal evideyanu parathippendathu?\nMSME Samadhaan portal vazhiyanu parathi nalkendathu.\nEe vivaram mattullavarilekkum ethikkoo.')

duo('yd134', 'loan_seeker', 'B', 'office', 'പുതിയ ബിസിനസ്\nതുടങ്ങുന്ന സുഹൃത്തിന്\nഇത് അയക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയൊരു സംരംഭം തുടങ്ങാൻ ഉദ്ദേശിക്കുന്ന സുഹൃത്തുണ്ടോ?'), ('V', 'V', 'നേഹ, അവർക്ക് ഉദ്യം രജിസ്ട്രേഷനെ കുറിച്ച് അറിയാമോ?'), ('A', 'A', 'ഇത് ഓൺലൈനായി വളരെ എളുപ്പത്തിൽ സൗജന്യമായി ചെയ്യാവുന്നതാണ്.'), ('V', 'wide', 'ആദ്യം തന്നെ ഈ രേഖ എടുത്തു വെക്കുന്നത് നല്ലതാണ്.')],
 'പുതിയ സംരംഭം\nതുടങ്ങുന്ന കൂട്ടുകാരന്', topics.CTAS['ud'][0], theme='crm',
 cap_ml='പുതിയൊരു സംരംഭം തുടങ്ങാൻ ഉദ്ദേശിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.\nഉദ്യം രജിസ്ട്രേഷനെ കുറിച്ച് അവർ അറിയേണ്ടത് വളരെ പ്രധാനമാണ്.\nഈ വീഡിയോ ആ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Send this to your friend who is planning to start a new business.\nKnowing about Udyam registration is very important for them.\nSend this video to that friend.',
 cap_mg='Puthiya sambarambham thudangan uddeshikkunna koottukaranu ithu ayachu kodukku.\nUdyam registration kurichu avar ariyanathu romba mukhyamanu.\nEe video a suhruthinu ayakku.')

desk('yk009', 'trader_ud', 'A', 'കടയ്ക്ക് ഉദ്യം ഉണ്ടെങ്കിൽ\nപേയ്മെന്റ് സംരക്ഷണം കിട്ടുമോ?', [('W', 'wide', 'കടയ്ക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുത്താൽ 45 ദിവസത്തെ സംരക്ഷണം കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ രോഹിത് ഇത് കൃത്യമായി അറിഞ്ഞിരിക്കണം.'), ('W', 'close', 'റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഈ സംരക്ഷണം കിട്ടില്ലേ?'), ('K', 'panel:shop', 'റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം എടുക്കാൻ സാധിക്കും.'), ('K', 'panel:bank', 'പക്ഷേ അത് പ്രയോറിറ്റി സെക്ടർ ലോണുകൾക്ക് വേണ്ടിയുള്ളതാണ്.'), ('W', 'think:notice', 'അപ്പോൾ 45 ദിവസത്തെ പേയ്മെന്റ് നിയമം ബാധകമല്ലേ?'), ('K', 'panel:cross', 'വ്യാപാരികൾക്ക് 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം ലഭ്യമല്ല.'), ('K', 'panel:certificate', 'മനുഫാക്ചറിംഗ്, സർവീസ് യൂണിറ്റുകൾക്കാണ് ഈ ആനുകൂല്യം ഉള്ളത്.'), ('W', 'gag:shake', 'ഇത് നേരത്തെ അറിയാഞ്ഞത് നന്നായി, വെറുതെ കാത്തിരുന്നേനെ.'), ('K', 'react:laugh', 'ഓരോ ബിസിനസ് വിഭാഗത്തിനും നിയമങ്ങൾ വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('W', 'close', 'ശരി, ഇനി എല്ലാ കാര്യങ്ങളും കൃത്യമായി ശ്രദ്ധിക്കാം.')],
 'വ്യാപാരികൾ അറിയുക\nനിയമങ്ങൾ വ്യത്യാസമുണ്ട്', topics.CTAS['ud'][0], example='രോഹിത്', theme='faq', opener='shop',
 cap_ml='വ്യാപാരികൾ ഉദ്യം രജിസ്ട്രേഷൻ എടുത്താൽ 45 ദിവസത്തെ പെയ്മെന്റ് സംരക്ഷണം കിട്ടുമോ? അറിയാം.',
 cap_en='Do retail and wholesale traders get 45-day payment protection with Udyam registration?',
 cap_mg='റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം എടുത്താൽ 45 ദിവസത്തെ സംരക്ഷണം കിട്ടുമോ?')

