# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd341', 'trader', 'A', 'office', 'രണ്ട് കട ഉണ്ടെങ്കിൽ\nജി.എസ്.ടി പരിധി എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, രണ്ട് കട നടത്തിയാൽ വിറ്റുവരവ് കൂട്ടണോ?'), ('V', 'V', 'നേഹ, രണ്ട് ബിസിനസും ഒരേ പാൻ നമ്പറിലാണോ?'), ('A', 'A', 'അതെ, ആകെ വിറ്റുവരവ് ഒരുമിച്ച് കൂട്ടണം.'), ('V', 'wide', 'രണ്ട് സ്ഥാപനങ്ങളും ചേർന്നാകും പരിധി നോക്കുന്നത്.')],
 'ആകെ വിറ്റുവരവ് നോക്കൂ\nനിയമം വ്യക്തമാണ്', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ഒരേ പാനിൽ രണ്ട് കടകൾ നടത്തുമ്പോൾ ജി.എസ്.ടി പരിധി കണക്കാക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? വിറ്റുവരവ് ഒരുമിച്ച് നോക്കേണ്ടി വരും. ജി.എസ്.ടി പരിധി സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്താണ് സംശയം?',
 cap_en='Do you know how the GST turnover limit is calculated when running two shops under the same PAN? What are your doubts regarding the GST turnover limit?',
 cap_mg='Orae panil randu kadakal nadathumbol GST paridhi kanakkunnathu enganeyennu ariyamo? Vittuvaravu orumichu nokkendi varum.')

duo('gd342', 'online_seller', 'A', 'home', 'സംസ്ഥാനത്തിന് ഉള്ളിൽ മാത്രം വിൽപ്പന,\nപാൻ നമ്പർ മതിയാകുമോ?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വഴി വിൽക്കുമ്പോൾ ലൈസൻസ് വേണോ?'), ('V', 'V', 'സ്നേഹേ, കേരളത്തിന് ഉള്ളിൽ മാത്രം വിറ്റാൽ മതിയോ?'), ('A', 'A', 'പരിധിക്ക് താഴെയാണെങ്കിൽ പാൻ എൻറോൾമെന്റ് മതി.'), ('V', 'wide', 'മാർക്കറ്റ്പ്ലേസ് ഇതിനെ പിന്തുണയ്ക്കണം.')],
 'പാൻ എൻറോൾമെന്റ് ചെയ്യാം\nചട്ടങ്ങൾ അറിയുക', topics.CTAS['gst'][1], theme='new',
 cap_ml='കേരളത്തിന് ഉള്ളിൽ മാത്രം ഓൺലൈൻ വഴി വിൽക്കുന്നവർക്ക് പാൻ എൻറോൾമെന്റ് എങ്ങനെ ഉപയോഗിക്കാം? ഈ വിഷയത്തിൽ നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='How can sellers operating only within Kerala use PAN enrolment for online sales? Comment your doubts below.',
 cap_mg='Keralathinu ullil mathram online vazhi vilkkunnavarkku PAN enrolment engane upayogikkam?ee vishayathil nungalude samshayangal thazhe comment cheyyoo.')

duo('gd343', 'service_pro', 'B', 'rooftop', 'ഇതര സംസ്ഥാന സേവനങ്ങൾ,\nജി.എസ്.ടി പരിധി എത്ര?', [('A', 'wide', 'ശ്യാമേ, പുറം സംസ്ഥാനങ്ങളിലെ ക്ലയന്റുകൾക്ക് സേവനം നൽകി.'), ('V', 'V', 'ആര്യേ, ഇടപാടുകൾക്ക് ആദ്യ ദിവസം തന്നെ ജി.എസ്.ടി വേണോ?'), ('A', 'A', 'ഇതര സംസ്ഥാന സേവനങ്ങൾക്കും ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്.'), ('V', 'wide', 'പരിധി കടന്നാൽ മാത്രമേ രജിസ്ട്രേഷൻ നിർബന്ധമാകൂ.')],
 'സേവന മേഖലയിലെ പരിധി\nശ്രദ്ധയോടെ നോക്കുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='പുറം സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകുമ്പോൾ ജി.എസ്.ടി പരിധി ബാധകമാകുന്നത് എപ്പോഴാണ്? ഇതുമായി ബന്ധപ്പെട്ട് എന്താണ് നിങ്ങളുടെ സംശയം?',
 cap_en='When does the GST limit apply for providing inter-state services? What is your doubt regarding this?',
 cap_mg='Puram sthalangalilekku sevanam nalkumbol GST paridhi badhakamakunathu eppozhanu? Ithumayi bandhappettu enthanu nungalude samshayam?')

