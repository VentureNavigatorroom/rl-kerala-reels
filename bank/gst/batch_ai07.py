# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd141', 'online_seller', 'B', 'office', 'ആമസോണിൽ ആദ്യ വിൽപ്പന.\nജി.എസ്.ടി വേണോ?', [('A', 'wide', 'രാഹുലേ, ആമസോണിൽ ആദ്യ വിൽപ്പന നടന്നു.\nഇപ്പോൾ തന്നെ ജി.എസ്.ടി എടുക്കണോ?'), ('V', 'V', 'നേഹ, ഓൺലൈൻ വിൽപ്പനയ്ക്ക് സാധാരണ നിർബന്ധമാണ്.'), ('A', 'A', 'എന്നാൽ കേരളത്തിനകത്ത് മാത്രം വിൽക്കുന്നെങ്കിൽ പാൻ നമ്പറും ഉപയോഗിക്കാം.'), ('V', 'wide', 'ചെറുകിടക്കാർക്ക് അതൊരു വലിയ ആശ്വാസമാണ്.')],
 'വിൽപ്പനയുടെ സ്വഭാവം\nഅറിഞ്ഞു തുടങ്ങൂ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ആമസോണിൽ വിൽക്കുമ്പോൾ ജി.എസ്.ടി നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. കേരളത്തിനകത്ത് മാത്രമാണെങ്കിൽ പാൻ നമ്പർ ഉപയോഗിക്കാം.\nകൂടുതൽ വിവരങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand GST rules when selling on online marketplaces. PAN-based enrollment can help local sellers within Kerala.\nComment GST to know more.',
 cap_mg='Amazon-ൽ വിൽക്കുമ്പോൾ GST rules അറിഞ്ഞിരിക്കുക. Kerala-കത്ത് മാത്രമാണെങ്കിൽ PAN number ഉപയോഗിക്കാം.\nകൂടുതൽ വിവരങ്ങൾക്ക് GST എന്ന് കമന്റ് ചെയ്യൂ.')

