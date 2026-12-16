# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd275', 'service_pro', 'B', 'library', 'സർവീസ് നൽകാൻ ഇരുപത് ലക്ഷം പരിധി', [('A', 'wide', 'അനൂപേ, വീടുകളിൽ കൺസൾട്ടൻസി സർവീസ് നൽകി വരുന്നുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്റെ ടേൺഓവർ ഇരുപത് ലക്ഷം കവിഞ്ഞാൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'സേവന മേഖലയിൽ ഇരുപത് ലക്ഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി വേണം.'), ('V', 'wide', 'തുക കണക്കാക്കി ഉടൻ തന്നെ രജിസ്ട്രേഷൻ എടുക്കുക.')],
 'ഇരുപത് ലക്ഷം പരിധി\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസ് നടത്തുന്നവർ എപ്പോഴാണ് ജി.എസ്.ടി എടുക്കേണ്ടത്? ഇരുപത് ലക്ഷം പരിധിയെക്കുറിച്ചറിയാം. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When should service providers take GST registration? Know the 20 lakh threshold limit. Comment GST.',
 cap_mg='Service business nadathunnavar eppozhanu GST edkkendathu? 20 lakh limit ariyan GST ennu comment cheyyoo.')

duo('gd276', 'new_company', 'A', 'classroom', 'രജിസ്ട്രേഷൻ വൈകിയാൽ വലിയ പിഴ', [('A', 'wide', 'ആദർശേ, പുതിയ കമ്പനി തുടങ്ങി കുറച്ചു മാസങ്ങളായി.'), ('V', 'V', 'നിമ്മീ, ജി.എസ്.ടി എടുക്കാൻ വൈകിയാൽ പിഴ വരുമോ?'), ('A', 'A', 'നികുതിക്ക് പുറമെ പതിനായിരം രൂപയോ പത്ത് ശതമാനമോ പിഴ വരാം.'), ('V', 'wide', 'സമയം തെറ്റിക്കാതെ ജി.എസ്.ടി എടുക്കുന്നതാണ് നല്ലത്.')],
 'വൈകരുത്\nകൃത്യമായി ചെയ്യുക', topics.CTAS['gst'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി രജിസ്ട്രേഷൻ വൈകിയാൽ എന്തൊക്കെ പിഴകളാണ് വരുന്നത്? നിയമപരമായ ശിക്ഷാ നടപടികൾ അറിയാം. ലിമിറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What are the penalties for delayed GST registration? Know the rules. Comment LIMIT.',
 cap_mg='GST registration vaikiyal enthu penalty varum? Niyamangal ariyan limit ennu comment cheyyoo.')

duo('gt277', 'online_seller', 'B', 'metro', '3 കാര്യം: ഓൺലൈൻ ജി.എസ്.ടി നിയമങ്ങൾ', [('A', 'wide', 'കിരണേ, ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'അഞ്ജലീ, ഇന്റർസ്റ്റേറ്റ് സപ്ലൈ ആണെങ്കിൽ ആദ്യ വിൽപ്പന മുതൽ ജി.എസ്.ടി വേണം.'), ('A', 'A', 'പാൻ എൻറോൾമെന്റ് സൗകര്യം ചില പ്ലാറ്റ്\u200cഫോമുകളിൽ ലഭ്യമാണ്.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കി മാത്രം മുന്നോട്ട് പോവുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nഓർമ്മയിൽ വെക്കുക', topics.CTAS['gst'][1], theme='tip',
 cap_ml='ഓൺലൈൻ സെല്ലർമാർ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന ജി.എസ്.ടി നിയമങ്ങൾ എന്തൊക്കെയാണ്? ലിമിറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Three important GST rules that online sellers must know. Comment LIMIT.',
 cap_mg='Online sellers arinjirikkanulla moonnu mukhyapetta GST niyamanagal. Limit ennu comment cheyyoo.')

duo('gd278', 'trader', 'B', 'office', 'ജി.എസ്.ടി റിട്ടേൺ ബ്ലോക്ക് ആയാൽ', [('A', 'wide', 'രാഹുലേ, മൂന്ന് വർഷമായി റിട്ടേൺ ഫയൽ ചെയ്യാതെ കിടക്കുന്നു.'), ('V', 'V', 'നേഹ, ജി.എസ്.ടി പോർട്ടലിൽ ഇത് പരിഹരിക്കാൻ വഴിയുണ്ടോ?'), ('A', 'A', 'പോർട്ടലിൽ അൺബാറിംഗ് റിട്ടേൺ ഫയൽ ചെയ്യാൻ ഓപ്ഷൻ ഉണ്ട്.'), ('V', 'wide', 'ഓഫീസർ അനുമതി നൽകിയാൽ മുടങ്ങിയ റിട്ടേൺ ശരിയാക്കാം.')],
 'മുടങ്ങിയ റിട്ടേൺ\nശരിയാക്കാം', topics.CTAS['gst'][0], theme='new',
 cap_ml='വർഷങ്ങളായി ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യാൻ കഴിയാത്തവർക്ക് പോർട്ടലിൽ ഉള്ള പുതിയ വഴി എന്താണ്? ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is the portal option for unbarring long-pending GST returns? Send this to a friend starting a shop.',
 cap_mg='Pendingaya GST returns sheriyakkan portal-il ulla vazhi enthanu? Ithu shop thudangunna koottukaranu send cheyyoo.')

desk('gk007', 'online_seller', 'A', 'ഹോംമേഡ് ചോക്ലേറ്റ് വിൽക്കുന്നു.\nജി.എസ്.ടി വേണോ?', [('W', 'wide', 'ഹോംമേഡ് ചോക്ലേറ്റ് വിൽക്കുന്നു. ജി.എസ്.ടി വേണോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അനു ആദ്യ വിൽപ്പന മുതൽ ശ്രദ്ധിക്കണം.'), ('W', 'close', 'വിൽപ്പന കുറവാണെങ്കിലും നിർബന്ധമാണോ?'), ('K', 'panel:shop', 'അനു കേരളത്തിന് പുറത്തേക്ക് ഓർഡറുകൾ അയക്കുന്നു.'), ('K', 'wide', 'അതുകൊണ്ട് ടേണോവർ നോക്കാതെ ജി.എസ്.ടി വേണം.'), ('W', 'think:warning', 'മറ്റു സംസ്ഥാനങ്ങളിലേക്ക് സപ്ലൈ ചെയ്യുമ്പോൾ പ്രശ്നമാകുമോ?'), ('K', 'panel:notice', 'ഇന്റർ സ്റ്റേറ്റ് വിൽപ്പനയിൽ നിയമങ്ങൾ കർശനമാണ്.'), ('K', 'panel:shield', 'ആദ്യം തന്നെ രജിസ്ട്രേഷൻ എടുക്കുന്നതാണ് സുരക്ഷിതം.'), ('W', 'gag:papers', 'ഇത്രയും കടമ്പകൾ ഉണ്ടെന്ന് കരുതിയില്ല!'), ('K', 'react:laugh', 'സാരമില്ല, നിയമങ്ങൾ അറിഞ്ഞ് മുന്നോട്ട് പോകാം.'), ('W', 'close', 'ശരി, ഉടൻ തന്നെ ചെയ്യാവുന്നതേയുള്ളൂ.')],
 'നിയമങ്ങൾ അറിയുക,\nസുരക്ഷിതമായി വിൽക്കുക.', topics.CTAS['gst'][1], example='അനു', theme='faq', opener='phone',
 cap_ml='ഇൻസ്റാഗ്രാം വഴി മറ്റു സംസ്ഥാനങ്ങളിലേക്ക് ചോക്ലേറ്റ് വിൽക്കുമ്പോൾ ജി.എസ്.ടി നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ ലിമിറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Selling homemade chocolates across states via Instagram needs GST from day one.',
 cap_mg='ലൈക്ക് ചെയ്ത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')

desk('gk008', 'trader', 'A', 'വാടകക്കടയ്ക്ക് ജി.എസ്.ടി\nഉടമയുടെ അനുമതി വേണോ?', [('W', 'wide', 'ജി.എസ്.ടി രജിസ്ട്രേഷന് ഉടമയുടെ അനുമതി വേണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അന്ന പുതിയ സർക്കുലർ അറിയണം.'), ('W', 'close', 'ഉടമയുടെ സമ്മതപത്രം ചോദിക്കാറുണ്ടല്ലോ?'), ('K', 'panel:certificate', 'ഇപ്പോൾ രജിസ്ടേർഡ് വാടകക്കരാർ മാത്രം മതി.'), ('K', 'panel:office', 'ഉടമയുടെ എൻ.ഒ.സി ഇപ്പോൾ നിർബന്ധമില്ല.'), ('W', 'wide', 'ഉദ്യോഗസ്ഥർ മറ്റ് രേഖകൾ ചോദിച്ചാലോ?'), ('K', 'panel:tick', 'പട്ടികയ്ക്ക് പുറത്തുള്ള രേഖകൾ ചോദിക്കില്ല.'), ('K', 'panel:search', 'സംശയങ്ങൾ ആർ.ഇ.ജി-നൂൽ മൂന്ന് വഴി മാത്രം.'), ('W', 'gag:shake', 'ഇത് വലിയൊരു ആശ്വാസമാണ്!'), ('K', 'react:laugh', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞാൽ എളുപ്പമാണ്.'), ('W', 'close', 'തീർച്ചയായും, ഉടൻ ശരിയാക്കാം.')],
 'വാടകക്കരാർ മതി,\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം.', topics.CTAS['gst'][1], example='അന്ന', theme='faq', opener='docs',
 cap_ml='വാടകക്കടയ്ക്ക് ജി.എസ്.ടി എടുക്കാൻ ഉടമയുടെ എൻ.ഒ.സി ആവശ്യമില്ല. കൂടുതൽ വിവരങ്ങൾക്ക് ലിമിറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Registered rent agreement alone is enough for GST registration of a rented shop.',
 cap_mg='നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.')

