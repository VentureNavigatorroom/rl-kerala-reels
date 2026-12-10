# kl: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd037', 'town_business', 'A', 'metro', 'ടൗണിലെ കടകൾക്ക്\nപഴയ പഞ്ചായത്ത് ലൈസൻസ്\nമാത്രം പോരാ', [('A', 'wide', 'കിരണേ, നമ്മുടെ പുതിയ ഷോപ്പിന് പഞ്ചായത്ത് ലൈസൻസ് കിട്ടിയിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇത് നഗരസഭ പരിധിയിലല്ലേ? അപ്പോൾ K-SMART വഴി എടുക്കണ്ടേ?'), ('A', 'A', 'അതെന്താണ് സംഭവം? തദ്ദേശ സ്ഥാപനങ്ങളുടെ ഓൺലൈൻ പോർട്ടൽ ആണോ?'), ('V', 'wide', 'അതെ, നഗരങ്ങളിലെ ലൈസൻസ് സേവനങ്ങൾ ഇപ്പോൾ അതിലൂടെയാണ്.')],
 'നഗരങ്ങളിലെ ലൈസൻസിന്\nK-SMART നോക്കൂ', topics.CTAS['kl'][1], theme='new',
 cap_ml='നഗരസഭ പരിധിയിലുള്ള ബിസിനസുകൾക്ക് ഇപ്പോൾ ലൈസൻസ് നടപടികൾ എളുപ്പമാണ്. K-SMART പോർട്ടൽ വഴി കാര്യങ്ങൾ വേഗത്തിൽ നടക്കും. നിങ്ങളുടെ തദ്ദേശ സ്ഥാപനം മാറിയോ എന്ന് പരിശോധിച്ചോ?',
 cap_en='K-SMART is the online portal for local body services in Kerala municipalities and corporations. Ensure your business license is processed through the right portal. Have you checked your local body status?',
 cap_mg='Nagarasabha paridiyile businessukalkku ippo license nadapadikal eluppamanu. K-SMART portal vazhi karyangal vegathil nadakkum. Ningalude thadesha sthapannm mariyo ennu parishodhicho?')

