# gst: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd157', 'online_seller', 'A', 'office', 'അമസോണിൽ ആദ്യ വിറ്റു, GST ഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ അമസോണിൽ ആദ്യ ഓർഡർ ചെയ്തു, GST രജിസ്റ്റർ ചെയ്തില്ല.'), ('V', 'V', 'നേഹ, അത്\u200cക്കെന്ത് പ്രശ്നം?'), ('A', 'A', 'മാർക്കറ്റ്പ്ലേസ്\u200cക്ക്\u200c PAN‑ആധാരമുള്ള രജിസ്\u200cട്രേഷൻ ഉപയോഗിക്കാം, കേരളത്തിൽ മാത്രം വിറ്റാൽ.'), ('V', 'wide', 'പെരുമാറ്റം മാറി, പിഴ ഒഴിവാക്കി!')],
 'പെരുമാറ്റം മാറ്റുക\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='അമസോണിൽ ആദ്യ വിറ്റു, GST ആവശ്യമോ? മാർക്കറ്റ്പ്ലേസ്\u200c PAN‑എൻറ്രോൾ ഉപയോഗിച്ച് എളുപ്പം. നിങ്ങൾക്ക് എന്താണ് തോന്നുന്നത്?',
 cap_en='First Amazon sale, need GST? Use PAN‑based enrolment for Kerala‑only sales. What do you think?',
 cap_mg='Amazon il first sale, GST venamo? PAN based enrolment use cheyyam Kerala only salesinu. Ningalude abhiprayam?')

duo('gd158', 'trader', 'B', 'rooftop', '40 ലക്ഷം വിൽപ്പന, GST ഇല്ലേ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ കടയുടെ വാർഷികം 45 ലക്ഷം, പക്ഷേ GST രജിസ്ട്രേഷൻ ഇല്ല.'), ('V', 'V', 'ആര്യേ, അപ്പോൾ എന്തു ചെയ്യും?'), ('A', 'A', 'വസ്തുക്കൾ 40 ലക്ഷം കടന്ന്, രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇപ്പൊൾ തന്നെ ചെയ്യൂ, പിഴ ഒഴിവാക്കൂ.')],
 'ഇപ്പൊൾ തന്നെ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വാർഷികം 45 ലക്ഷം, GST ഇല്ലാതെ? 40 ലക്ഷം കടന്ന് രജിസ്ട്രേഷൻ നിർബന്ധം. നിങ്ങൾ എന്തു ചെയ്യും?',
 cap_en='Annual turnover 45 lakh, no GST? Over 40 lakh requires registration. What will you do?',
 cap_mg='Annual turnover 45 lakh, GST illa? Over 40 lakh registration required. Ningal enth cheyyum?')

duo('gd159', 'service_pro', 'B', 'library', 'സേവന ബിസിനസ് 18 ലക്ഷം, GST ആവശ്യമോ?', [('A', 'wide', 'അനൂപേ, ഞാൻ കൺസൾട്ടിംഗ് സേവനങ്ങൾ നൽകുന്നു, വാർഷികം 18 ലക്ഷം.'), ('V', 'V', 'ഗ്രീഷ്മേ, GST വേണ്ടതാണോ?'), ('A', 'A', 'ഇന്റർ‑സ്റ്റേറ്റ് സേവനങ്ങൾ 20 ലക്ഷം വരെ ഒഴിവാണ്, അതിനാൽ ഇപ്പോൾ രജിസ്റ്റർ ആവശ്യമില്ല.'), ('V', 'wide', 'വരുമാനം വർധിച്ചാൽ, ഉടൻ രജിസ്റ്റർ ചെയ്യൂ.')],
 'വളരെ ലളിതം\nഅവസാനം ശ്രദ്ധിക്കുക', topics.CTAS['gst'][0], theme='new',
 cap_ml='വാർഷികം 18 ലക്ഷം, സേവനങ്ങൾ, GST വേണ്ടേ? ഇന്റർ‑സ്റ്റേറ്റ് സേവനങ്ങൾ 20 ലക്ഷം വരെ ഒഴിവാണ്. നിങ്ങളുടെ അഭിപ്രായം?',
 cap_en="Turnover 18 lakh, services, need GST? Inter‑state services exempt up to 20 lakh. What's your view?",
 cap_mg='Turnover 18 lakh, services, GST venamo? Inter state services exempt up to 20 lakh. Ningalude abhiprayam?')