duo('gd344', 'nri_business', 'B', 'library', 'മസ്കറ്റിൽ ഇരുന്ന് ബിസിനസ്,\nജി.എസ്.ടി എപ്പോൾ എടുക്കണം?', [('A', 'wide', 'അനൂപേ, വിദേശത്തിരുന്ന് നാട്ടിലെ ഇവന്റുകൾ നടത്തുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, വിറ്റുവരവ് പരിധി നോക്കാതെ ജി.എസ്.ടി എടുക്കണോ?'), ('A', 'A', 'സേവനങ്ങളുടെ പരിധി ഇരുപത് ലക്ഷം വരെയാണ്.'), ('V', 'wide', 'തുക കവിഞ്ഞാൽ ഉടൻ തന്നെ നടപടി വേണം.')],
 'പരിധി പരിശോധിക്കുക\nകൃത്യമായി ചെയ്യുക', topics.CTAS['gst'][1], theme='faq',
 cap_ml='വിദേശത്തിരുന്ന് നാട്ടിൽ ബിസിനസ് നടത്തുന്നവർ എപ്പോഴാണ് ജി.എസ്.ടി എടുക്കേണ്ടത്? ഈ വിഷയത്തിൽ നിങ്ങൾക്ക് എന്തറിയാനുണ്ട്?',
 cap_en='When should NRIs running a business back home register for GST? What do you want to know about this topic?',
 cap_mg='Videshathirunnu naattil business nadathunnavar eppozhanu GST edukkendathu? Ee vishayathil nungalakkulla samshayangal parayu.')

duo('gt345', 'new_company', 'B', 'classroom', '3 കാര്യം:\nജി.എസ്.ടി അപേക്ഷയിൽ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ആദർശേ, അപേക്ഷ നൽകിയാൽ എത്ര ദിവസത്തിൽ കിട്ടും?'), ('V', 'V', 'നിമ്മീ, കുറഞ്ഞ അപകടസാധ്യതയുള്ളവ പെട്ടെന്ന് കിട്ടുമോ?'), ('A', 'A', 'മൂന്ന് ദിവസത്തിൽ ഓട്ടോ അപ്പ്രൂവൽ ലഭിക്കാം.'), ('V', 'wide', 'പരിശോധന വേണ്ടിവന്നാൽ മുപ്പത് ദിവസം വരെയാകാം.')],
 'സമയപരിധി അറിയുക\nരേഖകൾ സൂക്ഷിക്കുക', topics.CTAS['gst'][0], theme='tip',
 cap_ml='ജി.എസ്.ടി അപേക്ഷ അംഗീകാരം ലഭിക്കാൻ എത്ര ദിവസം എടുക്കും? ഇത് സംബന്ധിച്ച് നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='How many days does it take to get GST registration approval? Comment your questions regarding this.',
 cap_mg='GST apeksha angീകaram labhikkan ethra divasam edukkum? Ithu thodarbanulla nungalude samshayangal comment cheyyoo.')

desk('gk010', 'online_seller', 'A', 'ആമസോണിൽ വിറ്റാൽ\nജി.എസ്.ടി വേണോ?', [('W', 'wide', 'ആമസോണിൽ വിറ്റാൽ ആദ്യ സെയിൽസിൽ തന്നെ ജി.എസ്.ടി നിർബന്ധമാണോ മഞ്ജു?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കേരളത്തിനകത്ത് മാത്രം വിൽക്കുന്ന ചെറിയ വ്യാപാരിയാണെങ്കിൽ.'), ('W', 'close', 'അപ്പോൾ പാൻ നമ്പർ വെച്ച് വിറ്റാൽ മതിയോ?'), ('K', 'panel:docs', 'ആമസോൺ പോലുള്ള പ്ലാറ്റ്\u200cഫോമുകൾ സപ്പോർട്ട് ചെയ്യുമെങ്കിൽ.'), ('K', 'panel:tick', 'പാൻ അടിസ്ഥാനമാക്കിയുള്ള എൻറോൾമെന്റ് നമ്പർ ഉപയോഗിക്കാം.'), ('W', 'think:phone', 'പുറത്ത് വിറ്റാലോ?'), ('K', 'panel:warning', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് വിൽക്കുകയാണെങ്കിൽ ആദ്യ വിൽപ്പന മുതൽ ജി.എസ്.ടി വേണം.'), ('K', 'panel:scale', 'പരിധി കടക്കുന്നതിന് മുൻപ് തന്നെ രജിസ്ട്രേഷൻ എടുക്കേണ്ടി വരും.'), ('W', 'gag:shake', 'ഇത് വലിയ കുഴപ്പമാണല്ലോ.'), ('K', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞ് ചെയ്താൽ പേടിക്കേണ്ടതില്ല.'), ('W', 'close', 'ശരി, ഞാൻ നോക്കാം.')],
 'നിയമങ്ങൾ അറിയുക\nസുരക്ഷിതമായി വിൽക്കുക', topics.CTAS['gst'][0], example='മഞ്ജു', theme='faq', opener='shop',
 cap_ml='ഓൺലൈൻ വിൽപ്പനയിൽ ജി.എസ്.ടി നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. കേരളത്തിനകത്ത് മാത്രം വിൽക്കുമ്പോൾ പാൻ എൻറോൾമെന്റ് എങ്ങനെ ബാധകമാകുന്നു? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Understand GST rules for online sellers in Kerala. Know when PAN enrolment works and when registration is mandatory.',
 cap_mg='ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ ജി.എസ്.ടി ആവശ്യമായി വരുന്ന സന്ദർഭങ്ങൾ എന്തൊക്കെയാണ്?')