duo('lcd038', 'no_staff_shop', 'A', 'beach', 'ഒറ്റയ്ക്ക് നടത്തുന്ന കടയ്ക്ക്\nഷോപ്സ് ആക്ട്\nരജിസ്ട്രേഷൻ വേണോ?', [('A', 'wide', 'നിഖിലേ, ഞാൻ ഒറ്റയ്ക്കാണ് കട നടത്തുന്നത്, എനിക്ക് സ്റ്റാഫ് ആരുമില്ല.'), ('V', 'V', 'ദിവ്യേ, സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'അത് ഓൺലൈനായി ലേബർ കമ്മീഷണറേറ്റ് പോർട്ടൽ വഴി എടുക്കാം.'), ('V', 'wide', 'തുടങ്ങി അറുപത് ദിവസത്തിനുള്ളിൽ ഇത് ചെയ്തിരിക്കണം.')],
 'സ്റ്റാഫ് ഇല്ലെങ്കിലും\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='കേരളത്തിൽ കട തുടങ്ങുന്നവർ സ്റ്റാഫ് ഉണ്ടെങ്കിലും ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. ബിസിനസ് തുടങ്ങി 60 ദിവസത്തിനുള്ളിൽ ഇത് ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ രജിസ്ട്രേഷൻ പൂർത്തിയാണോ?',
 cap_en='Every shop in Kerala must register under the Shops and Commercial Establishments Act within 60 days of starting, even with no employees. Is your shop registered online?',
 cap_mg='Keralathil kada thudangunnavar staff undengilum illengilum Shops Act registration edukkanam. Business thudangi 60 divasathinullil ithu cheyyendathundu. Ningalude registration poorthiyano?')

duo('lcd039', 'new_shop', 'B', 'office', 'ആദ്യം ഏത് ലൈസൻസ്?\nതെറ്റായ ക്രമം\nപണി തരും', [('A', 'wide', 'രാഹുലേ, ഷോപ്സ് ആക്ട് അപേക്ഷിക്കാൻ നോക്കിയപ്പോൾ റിജക്റ്റ് ആയി.'), ('V', 'V', 'നേഹ, പഞ്ചായത്ത് ലൈസൻസ് കോപ്പി കൂടെ വെച്ചിരുന്നോ?'), ('A', 'A', 'ഇല്ല, ഞാൻ വിചാരിച്ചത് രണ്ടും ഒരേസമയം ചെയ്യാമെന്നാണ്.'), ('V', 'wide', 'ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് എടുത്തിട്ട് വേണം ഇതിന് വയ്ക്കാൻ.')],
 'പഞ്ചായത്ത് ലൈസൻസ്\nആദ്യം എടുക്കുക', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ബിസിനസ് ലൈസൻസുകൾ എടുക്കുമ്പോൾ കൃത്യമായ ഒരു ക്രമമുണ്ട്. പഞ്ചായത്ത് അല്ലെങ്കിൽ നഗരസഭ ലൈസൻസ് കിട്ടിയ ശേഷം മാത്രമേ ഷോപ്സ് ആക്ട് അപേക്ഷിക്കാൻ കഴിയൂ. നിങ്ങൾ ഈ ക്രമം പാലിച്ചോ?',
 cap_en='There is a specific order for business licenses in Kerala. You need the local body license copy to apply for the Shops Act registration. Did you follow this order?',
 cap_mg='Business licensukal edukkumbol krithyamaya oru kramamundu. Panchayat allengil nagarasabha license kittiaya shesham mathrame Shops Act apekshikkan kazhiyu. Ningal ee kramam palicho?')

duo('lcd040', 'salaried_staff_kl', 'B', 'classroom', 'സാലറിയിൽ നിന്ന്\nപിടിക്കുന്ന ഈ ടാക്സ്\nഇൻകം ടാക്സ് അല്ല', [('A', 'wide', 'ആദർശേ, എന്റെ ശമ്പളത്തിൽ നിന്ന് ലോക്കൽ ബോഡി ടാക്സ് പിടിക്കുന്നുണ്ട്.'), ('V', 'V', 'നിമ്മീ, അത് പ്രൊഫഷണൽ ടാക്സ് ആണ്, വർഷം പരമാവധി രണ്ടായിരത്തി അഞ്ഞൂറ്.'), ('A', 'A', 'ഇത് ഇൻകം ടാക്സ് പോലെ കേന്ദ്ര സർക്കാരിന് ഉള്ളതാണോ?'), ('V', 'wide', 'അല്ല, ഇത് തൊഴിലുടമ വഴി തദ്ദേശ സ്ഥാപനത്തിലേക്കാണ് പോകുന്നത്.')],
 'പ്രൊഫഷണൽ ടാക്സ്\nതദ്ദേശ സ്ഥാപനത്തിനാണ്', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് തൊഴിലുടമ പിടിക്കുന്ന പ്രൊഫഷണൽ ടാക്സ് തദ്ദേശ സ്ഥാപനത്തിലേക്കുള്ളതാണ്. ഇത് ഇൻകം ടാക്സിൽ നിന്ന് വ്യത്യസ്തമാണ്. നിങ്ങളുടെ സാലറി സ്ലിപ്പിൽ ഇത് കാണാറുണ്ടോ?',
 cap_en='Professional tax is collected by the local body and deducted by the employer, with a maximum limit of Rs 2,500 per year. It is different from income tax. Is this deducted from your salary?',
 cap_mg='Salaryil ninnu thozhiludama pidikkunna Professional Tax thadesha sthapannathilekkullanu. Ithu income taxil ninnu vyathyasthamanu. Ningalude salary slippil ithu kanarundo?')

duo('lcd041', 'new_shop', 'B', 'home', 'ഷോപ്സ് ആക്ട് പുതുക്കാൻ\nഅവസാന തീയതി വരെ\nകാത്തിരിക്കല്ലേ', [('A', 'wide', 'അരുണേ, സർട്ടിഫിക്കറ്റ് കാലാവധി തീരാൻ രണ്ട് ദിവസമേയുള്ളൂ, ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, തീരുന്നതിന് മുപ്പത് ദിവസം മുമ്പെങ്കിലും LCAS വഴി അപേക്ഷിക്കണം.'), ('A', 'A', 'അങ്ങനെ ചെയ്താൽ ഓട്ടോമാറ്റിക് ആയി പുതുക്കി കിട്ടുമോ?'), ('V', 'wide', 'അതെ, കൃത്യസമയത്ത് അപേക്ഷിച്ചാൽ പുതുക്കൽ എളുപ്പമാകും.')],
 'മുപ്പത് ദിവസം മുമ്പ്\nഓൺലൈനായി പുതുക്കാം', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ കാലാവധി തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും പുതുക്കാൻ അപേക്ഷിക്കണം. LCAS പോർട്ടൽ വഴി ഇത് ഓൺലൈനായി ചെയ്യാം. നിങ്ങളുടെ സർട്ടിഫിക്കറ്റിലെ തീയതി ശ്രദ്ധിച്ചോ?',
 cap_en="Apply for Shops Act renewal at least 30 days before expiry on the LCAS portal for automatic renewal. Don't wait until the last date. Have you checked your certificate's expiry date?",
 cap_mg='Shops Act registration kalavadhi theerunnathin 30 divasam mumbengilum puthukkan apekshikkanam. LCAS portal vazhi ithu online ayi cheyyam. Ningalude certificatila theeyathi shraddhicho?')

duo('lcd042', 'town_business', 'A', 'rooftop', 'ഗൾഫിലുള്ള സഹോദരന്\nനാട്ടിൽ കട തുടങ്ങാൻ\nഈ കാര്യം അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ശ്യാമേ, നാട്ടിൽ പുതിയ ഷോപ്പ് തുടങ്ങാൻ ലൈസൻസ് ഓൺലൈനായി എടുക്കാമോ?'), ('V', 'V', 'ആര്യേ, തീർച്ചയായും, ഗ്രാമങ്ങളിൽ പഞ്ചായത്ത് വഴിയും ടൗണിൽ K-SMART വഴിയും ചെയ്യാം.'), ('A', 'A', 'ഷോപ്സ് ആക്ട് കൂടെ വേണമെന്ന് കേട്ടിട്ടുണ്ട്, അത് സത്യമാണോ?'), ('V', 'wide', 'അതെ, ലേബർ ഡിപ്പാർട്ട്മെന്റിന്റെ ഓൺലൈൻ പോർട്ടൽ വഴി അതും എടുക്കണം.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന\nസഹോദരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['kl'][1], theme='new',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസികൾക്ക് ലൈസൻസ് നടപടികൾ ഇപ്പോൾ എളുപ്പമാണ്. ഈ വിവരങ്ങൾ നാട്ടിൽ കട തുടങ്ങുന്ന നിങ്ങളുടെ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Starting a business in Kerala is easier with online licensing through K-SMART and LCAS. Send this information to your brother who is planning to start a shop back home.',
 cap_mg='Nattil business thudangan agrahikkunna pravasikalkku license nadapadikal ippo eluppamanu. Ee vivarangal nattil kada thudangunna ningalude sahodaranu ayachu kodukkoo.')

duo('lct043', 'home_office', 'B', 'library', '3 കാര്യം:\nകേരളത്തിൽ ഓഫീസ്\nതുടങ്ങുന്നവർ അറിയാൻ', [('A', 'wide', 'അനൂപേ, ഓഫീസ് തുടങ്ങുമ്പോൾ ജിഎസ്ടി എടുത്താൽ മാത്രം മതിയോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പോരാ, ആദ്യം തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് എടുക്കണം.'), ('A', 'A', 'പിന്നെ അറുപത് ദിവസത്തിനുള്ളിൽ ഷോപ്സ് ആക്ട് രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'ഓരോ വർഷവും ഇത് കൃത്യമായി പുതുക്കാനും മറക്കരുത്.')],
 'ഓഫീസുകൾക്കും ഷോപ്സ്\nആക്ട് ബാധകമാണ്', topics.CTAS['kl'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ഓഫീസ് തുടങ്ങുന്നവർ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. ലോക്കൽ ബോഡി ലൈസൻസും ഷോപ്സ് ആക്ടും നിർബന്ധമാണ്. നിങ്ങളുടെ ഓഫീസ് രേഖകൾ കൃത്യമാണോ?',
 cap_en='3 essential points for starting an office in Kerala: Get the local body license first, register for Shops Act within 60 days, and renew it annually. Is your office compliance up to date?',
 cap_mg='Keralathil office thudangunnavar shraddhikkenda 3 pradhana karyangal ivayanu. Local body licensum Shops Actum nirbandhamanu. Ningalude office rekhakal krithyamano?')

toon('lcx17', 'town_business', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'കട ടൗണിലേക്ക് മാറ്റിയോ?\nകെ-സ്മാർട്ട് വഴി\nഅപേക്ഷിക്കാം!', [('A', 'അപ്പൂപ്പൻ പറഞ്ഞതുപോലെ ടൗണിലെ പുതിയ കടയിലേക്ക് ലൈസൻസ് മാറ്റണം.'), ('B', 'ബിനുവേ, ടൗണിലെ കാര്യങ്ങൾക്ക് ഇപ്പോൾ കെ-സ്മാർട്ട് എന്ന പോർട്ടലുണ്ട്.'), ('C', 'അതെന്താണ് അപ്പൂപ്പൻ ഈ കെ-സ്മാർട്ട് എന്ന് പറയുന്നത്?'), ('B', 'മുനിസിപ്പാലിറ്റിയിലും കോർപ്പറേഷനിലും സേവനങ്ങൾ ഓൺലൈനായി നൽകുന്ന സംവിധാനമാണത്.')],
 {'title': 'കെ-സ്മാർട്ട് അറിയാം', 'rows': [('ഉദ്ദേശ്യം', 'ഓൺലൈൻ സേവനങ്ങൾ'), ('സ്ഥലം', 'മുനിസിപ്പാലിറ്റി / കോർപ്പറേഷൻ'), ('നേട്ടം', 'ഓഫീസ് സന്ദർശനം വേണ്ട')], 'total': ('സേവനം', 'വേഗത്തിൽ ലഭ്യമാകും')},
 ['കെ-സ്മാർട്ട് എന്നത് നഗരസഭകളിലെ സേവനങ്ങൾക്കുള്ള ഓൺലൈൻ പോർട്ടലാണ്.', 'ലൈസൻസ് അപേക്ഷകളും പുതുക്കലും ഇതിലൂടെ എളുപ്പത്തിൽ ചെയ്യാം.'],
 'നഗരസഭകളിലെ ബിസിനസ് ലൈസൻസ് ഇനി\nകെ-സ്മാർട്ട് പോർട്ടൽ വഴി ലളിതമായി നേടാം.', topics.CTAS['kl'][1], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=17, next='അടുത്ത എപ്പിസോഡിൽ ഷോപ്സ് ആക്ട് സൈറ്റിനെ കുറിച്ച്!', scene='shop', theme='new',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 17: ടൗണിൽ ബിസിനസ് തുടങ്ങുന്നവർക്ക് കെ-സ്മാർട്ട് വഴി ലൈസൻസ് നടപടികൾ ലളിതമാക്കാം. എന്താണ് ഈ പോർട്ടൽ? കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ. അടുത്ത എപ്പിസോഡിനായി ഫോളോ ചെയ്യൂ!',
 cap_en="Binu's New Shop, episode 17: K-SMART makes licensing easy for businesses in municipalities and corporations. What is this portal? Watch to learn more. Follow for the next episode!",
 cap_mg='Binuvinte Puthiya Kada, episode 17: Townil business thudangunnavarkk K-SMART vazhi licence nadapadikal lalithamaakkam. Enthanu ee portal? Kooduthal ariyan video kanoo. Next episodinayi follow cheyyoo!')

toon('lcx18', 'new_shop', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'ഷോപ്സ് ആക്ട് അപേക്ഷിക്കാൻ\nഎൽ.സി.എ.എസ്\nസൈറ്റ് അറിയാമോ?', [('A', 'അപ്പൂപ്പൻ പറഞ്ഞ ലൈസൻസ് കിട്ടി, ഇനി ഷോപ്സ് ആക്ട് മാറ്റണം.'), ('B', 'അതിനായി നീ എൽ.സി.എ.എസ് എന്ന ഓൺലൈൻ പോർട്ടൽ ഉപയോഗിക്കണം.'), ('C', 'അത് ലേബർ ഡിപ്പാർട്ട്മെന്റിന്റെ സൈറ്റാണോ അപ്പൂപ്പൻ?'), ('B', 'അതെ സൽമേ, ലേബർ കമ്മീഷണറേറ്റ് ഓട്ടോമേഷൻ സിസ്റ്റം വഴിയാണ് അപേക്ഷിക്കേണ്ടത്.')],
 {'title': 'എന്താണ് എൽ.സി.എ.എസ്?', 'rows': [('പൂർണ്ണരൂപം', 'ലേബർ കമ്മീഷണറേറ്റ് ഓട്ടോമേഷൻ സിസ്റ്റം'), ('ഉപയോഗം', 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ'), ('രീതി', 'പൂർണ്ണമായും ഓൺലൈൻ')], 'total': ('പോർട്ടൽ', 'രജിസ്ട്രേഷൻ എളുപ്പമാക്കുന്നു')},
 ['ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പുതുക്കലും എൽ.സി.എ.എസ് പോർട്ടൽ വഴി ചെയ്യാം.', 'ലേബർ കമ്മീഷണറേറ്റിന്റെ ഔദ്യോഗിക ഓൺലൈൻ സംവിധാനമാണിത്.'],
 'ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റിനായി എൽ.സി.എ.എസ്\nപോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കാം.', topics.CTAS['kl'][0], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=18, next='അടുത്ത എപ്പിസോഡിൽ ഷോപ്സ് ആക്ട് പുതുക്കുന്നതിലെ ഒരു എളുപ്പവഴി!', scene='shop', theme='new',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 18: ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനായി ഉപയോഗിക്കേണ്ട എൽ.സി.എ.എസ് പോർട്ടലിനെ കുറിച്ചാണ് ഈ എപ്പിസോഡ്. എങ്ങനെയാണ് അപേക്ഷിക്കേണ്ടത്? കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ. അടുത്ത എപ്പിസോഡിനായി ഫോളോ ചെയ്യൂ!',
 cap_en="Binu's New Shop, episode 18: This episode explains the LCAS portal used for Shops Act registration. How to apply online? Watch to learn more. Follow for the next episode!",
 cap_mg='Binuvinte Puthiya Kada, episode 18: Shops Act registrationayi upayogikkenda LCAS portaline kurichanu ee episode. Enganeyanu apekshikkendath? Kooduthal ariyan video kanoo. Next episodinayi follow cheyyoo!')

