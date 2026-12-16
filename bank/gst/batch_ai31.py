# gst: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd256', 'online_seller', 'B', 'home', 'ഓൺലൈൻ കച്ചവടത്തിന്\nGST വേണോ?\nഒരു പുതിയ മാറ്റം', [('A', 'wide', 'അരുണേ, നമ്മുടെ ഇൻസ്റ്റഗ്രാം പേജിൽ നിന്ന് അയൽ സംസ്ഥാനങ്ങളിലേക്ക് ഓർഡർ എടുക്കുന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, പിന്നെന്താ, തമിഴ്നാട്ടിലും കർണാടകത്തിലും ഒക്കെ ഇപ്പോൾ നല്ല കസ്റ്റമേഴ്സ് ഉണ്ട്.'), ('A', 'A', 'എന്നാൽ ടേൺഓവർ നോക്കാതെ തന്നെ GST എടുക്കണം, പക്ഷേ കേരളത്തിന് അകത്താണെങ്കിൽ വേണ്ട.'), ('V', 'wide', 'അതെന്താ? കേരളത്തിൽ മാത്രം വിൽക്കുന്നവർക്ക് പാൻ ഉണ്ടെങ്കിൽ ആമസോണിലും വിൽക്കാം.')],
 'അയൽ സംസ്ഥാനത്തേക്ക് വിൽക്കുമ്പോൾ\nGST നിർബന്ധമാണ്', topics.CTAS['gst'][1], theme='faq',
 cap_ml='കേരളത്തിന് പുറത്തേക്ക് സാധനങ്ങൾ അയക്കുന്നുണ്ടോ? ടേൺഓവർ എത്ര കുറവാണെങ്കിലും അന്തർ സംസ്ഥാന കച്ചവടത്തിന് GST രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. എന്നാൽ കേരളത്തിനകത്ത് മാത്രമാണ് വിൽക്കുന്നതെങ്കിൽ പാൻ ഉപയോഗിച്ചുള്ള എൻറോൾമെന്റ് നമ്പർ മതിയാകും. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ എന്താണ്?',
 cap_en='Selling goods outside Kerala? GST registration is compulsory for inter-state supply regardless of turnover. However, small sellers selling only within Kerala can use a PAN-based enrolment number on marketplaces. Is your business ready for interstate orders?',
 cap_mg='Keralathinu purathekku sadhanangal ayakkunundo? Turnover ethra kuravanelum interstate businessinu GST nirbandhamanu. Ennal Kerala-kkullil mathramanu vilpanayenkil PAN upayogichulla enrolment number mathi. Ningalude business plan enthanu?')

duo('gd257', 'trader', 'B', 'office', 'GST അപേക്ഷയ്ക്ക്\nഓണറുടെ NOC വേണോ?\nപുതിയ നിയമം', [('A', 'wide', 'രാഹുലേ, GST അപേക്ഷിക്കാൻ വാടകക്കരാർ മാത്രം പോരാ, ഓണറുടെ സമ്മതപത്രം കൂടി വേണമെന്ന് ഓഫീസർ.'), ('V', 'V', 'നേഹ, അത് തെറ്റാണ്, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ വേറെ രേഖയൊന്നും ചോദിക്കാൻ പാടില്ല.'), ('A', 'A', 'പക്ഷേ ഓഫീസർ ഡിമാൻഡ് ചെയ്യുന്നുണ്ടല്ലോ, സർക്കുലർ 257 പ്രകാരം ഇത് നിയമവിരുദ്ധമല്ലേ?'), ('V', 'wide', 'അതെ, നിശ്ചിത രേഖകൾക്ക് പുറത്തുള്ള ഒന്നും ഓഫീസർക്ക് ചോദിക്കാൻ അധികാരമില്ല.')],
 'രജിസ്റ്റർ ചെയ്ത കരാറുണ്ടെങ്കിൽ\nഓണറുടെ NOC വേണ്ട', topics.CTAS['gst'][0], theme='crm',
 cap_ml='GST രജിസ്ട്രേഷന് വാടകക്കരാർ ഉണ്ടെങ്കിൽ ഉടമയുടെ സമ്മതപത്രം അഥവാ NOC നിർബന്ധമില്ല. പുതിയ സർക്കുലർ പ്രകാരം ഓഫീസർമാർ അധിക രേഖകൾ ആവശ്യപ്പെടാൻ പാടില്ല. നിങ്ങളുടെ അപേക്ഷയിൽ നോട്ടീസ് വന്നിട്ടുണ്ടോ?',
 cap_en='A registered rent agreement is sufficient proof for GST registration; no owner NOC is required. Per CBIC Circular 257, officers cannot ask for documents outside the prescribed list. Have you received a query on your application?',
 cap_mg='GST registrationu rent agreement undenkil ownerude NOC nirbandhamilla. Puthiya circular prakaram officers adhikam documents chodikkan padilla. Ningalude applicationil notice vannittundo?')

