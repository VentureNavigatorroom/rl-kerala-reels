# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd193', 'online_seller', 'B', 'home', 'കേരളത്തിന് പുറത്തേക്ക്\nഓൺലൈൻ വിൽപന നടത്തിയാൽ?', [('A', 'wide', 'അരുണേ, കൈത്തറി സാരികൾ മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് ഓൺലൈനായി അയക്കാൻ ഓർഡർ വന്നു.'), ('V', 'V', 'സ്നേഹേ, ടേൺഓവർ നോക്കാതെ GST എടുക്കേണ്ടി വരുമല്ലോ?'), ('A', 'A', 'അതെ, അന്തർസംസ്ഥാന ചരക്ക് വിൽപനയ്ക്ക് ആദ്യമേ GST വേണം.'), ('V', 'wide', 'നിയമം കൃത്യമായി അറിഞ്ഞ് വിൽപന തുടങ്ങാം.')],
 'കൃത്യമായ നിയമം അറിയാം\nസുരക്ഷിതമായി ബിസിനസ് ചെയ്യാം', topics.CTAS['gst'][1], theme='crm',
 cap_ml='കേരളത്തിന് പുറത്തേക്ക് ചരക്കുകൾ ഓൺലൈനായി വിൽക്കുമ്പോൾ ടേൺഓവർ പരിധി ബാധകമല്ല. ആദ്യ വിൽപനയ്ക്ക് മുൻപ് തന്നെ GST എടുക്കേണ്ടതുണ്ട്. നിങ്ങൾ മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ അയക്കാറുണ്ടോ?',
 cap_en='Selling goods inter-state online requires GST registration regardless of turnover limit. Make sure to comply before shipping out of state. Are you shipping products to other states?',
 cap_mg='Keralathinnu purathekku charakkukal online-ayi vilkkumbol turnover paridhi badhakamalla. Aadya vilpanaykku munp thanne GST edukkendathund. Ningal mattu samsthanangalilekku sadhanangal ayakkarundo?')

duo('gd194', 'service_pro', 'A', 'classroom', 'സേവനങ്ങൾ മാത്രം നൽകിയാൽ\nGST പരിധി എത്രയാണ്?', [('A', 'wide', 'ആദർശേ, ഗ്രാഫിക് ഡിസൈനിങ് സർവീസ് തുടങ്ങി, എപ്പോഴാണ് GST എടുക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ഒരു വർഷത്തെ ആകെ വരുമാനം 20 ലക്ഷം കഴിയുമ്പോൾ മാത്രം.'), ('A', 'A', 'മറ്റ് സംസ്ഥാനങ്ങളിലെ ക്ലയന്റുകൾക്ക് നൽകിയാലും ഈ പരിധി ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, സേവനങ്ങൾക്ക് 20 ലക്ഷം വരെ ഇളവുണ്ട്.')],
 'പരിധികൾ ശരിയായി മനസ്സിലാക്കൂ\nനേരത്തെ തയ്യാറെടുക്കൂ', topics.CTAS['gst'][1], theme='faq',
 cap_ml='സേവനങ്ങൾ നൽകുന്ന ബിസിനസുകൾക്ക് ഒരു വർഷത്തെ വരുമാനം 20 ലക്ഷം രൂപ കഴിയുമ്പോഴാണ് GST നിർബന്ധമാകുന്നത്. അന്തർസംസ്ഥാന സേനങ്ങൾക്കും ഈ പരിധി ബാധകമാണ്. നിങ്ങളുടെ സർവീസ് വരുമാനം എത്രയായി?',
 cap_en='For service providers, GST registration is required when annual aggregate turnover crosses 20 lakh. This threshold applies to inter-state services as well. Has your service turnover crossed the limit?',
 cap_mg='Services nalkunna business-ukalkku oru varshathe varumanam 20 lakh kazhiyumbolaanu GST nirbandhamakunnath. Inter-state services-num ee paridhi badhakamanu. Ningalude service varumanam ethrayayi?')

duo('gd196', 'new_company', 'B', 'library', 'കച്ചവടം കൂട്ടാൻ\nGST നിർബന്ധമാണോ?', [('A', 'wide', 'അനൂപേ, വലിയ കമ്പനികളിൽ നിന്ന് ഓർഡർ കിട്ടാൻ GST നമ്പർ ചോദിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ടേൺഓവർ പരിധി ആയില്ലെങ്കിലും വോളന്ററി രജിസ്ട്രേഷൻ എടുക്കാം.'), ('A', 'A', 'അപ്പോൾ ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് ആനുകൂല്യം കിട്ടുമോ?'), ('V', 'wide', 'കിട്ടും, B2B ബിസിനസിന് അത് വളരെ സഹായകരമാണ്.')],
 'ഈ വിവരം കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ', topics.CTAS['gst'][0], theme='new',
 cap_ml='വരുമാന പരിധി എത്തുന്നതിന് മുൻപും ബിസിനസ് ആവശ്യങ്ങൾക്കായി വോളന്ററിയായി GST രജിസ്ട്രേഷൻ എടുക്കാവുന്നതാണ്. B2B ക്ലയന്റുകൾക്ക് ഇൻവോയ്സ് നൽകാനും ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് ലഭിക്കാനും ഇത് സഹായിക്കും. പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='You can opt for voluntary GST registration even before reaching the threshold limits. This helps in serving B2B clients and claiming Input Tax Credit. Send this to a friend starting a shop.',
 cap_mg='Varumanaparidhi ethunnathinnu munpum business aavasyangaldayi voluntary-ayi GST registration edukkaavunnathanu. B2B clients-nalkano ITC labhikkano ithu sahayikkum. Puthiya kada thudangunna koottukaaranu ithu ayachukodukkoo.')

duo('gt197', 'trader', 'B', 'beach', '3 കാര്യം:\nGST എടുക്കുമ്പോൾ അറിയേണ്ടത്', [('A', 'wide', 'നിഖിലേ, സെയിൽസ് 40 ലക്ഷം കടന്നാൽ ചരക്ക് വ്യാപാരികൾക്ക് GST നിർബന്ധം.'), ('V', 'V', 'ദിവ്യേ, സാധനങ്ങൾ മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് വിറ്റാൽ ആദ്യമേ രജിസ്റ്റർ ചെയ്യണം.'), ('A', 'A', 'രജിസ്റ്റേഡ് റെന്റ് അഗ്രിമെന്റ് ഉണ്ടെങ്കിൽ ഓണറുടെ NOC ആവശ്യമില്ല.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കി വ്യാപാരം നടത്താം.')],
 'കൃത്യമായ നിയമങ്ങൾ പഠിക്കാം\nബിസിനസ് സുരക്ഷിതമാക്കാം', topics.CTAS['gst'][1], theme='tip',
 cap_ml='വ്യാപാരം തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന GST കാര്യങ്ങൾ ഇതാ. പരിധികളും രേഖകളും മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് വൈകൽ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസിന് GST ആവശ്യമാണോ?',
 cap_en='Here are 3 key GST points to know before starting a trade business. Understanding turnover limits and document rules early helps avoid hassle. Is GST required for your business?',
 cap_mg='Vyaaparam thudangumbol ശ്രദ്ധിക്കേണ്ട 3 pradhana GST karyangal ithaanu. Paradhikalum rekhakalum munkootti manassilaakkuka. Ningalude business-nnu GST aavasyamano?')
