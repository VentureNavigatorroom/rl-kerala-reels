# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd250', 'trader', 'B', 'office', 'GST രജിസ്ട്രേഷൻ\nഎപ്പോൾ വേണം?', [('A', 'wide', 'രാഹുലേ, സേവന ബിസിനസിൽ GST രജിസ്ട്രേഷൻ 20 ലക്ഷം ടേൺഓവർ വരെ വേണ്ട.'), ('V', 'V', 'നേഹ, ഉൽപ്പന്നങ്ങളുടെ കച്ചവടമാണെങ്കിലോ, അതിനും ഈ പരിധി തന്നെയാണോ?'), ('A', 'A', 'ഉൽപ്പന്നങ്ങൾക്ക് വർഷത്തിൽ 40 ലക്ഷം ടേൺഓവർ വരെ ഒഴിവാക്കലുണ്ട്.'), ('V', 'wide', 'കൃത്യമായ പരിധി മനസ്സിലാക്കി ബിസിനസ്സ് സുരക്ഷിതമാക്കൂ.')],
 'പരിധി അറിഞ്ഞ്\nബിസിനസ് ചെയ്യാം', topics.CTAS['gst'][1], theme='faq',
 cap_ml='കേരളത്തിൽ സേവനങ്ങൾക്ക് 20 ലക്ഷവും ഉൽപ്പന്നങ്ങൾക്ക് 40 ലക്ഷവുമാണ് ടേൺഓവർ പരിധി. ഈ പരിധി കഴിയുമ്പോൾ മാത്രമാണ് രജിസ്ട്രേഷൻ നിർബന്ധമാകുന്നത്. നിങ്ങളുടെ ടേൺഓവർ പരിധി എത്രയാണെന്ന് അറിയാമോ?',
 cap_en='GST registration limit in Kerala is 20 lakh turnover for services and 40 lakh for goods. Registration is mandatory only after crossing this threshold. Do you know your turnover limit?',
 cap_mg='Keralathil servicukalkku 20 lakhavum uthpadanangalkk 40 lakhavum aanu turnover limit. Ee limit kazhiyumbol mathramaanu registration nirthandhamakunnath. Ningalude turnover limit ethrayanenn ariyamo?')

duo('gd251', 'nri_business', 'B', 'rooftop', 'ഗൾഫിൽ നിന്ന് നാട്ടിൽ\nബിസിനസ് തുടങ്ങുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, നാട്ടിലെ ബിസിനസിന് വാടകക്കരാർ ഉണ്ടെങ്കിൽ കെട്ടിട ഉടമയുടെ NOC വേണോ?'), ('V', 'V', 'ആര്യേ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ ഉടമയുടെ NOC ആവശ്യമില്ല.'), ('A', 'A', 'വാടകക്കരാർ മാത്രം മതിയാകും എന്ന് ഗവൺമെന്റ് സർക്കുലർ ഉണ്ട്.'), ('V', 'wide', 'നിയമപരമായ രേഖകൾ മാത്രം നൽകിയാൽ മതിയെന്ന് ഓർക്കുക.')],
 'നാട്ടിൽ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ GST രജിസ്ട്രേഷന് കെട്ടിട ഉടമയുടെ NOC ആവശ്യമില്ല. അധിക രേഖകൾ ഓഫീസർമാർ ആവശ്യപ്പെടാൻ പാടില്ല. നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='A registered rent agreement alone is enough proof for GST registration, and owner NOC is not required. Officers cannot ask for extra documents. Send this to a friend planning to start a business back home.',
 cap_mg='Register cheytha vadakakkaraar undengil GST registrationu landlord NOC aavashyamilla. Adhika rekhakal officer maar chodhikkan paadilla. Nattil business thudangan aagrahikkunna koottukaaranu ithu ayachu kodukkoo.')

duo('gd252', 'online_seller', 'B', 'home', 'കേരളത്തിനുള്ളിൽ മാത്രം\nഓൺലൈൻ സെയിൽ ചെയ്താൽ', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ആദ്യ ദിനം തന്നെ GST എടുക്കണോ?'), ('V', 'V', 'സ്നേഹേ, കേരളത്തിനുള്ളിൽ മാത്രം വിൽക്കുന്നവർക്ക് PAN അധിഷ്ഠിത നമ്പർ ഉപയോഗിക്കാം.'), ('A', 'A', 'വാർഷിക വരുമാന പരിധി കടക്കാത്തവർക്ക് പോർട്ടൽ സപ്പോർട്ട് ഉണ്ടെങ്കിൽ മതി.'), ('V', 'wide', 'ശരിയായ നിയമം അറിഞ്ഞ് ഓൺലൈൻ ബിസിനസ് തുടങ്ങാം.')],
 'ശരിയായ നിയമം\nതുണയാകും', topics.CTAS['gst'][0], theme='new',
 cap_ml='കേരളത്തിനുള്ളിൽ മാത്രം ഓൺലൈനായി വിൽക്കുന്നവർക്ക് ടേൺഓവർ പരിധിക്ക് താഴെയാണെങ്കിൽ PAN അധിഷ്ഠിത എൻറോൾമെന്റ് ഉപയോഗിക്കാം. ഇ-കോമേഴ്സ് പോർട്ടൽ ഇത് പിന്തുണയ്ക്കണം. നിങ്ങളുടെ ഓൺലൈൻ ബിസിനസ് ഏത് സംസ്ഥാനങ്ങളിലാണ്?',
 cap_en='Sellers selling only within Kerala below turnover limit can use PAN based enrolment if supported by the marketplace platform. Are you selling online within the state?',
 cap_mg='Keralathinnullil mathram online aayi vilkkunnavarkku turnover limitinnu thazheyanengil PAN adhishtitha enrolment upayogikkam. E-commerce portal ithu support cheyyanam. Ningalude online business ethu samsthanangalilaanu?')

