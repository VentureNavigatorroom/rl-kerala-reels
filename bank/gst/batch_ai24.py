# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gt219', 'service_pro', 'A', 'library', '3 കാര്യം: സർവീസ് ജി.എസ്.ടി പരിധി', [('A', 'wide', 'അനൂപേ, സർവീസ് മേഖലയിലാണ് എന്റെ ബിസിനസ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എത്ര തുകയായാൽ ജി.എസ്.ടി എടുക്കണം?'), ('A', 'A', 'ഇരുപത് ലക്ഷം കവിഞ്ഞാൽ രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'സേവനങ്ങൾക്ക് ഈ തുക ബാധകമാണ്.')],
 'ഇരുപത് ലക്ഷം പരിധി\nശ്രദ്ധയോടെ കണക്കാക്കൂ', topics.CTAS['gst'][1], theme='tip',
 cap_ml='സേവന മേഖലയിലെ ബിസിനസുകൾക്ക് ഇരുപത് ലക്ഷമാണ് പരിധി. ഈ പരിധി കടന്നാൽ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Service sector businesses have a twenty lakh turnover limit. Plan your compliance accordingly.',
 cap_mg='Sevana mekhalayile businessukalkku twenty lakh aanu paridhi. Ee paridhi kadannal registration nirbandhamanu.')

duo('gd220', 'new_company', 'A', 'rooftop', 'വാടകക്കരാർ ഉണ്ടെങ്കിൽ നോസി വേണോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ കടയ്ക്കായി ഒരു മുറി വാടകയ്ക്ക് എടുത്തു.'), ('V', 'V', 'ആര്യേ, സ്ഥലം ഉടമയുടെ നോസി നിർബന്ധമാണോ?'), ('A', 'A', 'രജിസ്റ്റേർഡ് വാടകക്കരാർ മാത്രം മതിയാകും.'), ('V', 'wide', 'ഉടമയുടെ അനുമതി പത്രം ഇപ്പോൾ ആവശ്യമില്ല.')],
 'വാടകക്കരാർ മാത്രം മതി\nഉടമയുടെ നോസി വേണ്ട', topics.CTAS['gst'][0], theme='new',
 cap_ml='വാടകക്കരാർ ഉണ്ടെങ്കിൽ ഉടമയുടെ അനുമതി പത്രം നിർബന്ധമില്ല. പുതിയ നിയമപ്രകാരം രജിസ്റ്റേർഡ് കരാർ മതിയാകും. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='A registered rent agreement alone is enough proof for a rented place of business. No owner NOC is required.',
 cap_mg='Vadakakarar undengil udamaye anumathi pathram nirbandhamilla. Puthiya niyamaprakaram registered karar mathiyakum.')

duo('gd221', 'trader', 'A', 'metro', 'മറന്നുപോയ റിട്ടേണും പിഴയും', [('A', 'wide', 'കിരണേ, കഴിഞ്ഞ മാസം കച്ചവടം ഒന്നും ഉണ്ടായിരുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ കൊടുക്കണോ?'), ('A', 'A', 'വിൽപന ഇല്ലെങ്കിലും നിസ്സാരമായി കാണരുത്.'), ('V', 'wide', 'നിലെ റിട്ടേൺ കൃത്യമായി ഫയൽ ചെയ്യുക.')],
 'വിൽപന ഇല്ലെങ്കിലും\nറിട്ടേൺ നൽകണം', topics.CTAS['gst'][0], theme='crm',
 cap_ml='കച്ചവടം നടന്നില്ലെങ്കിലും മാസാവസാനം റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. ഇത് വൈകിയാൽ പിഴ വരാൻ സാധ്യതയുണ്ട്. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Nil returns are mandatory even in months with no sales. File them on time to avoid late fees.',
 cap_mg='Kachavadam nadannallengilum masavasanam return file cheyyendathundu. Ithu vaikiyal piza varan sadhyatayundu.')

duo('gd222', 'online_seller', 'B', 'office', 'ഈ കൂട്ടുകാരിക്കായി ഈ ജി.എസ്.ടി അറിവ്', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ വഴി പുതിയ ബിസിനസ് തുടങ്ങാൻ നോക്കുന്നു.'), ('V', 'V', 'നേഹ, രജിസ്ട്രേഷൻ എപ്പോഴാണ് എടുക്കേണ്ടത്?'), ('A', 'A', 'തുടക്കം മുതൽ തന്നെ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.'), ('V', 'wide', 'ഈ വിവരം കൂട്ടുകാരിക്ക് അയച്ചുകൊടുക്കൂ.')],
 'ഓൺലൈൻ ബിസിനസ് കൂട്ടുകാരിക്ക്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['gst'][1], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരിക്ക് ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ. സംശയങ്ങൾ തീർക്കാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Send this reel to your friend who is planning to start an online business soon.',
 cap_mg='Online business thudangan agrahikkunna ningalude koottukarikku ee video ayachukodukoo. Sanchayangal theerkan LIMIT ennu comment cheyoo.')

