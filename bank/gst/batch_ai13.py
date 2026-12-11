# gst: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd162', 'online_seller', 'A', 'home', 'ഓൺലൈൻ കച്ചവടത്തിന്\nആദ്യമേ GST വേണോ?', [('A', 'wide', 'അരുണേ, മീഷോയിൽ സാധനങ്ങൾ വിൽക്കാൻ GST വേണമെന്ന് കേട്ടു, അത് നിർബന്ധമാണോ?'), ('V', 'V', 'സ്നേഹേ, കേരളത്തിന് പുറത്തേക്ക് അയക്കുന്നുണ്ടെങ്കിൽ ആദ്യത്തെ വിൽപനയ്ക്ക് തന്നെ വേണം.'), ('A', 'A', 'അല്ല, ഞാൻ കേരളത്തിനകത്ത് മാത്രമാണ് വിൽക്കാൻ പ്ലാൻ ചെയ്യുന്നത്.'), ('V', 'wide', 'എങ്കിൽ പരിധി താഴെയാണെങ്കിൽ പാൻ നമ്പർ ഉപയോഗിച്ച് എൻറോൾ ചെയ്യാം.')],
 'കേരളത്തിന് ഉള്ളിലാണെങ്കിൽ\nപാൻ നമ്പർ മതി', topics.CTAS['gst'][1], theme='new',
 cap_ml='കേരളത്തിനകത്ത് മാത്രം ഓൺലൈൻ കച്ചവടം നടത്തുന്നവർക്ക് പരിധി കടക്കുന്നത് വരെ GST ഇല്ലാതെ പാൻ നമ്പർ ഉപയോഗിച്ച് തുടങ്ങാം. പക്ഷേ അന്തർസംസ്ഥാന വിൽപനയ്ക്ക് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. നിങ്ങളുടെ പ്ലാൻ എന്താണ്?',
 cap_en='Online sellers within Kerala can use a PAN-based enrolment if turnover is below the limit. However, inter-state sales still require mandatory GST. What is your business plan?',
 cap_mg='Keralathinnakathu mathram online business cheyyunnavarkku turnover limit vare PAN upayogichu thudangam. Interstate aanenkil registration nirbandham aanu. Ningalude plan enthanu?')

duo('gd163', 'service_pro', 'B', 'metro', 'മറ്റ് സംസ്ഥാനങ്ങളിൽ സർവീസ്\nGST എടുക്കണോ?', [('A', 'wide', 'കിരണേ, ബെംഗളൂരുവിലെ ക്ലയന്റിന് സോഫ്റ്റ്\u200cവെയർ ചെയ്തു കൊടുത്തു, GST എടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, നിങ്ങളുടെ ആകെ കച്ചവടം വർഷം 20 ലക്ഷം കടന്നിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ല, ഇത് എന്റെ രണ്ടാമത്തെ വലിയ പ്രോജക്റ്റ് മാത്രമാണ്.'), ('V', 'wide', 'സേവനങ്ങൾക്ക് അന്തർസംസ്ഥാന വിതരണത്തിന് 20 ലക്ഷം വരെ ഇളവുണ്ട്.')],
 'സേവനങ്ങൾക്ക് 20 ലക്ഷം\nവരെ ഇളവുണ്ട്', topics.CTAS['gst'][0], theme='faq',
 cap_ml='സേവനങ്ങൾ നൽകുന്നവർക്ക് മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് ബില്ല് ചെയ്യുമ്പോഴും 20 ലക്ഷം രൂപ വരെ ഇളവ് ലഭിക്കും. ഇത് സാധനങ്ങൾ വിൽക്കുന്നവർക്കുള്ള നിയമത്തിൽ നിന്നും വ്യത്യസ്തമാണ്. നിങ്ങൾക്ക് ഇതിൽ കൂടുതൽ അറിയണോ?',
 cap_en='Service providers get an exemption of up to 20 lakh rupees for inter-state supplies. This is different from the rules for selling goods. Do you want to know more about this?',
 cap_mg='Services nalkunnavarkku interstate businessilum 20 lakh vare exemption undu. Idhu saamanangal vilkkunnavarkkulla niyamathil ninnum vyathyasthamanu. Ningalkku kooduthal ariyanamo?')

duo('gd164', 'new_company', 'B', 'library', 'കച്ചവടം ഇല്ലാത്ത മാസവും\nഫൈൽ ചെയ്യണോ?', [('A', 'wide', 'അനൂപേ, കഴിഞ്ഞ മാസം ഒരു കച്ചവടവും നടന്നില്ല, അതുകൊണ്ട് റിട്ടേൺ ഒന്നും ചെയ്തില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യസമയത്ത് ഫൈൽ ചെയ്യണം.'), ('A', 'A', 'ചെയ്യാതിരുന്നാൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ, പിഴ വരുമോ?'), ('V', 'wide', 'അതെ, ഓരോ ദിവസവും വൈകുന്നതിന് നിശ്ചിത തുക ലേറ്റ് ഫീ വരും.')],
 'വിൽപന ഇല്ലെങ്കിലും\nനിൽ റിട്ടേൺ വേണം', topics.CTAS['gst'][1], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ വിൽപന ഇല്ലാത്ത മാസങ്ങളിലും നിൽ റിട്ടേൺ ഫൈൽ ചെയ്യേണ്ടത് നിർബന്ധമാണ്. അല്ലാത്തപക്ഷം ലേറ്റ് ഫീ നൽകേണ്ടി വരും. നിങ്ങൾ കൃത്യമായി ഫൈൽ ചെയ്യാറുണ്ടോ?',
 cap_en='If you have a GST registration, filing nil returns is mandatory even in months with no sales. Otherwise, late fees will apply. Do you file your returns on time?',
 cap_mg='GST registration undenkil sales illatha masavum nil return file cheyyal nirbandham aanu. Allathepaksham late fee varum. Ningal krithyamayi file cheyyarundo?')