duo('gd258', 'service_pro', 'B', 'metro', 'സേവന മേഖലയിൽ\nഎപ്പോഴാണ് GST\nനിർബന്ധമാകുന്നത്?', [('A', 'wide', 'കിരണേ, നമ്മുടെ ഐടി സർവീസ് ബിസിനസ് തുടങ്ങിയിട്ട് ഇപ്പോൾ ടേൺഓവർ 20 ലക്ഷം കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, അങ്ങനെയെങ്കിൽ കേരളത്തിൽ സർവീസ് നൽകാൻ ഉടനെ GST രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'ബംഗളൂരുവിലെ ക്ലയന്റിന് ബില്ല് ചെയ്യണമെങ്കിലും ഇതേ ലിമിറ്റ് തന്നെയാണോ?'), ('V', 'wide', 'അതെ, സർവീസുകൾക്ക് 20 ലക്ഷം വരെ അന്തർ സംസ്ഥാനത്തും GST ഇല്ലാതെ ചെയ്യാം.')],
 'സർവീസുകൾക്ക് 20 ലക്ഷം വരെ\nGST ഇളവുണ്ട്', topics.CTAS['gst'][1], theme='faq',
 cap_ml='സേവന മേഖലയിലുള്ളവർക്ക് 20 ലക്ഷം രൂപ വരെയാണ് GST ഇളവ്. ഇത് അന്തർ സംസ്ഥാന സേവനങ്ങൾക്കും ബാധകമാണ്. നിങ്ങളുടെ ടേൺഓവർ ഈ പരിധി കഴിഞ്ഞോ?',
 cap_en='For service providers, GST registration is mandatory only after crossing an aggregate turnover of 20 lakh. This exemption applies to inter-state services as well. Has your service business crossed this limit?',
 cap_mg='Service sectorilullavarkku 20 lakh roopa vareyanu GST ilavu. Ithu interstate servicesinum badhakamannu. Ningalude turnover ee paridhi kazhinjo?')

duo('gd259', 'new_company', 'A', 'classroom', 'GST അപ്രൂവൽ\nഎത്ര ദിവസം എടുക്കും?\n3 പുതിയ നിയമങ്ങൾ', [('A', 'wide', 'ആദർശേ, പുതിയ കമ്പനിയുടെ GST കിട്ടാൻ ഒരു മാസമെങ്കിലും കാത്തിരിക്കേണ്ടി വരുമോ?'), ('V', 'V', 'നിമ്മീ, റിസ്ക് കുറഞ്ഞ അപേക്ഷകൾ ഇപ്പോൾ വെറും മൂന്ന് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ ഓട്ടോ അപ്രൂവ് ആകും.'), ('A', 'A', 'ഓഫീസർ പരിശോധന ഉണ്ടെങ്കിൽ എത്ര ദിവസം വരെ സമയം എടുക്കാം?'), ('V', 'wide', 'സാധാരണ ഏഴ് ദിവസം, ഫിസിക്കൽ വെരിഫിക്കേഷൻ ഉണ്ടെങ്കിൽ 30 ദിവസം വരെ എടുക്കാം.')],
 'റിസ്ക് കുറഞ്ഞ അപേക്ഷകൾ\n3 ദിവസത്തിൽ അപ്രൂവ് ആകും', topics.CTAS['gst'][0], theme='crm',
 cap_ml='GST അപേക്ഷകളുടെ അപ്രൂവൽ ഇപ്പോൾ വേഗത്തിലായി. കുറഞ്ഞ റിസ്ക് ഉള്ളവർക്ക് 3 ദിവസത്തിനുള്ളിൽ ഓട്ടോ അപ്രൂവൽ ലഭിക്കും. നിങ്ങളുടെ അപേക്ഷയുടെ സ്റ്റാറ്റസ് പരിശോധിച്ചോ?',
 cap_en='GST approval timelines have changed. Low-risk applicants can get auto-approval within 3 working days, while others may take 7 to 30 days. Have you checked your application status?',
 cap_mg='GST applicationukalude approval ippol vegathilayi. Kuranja risk ullavarkku 3 divasathinullil auto-approval labhikkum. Ningalude applicatione status parishodhicho?')

duo('gd260', 'trader', 'B', 'beach', 'നഷ്ടത്തിലാണെങ്കിലും\nGST റിട്ടേൺ\nനിർബന്ധമാണോ?', [('A', 'wide', 'നിഖിലേ, ഈ മാസം കച്ചവടം ഒന്നുമില്ല, അതുകൊണ്ട് റിട്ടേൺ ഫയൽ ചെയ്തില്ലെങ്കിലും കുഴപ്പമില്ലല്ലോ?'), ('V', 'V', 'ദിവ്യേ, അത് വലിയ തെറ്റാണ്, കച്ചവടം ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി നൽകണം.'), ('A', 'A', 'വൈകിയാൽ പിഴ വരുമോ? മാസം 500 രൂപ വരെയാണല്ലോ ക്യാപ് ഉള്ളത്.'), ('V', 'wide', 'അതെ, നിൽ റിട്ടേണിന് ദിവസം 20 രൂപയും മറ്റുള്ളവർക്ക് 50 രൂപയും പിഴ വരും.')],
 'കച്ചവടം ഇല്ലെങ്കിലും\nനിൽ റിട്ടേൺ നൽകണം', topics.CTAS['gst'][1], theme='faq',
 cap_ml='ബിസിനസ് നടന്നില്ലെങ്കിലും GST രജിസ്ട്രേഷൻ ഉള്ളവർ കൃത്യമായി റിട്ടേൺ ഫയൽ ചെയ്യണം. നിൽ റിട്ടേൺ വൈകിയാൽ ദിവസം 20 രൂപ വീതം പിഴ നൽകേണ്ടി വരും. നിങ്ങൾ കൃത്യമായി റിട്ടേൺ ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en='Filing GST returns is mandatory even if there are no sales. Nil returns delayed attract a late fee of 20 per day. Are you regular with your return filings?',
 cap_mg='Business nadannillenkilum GST registration ullavar krithyamayi return file cheyyanam. Nil return vaigiyal divasam 20 roopa veetham pizha nalkendi varum. Ningal krithyamayi return file cheyyarundo?')

duo('gt262', 'new_company', 'A', 'library', '3 കാര്യം:\nGST അപേക്ഷയിൽ\nനോട്ടീസ് വന്നാൽ', [('A', 'wide', 'അനൂപേ, അപേക്ഷയിൽ നോട്ടീസ് വന്നാൽ 7 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ REG-04 വഴി മറുപടി നൽകണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, മറുപടി നൽകുമ്പോൾ പാൻ നമ്പറോ ഇമെയിലോ മാറ്റാൻ സാധിക്കുമോ?'), ('A', 'A', 'ഇല്ല, പാൻ, സ്റ്റേറ്റ്, മൊബൈൽ, ഇമെയിൽ എന്നിവ മറുപടിയിലൂടെ മാറ്റാൻ കഴിയില്ല.'), ('V', 'wide', 'കൃത്യമായ മറുപടി നൽകിയില്ലെങ്കിൽ കാരണം സഹിതം അപേക്ഷ നിരസിക്കപ്പെടാം.')],
 'ഈ വിവരം പുതിയ സംരംഭകർക്ക്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['gst'][1], theme='tip',
 cap_ml='GST അപേക്ഷയിൽ ക്വറി വന്നാൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. 7 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം, എന്നാൽ ചില അടിസ്ഥാന വിവരങ്ങൾ മാറ്റാൻ സാധിക്കില്ല. ഈ വിവരം പുതിയ സംരംഭകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important steps if you receive a query on your GST application. You must reply within 7 working days, but core details like PAN and email cannot be changed. Send this to a new entrepreneur.',
 cap_mg='GST applicationil query vannal shreddikkenda karyangal. 7 divasathinullil marupadi nalkanam, ennal chila buniyadhaya vivarangal mattan sadhikkilla. Ee vivaram puthiya samrambhakarkku ayachu kodukku.')

