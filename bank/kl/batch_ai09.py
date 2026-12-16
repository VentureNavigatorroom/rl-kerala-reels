# kl: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd050', 'no_staff_shop', 'B', 'metro', 'കടയിൽ ആരും \nജോലിക്ക് ഇല്ലെങ്കിലും \nഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'കിരണേ, എന്റെ കടയിൽ ഞാൻ മാത്രമേ ഉള്ളൂ വേറെ സ്റ്റാഫ് ആരുമില്ല.'), ('V', 'V', 'അഞ്ജലീ, എങ്കിലും കേരള ഷോപ്സ് ആൻഡ് കൊമേഴ്സ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ?'), ('A', 'A', 'വേണം ജോലിക്ക് ആളില്ലെങ്കിലും കട തുടങ്ങിയാൽ 60 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'ഓൺലൈനായി അപേക്ഷിക്കാം കൂടെ ലോക്കൽ ബോഡി ലൈസൻസ് കൂടി വെക്കണം.')],
 'ഒറ്റയ്ക്കുള്ള കടയ്ക്കും \nഷോപ്സ് ആക്ട്', topics.CTAS['kl'][0], theme='faq',
 cap_ml='കടയിൽ സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണം. 60 ദിവസത്തിനുള്ളിൽ ഓൺലൈനായി ഇത് ചെയ്തിരിക്കണം. നിങ്ങളുടെ കട രജിസ്റ്റർ ചെയ്തോ?',
 cap_en='Even with no staff, your shop in Kerala needs registration under the Shops Act. This must be done online within 60 days. Have you registered your shop yet?',
 cap_mg='Kadayil staff illengilum Shops Act registration venam. 60 divasathinu ullil ithu online aayi cheyyanam. Ningal registration edutho?')

duo('lcd051', 'new_shop', 'A', 'beach', 'GST ഉണ്ടെങ്കിൽ \nഷോപ്സ് ആക്ട് \nവേണ്ടെന്ന് കരുതിയോ?', [('A', 'wide', 'നിഖിലേ, എനിക്ക് GST രജിസ്ട്രേഷൻ ഉണ്ടല്ലോ ഇനി എന്തിനാ ഷോപ്സ് ആക്ട് എടുക്കുന്നത്?'), ('V', 'V', 'ദിവ്യേ, അതൊരു തെറ്റായ ധാരണയാണ് GST ഉണ്ടെങ്കിലും ഷോപ്സ് ആക്ട് നിർബന്ധമാണ്.'), ('A', 'A', 'രണ്ടും രണ്ട് നിയമങ്ങളാണ് ലോക്കൽ ബോഡി ലൈസൻസും ഷോപ്സ് ആക്ടും വേറെ തന്നെ വേണം.'), ('V', 'wide', 'ലൈസൻസുകളുടെ ക്രമം തെറ്റിയാൽ പിന്നീട് പേപ്പർ വർക്കുകൾ കുടുങ്ങും.')],
 'GST മാത്രം \nപോരാ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='GST രജിസ്ട്രേഷൻ ഉണ്ടെന്നത് കൊണ്ട് മാത്രം മറ്റ് ലൈസൻസുകൾ ഒഴിവാക്കാൻ കഴിയില്ല. ലോക്കൽ ബോഡി ലൈസൻസും ഷോപ്സ് ആക്ടും കേരളത്തിൽ നിർബന്ധമാണ്. കൂടുതൽ അറിയണോ?',
 cap_en='GST registration does not replace the Shops Act or local body licences. Both are mandatory for running a shop in Kerala. Do you have all three?',
 cap_mg='GST registration ullathu kondu mathram matu licences ozhivakkan kazhiyilla. Shops Act registration nirbandham aanu. Ningalkku ella licenseum undo?')

duo('lcd052', 'salaried_staff_kl', 'B', 'classroom', 'പ്രൊഫഷണൽ ടാക്സ് \nപിടിക്കുമ്പോൾ \nഈ കണക്ക് നോക്കൂ', [('A', 'wide', 'ആദർശേ, ജീവനക്കാരുടെ ശമ്പളത്തിൽ നിന്ന് പ്രൊഫഷണൽ ടാക്സ് പിടിക്കുന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ഉണ്ട് ഇത് ഇൻകം ടാക്സ് പോലെ കേന്ദ്ര സർക്കാരിലേക്കാണോ പോകുന്നത്?'), ('A', 'A', 'അല്ല ഇത് തദ്ദേശ സ്ഥാപനത്തിനാണ് നൽകേണ്ടത് പരമാവധി വർഷം 2,500 രൂപ മാത്രം.'), ('V', 'wide', 'തുക കൂടുന്നില്ലെന്ന് ഉറപ്പുവരുത്താൻ ഈ പരിധി എപ്പോഴും ഓർക്കണം.')],
 'പരമാവധി \nരണ്ടായിരത്തി അഞ്ഞൂറ്', topics.CTAS['kl'][0], theme='new',
 cap_ml='ജീവനക്കാരുടെ ശമ്പളത്തിൽ നിന്ന് പിടിക്കുന്ന പ്രൊഫഷണൽ ടാക്സിന് കൃത്യമായ പരിധിയുണ്ട്. വർഷം 2,500 രൂപയിൽ കൂടുതൽ ഇത് ഈടാക്കാൻ പാടില്ല. ഈ കണക്ക് നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Professional tax deducted from salaries is collected by the local body. The maximum limit is Rs 2,500 per year. Are you checking this limit regularly?',
 cap_mg='Salaryil ninnu pidikkunna professional taxinu oru paridhi undu. Varsham 2,500 roopayil kooduthal ithu eedakkan padilla. Ithu ningal sradhikkunnundo?')