duo('gd165', 'nri_business', 'A', 'beach', 'രജിസ്റ്റർ ചെയ്യാതെ വിറ്റാൽ\nപിഴ എത്ര വരും?', [('A', 'wide', 'നിഖിലേ, പരിധി കഴിഞ്ഞിട്ടും GST എടുത്തില്ലെങ്കിൽ എന്താണ് സംഭവിക്കുക?'), ('V', 'V', 'ദിവ്യേ, ടാക്സും അതിന്റെ 18 ശതമാനം പലിശയും കൂടാതെ പിഴയും അടയ്ക്കേണ്ടി വരും.'), ('A', 'A', 'പിഴ വലിയ തുക വരുമോ, ഏകദേശം എത്രയായിരിക്കും?'), ('V', 'wide', 'പതിനായിരം അല്ലെങ്കിൽ ടാക്സിന്റെ 10 ശതമാനം, ഇതിൽ വലുത് നൽകണം.')],
 'ഈ വിവരം പ്രവാസിയായ\nസഹോദരന് അയക്കൂ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷൻ നിർബന്ധമായിട്ടും എടുക്കാതിരുന്നാൽ ടാക്സും പലിശയും കൂടാതെ പിഴയും ഒടുക്കേണ്ടി വരും. ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ പ്രവാസിയായ സഹോദരന് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Failure to register for GST when required leads to tax, interest, and penalties. Send this information to your brother in the Gulf who is planning to start a business.',
 cap_mg='GST registration nirbandhamayittum edukkathirunnal taxum interestum koodathe penalty varum. Business thudangan plan cheyyunna ningalude brotherinu idhu ayachu kodukkoo.')

duo('gd166', 'trader', 'B', 'rooftop', 'അപ്രൂവൽ കിട്ടാൻ\n30 ദിവസം എടുക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ അപേക്ഷ നൽകിയിട്ട് ഒരാഴ്ചയായി, അപ്രൂവൽ കിട്ടാൻ വൈകുമോ?'), ('V', 'V', 'ആര്യേ, റിസ്ക് കുറഞ്ഞ അപേക്ഷകൾക്ക് മൂന്ന് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ ഓട്ടോ അപ്രൂവൽ കിട്ടും.'), ('A', 'A', 'എന്റെ കേസിൽ ഫിസിക്കൽ വെരിഫിക്കേഷൻ വേണമെന്ന് പറഞ്ഞാലോ?'), ('V', 'wide', 'സ്ഥലം നേരിട്ട് വന്ന് പരിശോധിക്കുന്നുണ്ടെങ്കിൽ 30 ദിവസം വരെ എടുത്തേക്കാം.')],
 'ഓട്ടോ അപ്രൂവൽ 3\nദിവസത്തിനുള്ളിൽ', topics.CTAS['gst'][1], theme='new',
 cap_ml='GST അപേക്ഷകളിൽ കുറഞ്ഞ റിസ്ക് ഉള്ളവ 3 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ ഓട്ടോ അപ്രൂവൽ ആകും. അല്ലാത്തവയ്ക്ക് 7 ദിവസം മുതൽ 30 ദിവസം വരെ എടുക്കാം. നിങ്ങൾ അപേക്ഷ നൽകിയിട്ടുണ്ടോ?',
 cap_en='Low-risk GST applications are auto-approved within 3 working days. Others may take 7 to 30 days depending on verification. Have you submitted your application?',
 cap_mg='GST apekshakalil risk kuranjavarkku 3 working daysil auto approval kittum. Allathepaksham 30 divasam vare edukkam. Ningal apeksha nalkiyittundo?')

duo('gt167', 'trader', 'B', 'classroom', '3 കാര്യം:\nGST അപേക്ഷിക്കാൻ', [('A', 'wide', 'ആദർശേ, ഷോപ്പ് തുടങ്ങാൻ GST എടുക്കണം, പ്രധാനമായും എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'V', 'നിമ്മീ, പാൻ കാർഡ്, ആധാർ, ഫോട്ടോ, ബാങ്ക് രേഖകൾ എന്നിവ നിർബന്ധമാണ്.'), ('A', 'A', 'സ്ഥലത്തിന്റെ രേഖകളിൽ എന്തെങ്കിലും മാറ്റം വന്നിട്ടുണ്ടോ?'), ('V', 'wide', 'വാടകക്കരാർ ഉണ്ടെങ്കിൽ അത് മാത്രം മതി, ഉടമസ്ഥന്റെ NOC ആവശ്യമില്ല.')],
 'രജിസ്റ്റർ ചെയ്ത കരാർ\nമാത്രം മതി', topics.CTAS['gst'][0], theme='tip',
 cap_ml='GST രജിസ്ട്രേഷന് ആവശ്യമായ രേഖകൾ ലളിതമാണ്. പുതിയ നിയമപ്രകാരം വാടകക്കരാർ ഉള്ളവർക്ക് ഉടമസ്ഥന്റെ സമ്മതപത്രം ആവശ്യമില്ല. ഈ വിവരങ്ങൾ ഉപകാരപ്പെട്ടോ?',
 cap_en="The documents required for GST registration are simple. According to new rules, an owner's NOC is not needed if you have a rent agreement. Was this helpful?",
 cap_mg='GST registrationu vendunna documents lalithamanu. Puthiya niyamaprakaram rent agreement undenkil NOC aavashyamilla. Idhu upakarappetto?')