duo('gd142', 'trader', 'B', 'home', 'വിൽപന നാൽപത് ലക്ഷം.\nരജിസ്ട്രേഷൻ എപ്പോൾ?', [('A', 'wide', 'അരുണേ, ഈ വർഷത്തെ മൊത്തം വിൽപന നാൽപത് ലക്ഷം കഴിഞ്ഞു.'), ('V', 'V', 'സ്നേഹേ, ഇനി ഉടൻ തന്നെ രജിസ്ട്രേഷൻ എടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'സാധനങ്ങൾ വിൽക്കുമ്പോൾ ആ പരിധി കടന്നാൽ നിർബന്ധമാണ്.'), ('V', 'wide', 'വൈകിയാൽ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'പരിധി കടന്നാൽ\nഉടൻ ചെയ്യുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='സാധനങ്ങൾ വിൽക്കുന്ന കടകളുടെ വാർഷിക വിൽപന പരിധി അറിയുക. കൃത്യസമയത്ത് രജിസ്ട്രേഷൻ എടുക്കുക.\nസംശയങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know the annual turnover limit for selling goods. Register on time to avoid penalties.\nComment GST for details.',
 cap_mg='Goods sales-ന്റെ annual turnover limit അറിയുക. സമയത്ത് registration എടുക്കുക.\nസംശയങ്ങൾക്ക് GST എന്ന് കമന്റ് ചെയ്യൂ.')

duo('gd143', 'new_company', 'B', 'metro', 'ബിസിനസ് പുതിയതാണ്.\nസ്വമേധയാ ജി.എസ്.ടി എടുക്കാമോ?', [('A', 'wide', 'കിരണേ, ഞങ്ങളുടെ പുതിയ ബിസിനസിന് ഇപ്പോൾ വലിയ വിൽപന ഇല്ല.'), ('V', 'V', 'അഞ്ജലീ, എങ്കിലും ജി.എസ്.ടി എടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ആർക്കും എപ്പോൾ വേണമെങ്കിലും സ്വമേധയാ രജിസ്റ്റർ ചെയ്യാം.'), ('V', 'wide', 'വലിയ കമ്പനികളുമായി ഇടപഴകുമ്പോൾ അത് ഗുണം ചെയ്യും.')],
 'സ്വമേധയാ ഉള്ള രജിസ്ട്രേഷൻ\nബിസിനസിന് കരുത്ത്', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വരുമാന പരിധി കടന്നില്ലെങ്കിലും ആർക്കും സ്വമേധയാ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എടുക്കാം. ബിസിനസ് ഇടപാടുകൾക്ക് ഇത് സഹായിക്കും.\nകൂടുതൽ അറിയാൻ ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Anyone can take voluntary GST registration even below the turnover limit. It helps in B2B transactions.\nComment GST to know more.',
 cap_mg='Turnover limit ഇല്ലെങ്കിലും ആർക്കും voluntary GST registration എടുക്കാം.\nകൂടുതൽ അറിയാൻ GST എന്ന് കമന്റ് ചെയ്യൂ.')

duo('gd144', 'nri_business', 'A', 'rooftop', 'മറ്റ് സംസ്ഥാനത്തേക്ക് വിൽപ്പന.\nജി.എസ്.ടി നിർബന്ധമോ?', [('A', 'wide', 'ശ്യാമേ, കേരളത്തിന് പുറത്തേക്ക് കുറച്ച് സാധനങ്ങൾ അയച്ചു.'), ('V', 'V', 'ആര്യേ, വളരെ ചെറിയ തുകയാണെങ്കിലും ജി.എസ്.ടി വേണോ?'), ('A', 'A', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിറ്റാൽ പരിധി നോക്കേണ്ടതില്ല.'), ('V', 'wide', 'ആദ്യ വിൽപ്പന മുതൽ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.')],
 'സംസ്ഥാനം മാറിയാൽ\nനിയമം മാറും', topics.CTAS['gst'][0], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ വിൽപന പരിധി ബാധകമല്ല. ആദ്യ വിൽപ്പന മുതൽ രജിസ്ട്രേഷൻ വേണം.\nവിവരങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Inter-state supply of goods makes registration compulsory from the very first sale regardless of turnover.\nComment GST for details.',
 cap_mg='Inter-state goods supply ചെയ്യുമ്പോൾ turnover limit നോക്കേണ്ടതില്ല. First sale മുതൽ registration വേണം.\nവിവരങ്ങൾക്ക് GST എന്ന് കമന്റ് ചെയ്യൂ.')

duo('gd145', 'service_pro', 'B', 'hospital', 'മറ്റ് സംസ്ഥാനത്തേക്ക് സേവനം.\nപരിധി എത്ര?', [('A', 'wide', 'ജോസഫേ, ഞങ്ങൾ ഡൽഹിയിലുള്ള ഒരു സ്ഥാപനത്തിന് സേവനം നൽകി.'), ('V', 'V', 'ലക്ഷ്മീ, ഇതിന് ഉടൻ ജി.എസ്.ടി എടുക്കണോ?'), ('A', 'A', 'ഇന്റർ സ്റ്റേറ്റ് സേവനങ്ങൾക്ക് ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്.'), ('V', 'wide', 'പരിധി കടന്നാൽ മാത്രമേ നിർബന്ധമാകൂ.')],
 'സേവന മേഖലയിലെ ഇളവുകൾ\nമനസ്സിലാക്കുക', topics.CTAS['gst'][0], theme='new',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനങ്ങൾ നൽകുമ്പോൾ ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്. നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.\nകൂടുതൽ അറിയാൻ ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Inter-state service providers are exempt up to twenty lakhs turnover. Know the exact rules.\nComment GST to know more.',
 cap_mg='Inter-state services-ന് 20 lakh വരെ exemption ഉണ്ട്.\nകൂടുതൽ അറിയാൻ GST എന്ന് കമന്റ് ചെയ്യൂ.')