duo('gd160', 'new_company', 'A', 'classroom', 'കമ്പനി തുടങ്ങാൻ, GST ഡോക്യുമെന്റ് എന്ത്?', [('A', 'wide', 'ആദർശേ, പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് സ്ഥാപിക്കാൻ, GST ഫയലുകൾ ഇല്ല.'), ('V', 'V', 'നിമ്മീ, എന്താണ് ആവശ്യമായ രേഖകൾ?'), ('A', 'A', 'PAN, അഡ്ഹാർ, ഫോട്ടോ, വിലാസം (റജിസ്റ്റേർഡ് കരാർ), ബാങ്ക് പ്രൂഫ്\u200c മാത്രം.'), ('V', 'wide', 'ഇവ മാത്രം, പ്രക്രിയ സിമ്പിൾ!')],
 'പേപ്പർവർക്കു ഭയം ഇല്ല\nഇപ്പൊൾ തുടങ്ങൂ', topics.CTAS['gst'][1], theme='crm',
 cap_ml='പുതിയ കമ്പനി, GST ഫയലുകൾ ഇല്ല. ആവശ്യമായ രേഖകൾ PAN, അഡ്ഹാർ, ഫോട്ടോ, വിലാസം, ബാങ്ക് പ്രൂഫ്. ഇത് സിമ്പിൾ ആണോ?',
 cap_en='New company, no GST files. Needed docs: PAN, Aadhaar, photo, address proof, bank proof. Is it simple?',
 cap_mg='Puthiya company, GST files illa. Required docs: PAN, Aadhaar, photo, address proof, bank proof. Simple aano?')

