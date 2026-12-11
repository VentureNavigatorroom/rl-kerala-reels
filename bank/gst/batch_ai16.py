# gst: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd182', 'online_seller', 'B', 'home', 'ഓൺലൈൻ കച്ചവടത്തിന് \nGST വേണോ? \nഈ മാറ്റം അറിയൂ', [('A', 'wide', 'അരുണേ, ആമസോണിൽ സാധനങ്ങൾ വിൽക്കാൻ GST നിർബന്ധമല്ലേ?'), ('V', 'V', 'സ്നേഹേ, എല്ലാർക്കും വേണ്ട, കേരളത്തിനകത്ത് മാത്രമാണെങ്കിൽ പാൻ വഴി എൻറോൾ ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ മറ്റ് സ്റ്റേറ്റിലേക്ക് ഓർഡർ വന്നാലോ?'), ('V', 'wide', 'അങ്ങനെ വന്നാൽ ആദ്യത്തെ സെയിലിന് മുൻപ് തന്നെ GST എടുക്കണം.')],
 'ഓൺലൈൻ ബിസിനസ് \nഇനി എളുപ്പമാണ്', topics.CTAS['gst'][0], theme='new',
 cap_ml='ഓൺലൈനിൽ സാധനങ്ങൾ വിൽക്കുന്നവർ ശ്രദ്ധിക്കുക. കേരളത്തിന് പുറത്തേക്ക് അയക്കുന്നില്ലെങ്കിൽ പാൻ ഉപയോഗിച്ച് രജിസ്റ്റർ ചെയ്യാം. കൂടുതൽ അറിയണോ?',
 cap_en='Selling online in Kerala? You might not need GST if selling only within the state. Want to know the rules?',
 cap_mg='Online business thudangan keralathil mathram aanu vilpanayenkil GST illaama thudangaam. Kooduthal ariyano?')

duo('gd183', 'trader', 'B', 'office', 'വാടകക്കരാർ ഉണ്ടെങ്കിൽ \nഓണറുടെ NOC \nനിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, കടയുടെ GST എടുക്കാൻ ഓണറുടെ സമ്മതപത്രം വേണമെന്ന് ഓഫീസർ പറയുന്നു.'), ('V', 'V', 'നേഹ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ വേറെ രേഖകൾ ഒന്നും വേണ്ടല്ലോ.'), ('A', 'A', 'പക്ഷേ പുതിയ സർക്കുലർ പ്രകാരം NOC ചോദിക്കാൻ പാടില്ലെന്ന് കേട്ടു.'), ('V', 'wide', 'അതെ, ലിസ്റ്റിലുള്ള രേഖകൾ അല്ലാതെ മറ്റൊന്നും ഓഫീസർക്ക് ചോദിക്കാനാവില്ല.')],
 'നിയമം അറിയാം \nബിസിനസ് വളർത്താം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷന് വാടകക്കരാർ മാത്രം മതി. ഉടമയുടെ സമ്മതപത്രം ചോദിക്കാൻ ഉദ്യോഗസ്ഥർക്ക് അധികാരമില്ല. നിയമം കൃത്യമായി മനസ്സിലാക്കൂ.',
 cap_en='Registered rent agreement is enough for GST. Officers cannot demand extra documents like owner NOC. Know your rights.',
 cap_mg='GST registrationu rented agreement mathi. Owner NOC nirbandham alla. Ee kaaryam sradhikkoo.')

duo('gd184', 'service_pro', 'A', 'metro', 'സർവീസ് ബിസിനസ് \nമറ്റ് സ്റ്റേറ്റിലേക്ക് \nചെയ്താൽ GST?', [('A', 'wide', 'കിരണേ, ബെംഗളൂരുവിലെ ക്ലയന്റിന് ഡിസൈൻ വർക്ക് ചെയ്തു കൊടുക്കുന്നുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അപ്പോൾ കേരളത്തിന് പുറത്തേക്ക് വർക്ക് പോകുന്നത് കൊണ്ട് GST എടുക്കണോ?'), ('A', 'A', 'സർവീസ് ആണെങ്കിൽ വർഷം 20 ലക്ഷം താഴെയാണെങ്കിൽ പേടിക്കേണ്ട.'), ('V', 'wide', 'സാധനങ്ങൾ വിൽക്കുന്നത് പോലെയല്ല, സർവീസിന് ഈ ഇളവ് കിട്ടും.')],
 'സർവീസ് ബിസിനസിന് \nഈ ഇളവുണ്ട്', topics.CTAS['gst'][1], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകുന്നവർക്ക് 20 ലക്ഷം രൂപ വരെ GST ഇളവുണ്ട്. നിങ്ങളുടെ ബിസിനസ് ഈ പരിധിയിൽ വരുമോ?',
 cap_en='Inter-state services are exempt from GST up to 20 lakh turnover. Is your service business within this limit?',
 cap_mg='Inter-state service business cheyyunnavarkku 20 lakh vare GST registration nirbandham alla. Doubt undo?')