duo('gd253', 'new_company', 'A', 'metro', 'GST അപേക്ഷയിൽ\nസംശയം വന്നാൽ', [('A', 'wide', 'കിരണേ, GST അപേക്ഷയിൽ ഓഫീസർ REG-03 നോട്ടീസ് അയച്ചാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'അഞ്ജലീ, ഏഴ് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ REG-04 വഴി മറുപടി നൽകണം.'), ('A', 'A', 'പേര്, മൊബൈൽ, ഇമെയിൽ എന്നിവ ഇതിലൂടെ മാറ്റാൻ കഴിയില്ല.'), ('V', 'wide', 'സമയബന്ധിതമായി മറുപടി നൽകി തടസ്സങ്ങൾ ഒഴിവാക്കൂ.')],
 'സമയത്തിന് മറുപടി\nപ്രധാനം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST അപേക്ഷയിൽ ഓഫീസർ നോട്ടീസ് നൽകിയാൽ REG-04 വഴി 7 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം. വൈകിയാൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ അപേക്ഷയിൽ എന്തെങ്കിലും അന്വേഷണം വന്നിട്ടുണ്ടോ?',
 cap_en='If a query notice REG-03 is issued for a GST application, reply via REG-04 within 7 working days. Delayed replies may lead to rejection. Have you received any query on your GST application?',
 cap_mg='GST apekshayil officer notice nalkiyal REG-04 vazhi 7 praverthi dhivasathinnullil marupadi nalkanam. Vaikiyal apeksha nirasikkappadam. Ningalude apekshayil endhengilum anveshanam vannittundo?')

duo('gd254', 'service_pro', 'A', 'beach', 'വിൽപ്പനയില്ലാത്ത\nമാസങ്ങളിൽ GST റിട്ടേൺ', [('A', 'wide', 'നിഖിലേ, കച്ചവടം ഇല്ലാത്ത മാസങ്ങളിൽ GSTR-3B ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, വിൽപ്പന ഇല്ലെങ്കിലും കൃത്യമായി നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('A', 'A', 'വൈകിയാൽ ഓരോ ദിവസത്തിനും പിഴ തുക നൽകേണ്ടി വരും.'), ('V', 'wide', 'നിൽ റിട്ടേൺ സമയത്ത് ഫയൽ ചെയ്ത് പിഴ ഒഴിവാക്കൂ.')],
 'കൃത്യമായ ഫയലിംഗ്\nസുരക്ഷിതം', topics.CTAS['gst'][0], theme='new',
 cap_ml='കച്ചവടം അല്ലെങ്കിൽ വിൽപ്പന ഇല്ലാത്ത മാസങ്ങളിലും GST നിൽ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതാണ്. വൈകുന്ന ഓരോ ദിവസത്തിനും ലേറ്റ് ഫീ നൽകേണ്ടി വരും. നിങ്ങൾ എല്ലാ മാസവും റിട്ടേൺ കൃത്യമായി ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en='Even during months with no sales or turnover, filing nil GSTR-3B returns is mandatory. Late filing attracts daily late fees. Do you file your returns on time every month?',
 cap_mg='Kachavadam allengil vilppana illatha maasangalilum GST nil return file cheyyendhadhanu. Vaikunna oro dhivasathinum late fee nalkendi varum. Ningal ella maasavum return krithyamayi file cheyyaarundo?')

duo('gd255', 'trader', 'A', 'gym', 'GST എടുക്കാതിരുന്നാൽ\nവരാവുന്ന പിഴ', [('A', 'wide', 'ജസ്റ്റിനേ, സമയത്തിന് GST രജിസ്ട്രേഷൻ എടുത്തില്ലെങ്കിൽ എന്താണ് സംഭവിക്കുക?'), ('V', 'V', 'റിയാ, ബാധ്യതയുള്ള നികുതിയും പതിനെട്ട് ശതമാനം പലിശയും പിഴയും വരും.'), ('A', 'A', 'അടയ്ക്കാനുള്ള നികുതിയുടെ പത്ത് ശതമാനമോ നിർദ്ദിഷ്ട പിഴയോ നൽകേണ്ടിവരും.'), ('V', 'wide', 'കൃത്യസമയത്ത് രജിസ്ട്രേഷൻ എടുത്ത് പ്രശ്നങ്ങൾ ഒഴിവാക്കൂ.')],
 'നിയമങ്ങൾ പാലിക്കാം\nസുരക്ഷിതരാകാം', topics.CTAS['gst'][0], theme='crm',
 cap_ml='നിയമപരമായി രജിസ്ട്രേഷൻ എടുക്കേണ്ട സമയത്ത് എടുത്തില്ലെങ്കിൽ നികുതിയും 18 ശതമാനം പലിശയും പിഴയും നൽകേണ്ടി വരും. നിർബന്ധിത പരിധി എത്തുമ്പോൾ തന്നെ രജിസ്റ്റർ ചെയ്യാൻ ശ്രദ്ധിക്കുക. നിങ്ങളുടെ ബിസിനസ്സ് രജിസ്ട്രേഷൻ പൂർത്തിയായതാണോ?',
 cap_en='Failing to register for GST when mandatory results in tax payment along with 18 percent interest and penalties. Ensure timely registration once turnover threshold is met. Is your business registration completed?',
 cap_mg='Niyama paramayi registration edukkenda samayathu eduthillengil nikuthiyum 18 percent palishayum pilayum nalkendi varum. Nirthandhitha paridhi ethumbol thanne register cheyyan shraddhikkuka. Ningalude business registration poorthiyayathano?')