toon('gx15', 'online_seller', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'സേവനങ്ങൾ മാത്രം.\nമറ്റ് സംസ്ഥാനങ്ങളിൽ വൽപ്പന.\nGST വേണോ?', [('A', 'അപ്പൂപ്പച്ചാ, മറ്റ് സംസ്ഥാനങ്ങളിലെ ആളുകൾക്ക് ഡിസൈനിംഗ് സേവനങ്ങൾ നൽകാൻ GST നിർബന്ധമാണോ?'), ('B', 'അമൽ, സർവീസുകൾ മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് നൽകിയാലും ഇരുപത് ലക്ഷം വരെ GST ഇളവുണ്ട്.'), ('A', 'അപ്പോൾ ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോഴാണോ ആദ്യ വിൽപ്പന മുതലേ രജിസ്ട്രേഷൻ വേണം എന്ന് പറയുന്നത്?'), ('B', 'അതെ, മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ പരിധിയില്ലാതെ GST വേണം.')],
 {'title': 'മറ്റ് സംസ്ഥാനങ്ങളിലെ സേവനങ്ങൾ', 'rows': [('സേവനങ്ങൾക്ക് പരിധി', 'ഇരുപത് ലക്ഷം വരെ ഇളവ്'), ('സാധനങ്ങൾ വിൽക്കുമ്പോൾ', 'ആദ്യ വിൽപ്പന മുതലേ നിർബന്ധം'), ('ആകെ വിറ്റുവരവ്', 'വാർഷിക അടിസ്ഥാനത്തിൽ')], 'total': ('സേവനങ്ങൾക്ക് ഇളവ്', 'ഉണ്ട്')},
 ['മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനങ്ങൾ നൽകുന്നവർക്ക് 20 ലക്ഷം രൂപ വരെ GST ഇളവുണ്ട്.', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ പരിധിയില്ലാതെ GST നിർബന്ധമാണ്.'],
 'സേവനങ്ങൾ മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് നൽകുമ്പോൾ ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്.\nസാധനങ്ങൾ വിൽക്കുമ്പോൾ ആദ്യ വിൽപ്പന മുതലേ GST വേണം.', topics.CTAS['gst'][1], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=15, next='B2B കസ്റ്റമർ ആവശ്യപ്പെട്ടു', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 15: മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് ഡിസൈനിംഗ് സേവനങ്ങൾ നൽകുമ്പോൾ GST വേണമെന്നുണ്ടോ എന്ന് അമൽ അപ്പൂപ്പനോട് ചോദിക്കുന്നു. സർവീസുകൾക്ക് 20 ലക്ഷം വരെ ഇളവുണ്ടെന്ന് അപ്പൂപ്പൻ വ്യക്തമാക്കുന്നു. സേവന ബിസിനസ്സ് ചെയ്യുന്നവർക്ക് ഇത് വലിയ ആശ്വാസമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ! അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഇപ്പോൾ തന്നെ ഫോളോ ചെയ്യൂ.',
 cap_en="Amal's Online Shop, episode 15: Amal asks if GST registration is mandatory for providing designing services to clients in other states. Appuppan clarifies that interstate services have an exemption limit of up to 20 lakh rupees. This provides great relief to service providers. Comment your queries! Follow us now so you don't miss the next episode.",
 cap_mg='Amalinonline shop, episode 15: Mattu samsthanangalilekk design services nalkumpol GST veno enn Amal appuppanod chodikkunnu. Services-n 20 lakh vare ilavundenn appuppan parayunnu. Ningalude doubtukal comment cheyyoo! Adutha episode kaanan ippolthanne follow cheyyoo.')

toon('gx16', 'trader', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'B2B കസ്റ്റമർ ചോദിച്ചു:\nGSTIN ഉണ്ടോ?\nരജിസ്ട്രേഷൻ എടുക്കാമോ?', [('A', 'ആരതീ, ഒരു വലിയ കമ്പനി നമ്മുടെ ഉൽപ്പന്നങ്ങൾ മൊത്തമായി വാങ്ങാൻ GSTIN ചോദിക്കുന്നു.'), ('B', 'അമൽ, പരിധി ആയില്ലെങ്കിലും voluntary ആയി ആർക്കും GST എടുക്കാം. ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് ലഭിക്കും.'), ('A', 'വോളന്ററി രജിസ്ട്രേഷൻ എടുത്താൽ വലിയ ബിസിനസ്സ് ഉപഭോക്താക്കളെ കിട്ടാൻ എളുപ്പമാകുമല്ലേ?'), ('B', 'അതെ, B2B ഇടപാടുകാർക്ക് ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് എടുക്കാൻ GSTIN ആവശ്യമാണ്.')],
 {'title': 'വോളന്ററി GST രജിസ്ട്രേഷൻ', 'rows': [('വിറ്റുവരവ് പരിധി', 'നിർബന്ധമില്ല'), ('B2B ഉപഭോക്താക്കൾ', 'വളർച്ചയ്ക്ക് സഹായകം'), ('നികുതി ആനുകൂല്യം', 'ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ്')], 'total': ('സ്വമേധയാ എടുക്കാം', 'അതെ')},
 ['വിറ്റുവരവ് പരിധി എത്തുന്നതിന് മുമ്പും സ്വന്തം ഇഷ്ടപ്രകാരം voluntary ആയി GST എടുക്കാം.', 'B2B കസ്റ്റമേഴ്സിന് ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് ലഭിക്കാൻ GSTIN ആവശ്യമാണ്.'],
 'ബിസിനസ്സ് വളർത്താൻ പരിധി എത്തുന്നതിന് മുമ്പും സ്വന്തം ഇഷ്ടപ്രകാരം GST എടുക്കാം.\nB2B കസ്റ്റമേഴ്സിന് ഇത് വളരെയധികം ഉപകാരപ്പെടും.', topics.CTAS['gst'][0], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=16, next='രേഖകൾ സമർപ്പിച്ചു', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 16: വിറ്റുവരവ് പരിധി എത്തുന്നതിന് മുമ്പ് സ്വമേധയാ GST എടുക്കാമോ എന്ന് അമൽ സംശയിക്കുന്നു. B2B ഉപഭോക്താക്കൾക്ക് ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് ലഭിക്കാൻ voluntary registration സഹായിക്കുമെന്ന് അപ്പൂപ്പൻ പറയുന്നു. വലിയ ക്ലയന്റുകളെ നേടാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ! അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഇപ്പോൾ തന്നെ ഫോളോ ചെയ്യൂ.',
 cap_en="Amal's Online Shop, episode 16: Amal wonders if he can register for GST voluntarily before reaching the turnover limit. Appuppan explains that voluntary registration helps B2B clients claim input tax credit. This is crucial for securing larger business clients. Comment your queries! Follow us now so you don't miss the next episode.",
 cap_mg='Amalinonline shop, episode 16: Limit ethunnathinu mumbu voluntary aayi GST edukkamo enn Amal chodikkunnu. B2B clients-n input tax credit kittan voluntary registration sahayikkumenn appuppan parayunnu. Ningalude doubts comment cheyyoo! Adutha episode kaanan ippolthanne follow cheyyoo.')