duo('gd185', 'new_company', 'B', 'library', 'GST അപേക്ഷ \nറിജക്റ്റ് ആയാൽ \nഎന്ത് ചെയ്യും?', [('A', 'wide', 'അനൂപേ, രജിസ്ട്രേഷൻ അപേക്ഷയിൽ ഓഫീസർ ഒരു ചോദ്യം അയച്ചിട്ടുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, REG-03 നോട്ടീസ് ആണോ? എങ്കിൽ 7 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം.'), ('A', 'A', 'മറുപടി കൊടുത്താൽ ഉടനെ അപ്രൂവൽ കിട്ടുമോ?'), ('V', 'wide', 'ഓഫീസർക്ക് തൃപ്തികരമാണെങ്കിൽ 7 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ തീരുമാനമുണ്ടാകും.')],
 'നോട്ടീസിന് കൃത്യമായി \nമറുപടി നൽകൂ', topics.CTAS['gst'][0], theme='new',
 cap_ml='GST അപേക്ഷയിൽ നോട്ടീസ് വന്നാൽ പേടിക്കേണ്ട. 7 ദിവസത്തിനുള്ളിൽ REG-04 വഴി മറുപടി നൽകിയാൽ മതി. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ ചോദിക്കൂ.',
 cap_en='Received a GST notice on your application? Reply within 7 working days via FORM GST REG-04. Need help?',
 cap_mg='GST applicationil query vannal 7 daysinnu akam marupadi nalkanam. Process enganeyannu ariyano?')

duo('gd186', 'trader', 'A', 'beach', 'കച്ചവടം നടന്നില്ലെങ്കിലും \nറിട്ടേൺ ഫയൽ \nചെയ്യണോ?', [('A', 'wide', 'നിഖിലേ, ഈ മാസം ഒരു കച്ചവടവും നടന്നില്ല, അപ്പോൾ റിട്ടേൺ ഒഴിവാക്കാമല്ലോ?'), ('V', 'V', 'ദിവ്യേ, ഒരിക്കലുമില്ല, വിൽപ്പന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി ചെയ്യണം.'), ('A', 'A', 'ചെയ്തില്ലെങ്കിൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'ഓരോ ദിവസവും വൈകുന്തോറും ലേറ്റ് ഫീ വരും, അത് ഒഴിവാക്കാൻ ശ്രദ്ധിക്കൂ.')],
 'നിൽ റിട്ടേണും \nനിർബന്ധമാണ്', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വിൽപ്പന ഇല്ലാത്ത മാസങ്ങളിലും GST റിട്ടേൺ ഫയൽ ചെയ്യണം. അല്ലാത്തപക്ഷം പിഴ അടയ്\u200cക്കേണ്ടി വരും. ഇത് മറക്കരുത്.',
 cap_en='Nil returns are mandatory even with zero sales. Avoid late fees by filing on time every month. Any doubts?',
 cap_mg='Sales illenkilum nil return file cheyyanam. Late fee ozhivakkan ithu sradhikkoo. GST doubts undo?')

duo('gd187', 'nri_business', 'B', 'rooftop', 'ഗൾഫിലുള്ളവർക്ക് \nനാട്ടിൽ ബിസിനസ് \nതുടങ്ങാൻ GST?', [('A', 'wide', 'ശ്യാമേ, നാട്ടിൽ ഒരു സൂപ്പർമാർക്കറ്റ് തുടങ്ങുന്നുണ്ട്, ഉടനെ രജിസ്ട്രേഷൻ എടുക്കണോ?'), ('V', 'V', 'ആര്യേ, സാധനങ്ങൾ വിൽക്കുന്നതിന് വർഷം 40 ലക്ഷം വരെ ഇളവുണ്ട്.'), ('A', 'A', 'പക്ഷേ ഹോൾസെയിൽ കടക്കാർ GST നമ്പർ ചോദിക്കുന്നുണ്ടല്ലോ?'), ('V', 'wide', 'ബിസിനസ് ആവശ്യത്തിന് ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് കിട്ടാൻ വോളന്ററി ആയി എടുക്കാം.')],
 'ഈ വിവരം \nപ്രവാസിക്ക് അയക്കൂ', topics.CTAS['gst'][1], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന പ്രവാസികൾക്ക് 40 ലക്ഷം വരെ GST ഇളവുണ്ട്. ഈ വിവരം ഒരു പ്രവാസിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='NRIs starting a business in Kerala get a 40 lakh GST limit. Send this to a brother in the Gulf.',
 cap_mg='Nattil business thudangan thalparyamulla pravasikalkku ee information upakarappedum. Share it with them.')

duo('gt188', 'trader', 'B', 'classroom', '3 കാര്യം: \nGST പിഴ \nഒഴിവാക്കാൻ ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ആദർശേ, രജിസ്ട്രേഷൻ എടുക്കേണ്ട സമയത്ത് എടുത്തില്ലെങ്കിൽ പിഴ എത്രയാണ്?'), ('V', 'V', 'നിമ്മീ, നികുതിയും പലിശയും കൂടാതെ 10,000 രൂപയോ ടാക്സിന്റെ 10 ശതമാനമോ വരാം.'), ('A', 'A', 'റിട്ടേൺ വൈകിയാലോ? അപ്പോഴും വലിയ തുക നൽകേണ്ടി വരുമോ?'), ('V', 'wide', 'നിൽ റിട്ടേൺ ആണെങ്കിൽ ദിവസം 20 രൂപയും മറ്റുള്ളവർക്ക് 50 രൂപയും വരും.')],
 'പിഴ ഒഴിവാക്കാൻ \nകൃത്യസമയത്ത് ചെയ്യൂ', topics.CTAS['gst'][1], theme='tip',
 cap_ml='GST നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ പിഴ ഒഴിവാക്കാം. പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ ഈ വീഡിയോയിൽ കാണാം. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Avoid GST penalties by registering and filing on time. 10,000 rupees or 10% tax is the penalty for non-registration. Follow for tips.',
 cap_mg='GST penalty ozhivakkan ee 3 kaaryangal sradhikku. Doubt undenkil comment cheyyoo.')