duo('lcd053', 'home_office', 'B', 'home', 'ഷോപ്സ് ആക്ട് \nപുതുക്കാൻ \nഎക്സ്പയറി നോക്കിയോ?', [('A', 'wide', 'അരുണേ, എന്റെ കടയുടെ ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി കഴിയാൻ പോകുന്നു.'), ('V', 'V', 'സ്നേഹേ, അവസാന ദിവസം വരെ കാത്തുനിൽക്കാതെ ഇപ്പോൾ തന്നെ പുതുക്കാൻ നൽകിക്കൂടെ?'), ('A', 'A', 'കാലാവധി കഴിയുന്നതിന് 30 ദിവസം മുമ്പ് LCAS വഴി നൽകിയാൽ ഓട്ടോമാറ്റിക് ആയി പുതുക്കാം.'), ('V', 'wide', 'സർട്ടിഫിക്കറ്റിലെ തീയതി നോക്കി നേരത്തെ തന്നെ അപേക്ഷിക്കുന്നതാണ് ബുദ്ധി.')],
 'മുപ്പത് ദിവസം \nമുമ്പ് അപേക്ഷിക്കൂ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പുതുക്കാൻ അവസാന നിമിഷം വരെ കാത്തിരിക്കരുത്. കാലാവധി തീരുന്നതിന് 30 ദിവസം മുമ്പ് അപേക്ഷിച്ചാൽ നടപടികൾ വേഗത്തിലാകും. സർട്ടിഫിക്കറ്റിലെ ഡേറ്റ് ചെക്ക് ചെയ്തോ?',
 cap_en="Don't wait until the last date to renew your Shops Act registration. Apply on LCAS at least 30 days before expiry for automatic renewal. Did you check your expiry date?",
 cap_mg='Shops Act renewal avasana nimisham vare kathirikkuruthu. Expiryinu 30 divasam mumpu LCAS vazhi apekshikkuka. Certificateile date check cheytho?')

duo('lcd054', 'town_business', 'B', 'library', 'നാട്ടിൽ കട \nതുടങ്ങുന്ന \nപ്രവാസിക്ക്', [('A', 'wide', 'അനൂപേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ പഞ്ചായത്ത് ലൈസൻസ് ആദ്യം എടുത്താൽ മതിയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെ അത് കിട്ടിയാലേ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് അപേക്ഷിക്കാൻ പറ്റൂ.'), ('A', 'A', 'ലൈസൻസിന്റെ കോപ്പി കൂടി ഷോപ്സ് ആക്ട് അപേക്ഷയിൽ വെക്കേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഈ ക്രമം തെറ്റിച്ചാൽ ലൈസൻസ് കിട്ടാൻ കാലതാമസം ഉണ്ടാകും.')],
 'ഈ വിവരം \nപ്രവാസി സുഹൃത്തിന്', topics.CTAS['kl'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾ ഈ ലൈസൻസ് ക്രമം അറിഞ്ഞിരിക്കണം. ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് പിന്നെ ഷോപ്സ് ആക്ട്. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='NRIs planning to start a business in Kerala must follow the correct licensing order. Local body licence first, then the Shops Act. Send this to a friend in the Gulf.',
 cap_mg='Nattil business thudangan plan cheyyunna pravasikal ee karyam sradhikkanam. Adhyam local body licence pinne Shops Act. Ee video avarkku ayachu kodukkuka.')

duo('lct055', 'new_shop', 'A', 'rooftop', '3 കാര്യം: \nപുതിയ കടയുടെ \nലൈസൻസ്', [('A', 'wide', 'ശ്യാമേ, പുതിയ കട തുടങ്ങുമ്പോൾ ആദ്യം ചെയ്യേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ആര്യേ, തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും നിർബന്ധം.'), ('A', 'A', 'കട തുടങ്ങി 60 ദിവസത്തിനുള്ളിൽ ഷോപ്സ് ആക്ട് ഓൺലൈനായി ചെയ്തിരിക്കണം.'), ('V', 'wide', 'ഓരോ വർഷവും ഇത് പുതുക്കണമെന്ന കാര്യവും മറക്കരുത്.')],
 'കട തുടങ്ങും മുമ്പ് \nഇത് നോക്കൂ', topics.CTAS['kl'][0], theme='tip',
 cap_ml='പുതിയ കട തുടങ്ങുന്നവർ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. പഞ്ചായത്ത് ലൈസൻസ്, ഷോപ്സ് ആക്ട്, പിന്നെ അത് പുതുക്കേണ്ട രീതിയും. ബിസിനസ് തുടങ്ങുന്നവർക്ക് ഇത് ഉപകാരപ്പെടും. കൂടുതൽ അറിയണോ?',
 cap_en='3 essential things for starting a new shop in Kerala. Local body licence, Shops Act registration, and its renewal rules. Want to know more about business setup?',
 cap_mg='Puthiya kada thudangunnavar arinjirikkenda 3 karyangal. Panchayat licence, Shops Act, pinne renewal. Business thudangunnavarkku ithu upakarapedum. Kooduthal ariyanamo?')

