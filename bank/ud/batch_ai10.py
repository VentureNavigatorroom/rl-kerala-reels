# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd098', 'manufacturer', 'B', 'office', 'ഉദ്യമിൽ റീ രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഉദ്യമിൽ പുതിയ രജിസ്ട്രേഷൻ എടുത്തു.'), ('V', 'V', 'നേഹ, ഇനി ഇത് എപ്പോഴെങ്കിലും പുതുക്കണോ?'), ('A', 'A', 'ഇതിന് പ്രത്യേക കാലാവധിയോ പുതുക്കലോ ഇല്ല.'), ('V', 'wide', 'എങ്കിലും വിവരങ്ങൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.')],
 'കാലാവധിയില്ലെങ്കിലും\nവിവരങ്ങൾ മാറ്റരുത് മറന്ന്', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് കാലാവധിയുണ്ടോ? കൃത്യമായി അറിയാം.',
 cap_en="Does Udyam registration expire? Let's check.",
 cap_mg='Udyam registration-ku expiry undo? Ariyamo?')

duo('yd099', 'service_unit', 'B', 'library', '15 ദിവസത്തിനുള്ളിൽ പണം\nതന്നില്ലെങ്കിൽ?', [('A', 'wide', 'അനൂപേ, സർവീസ് യൂണിറ്റിന് ബിൽ നൽകി 20 ദിവസം കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം തരാൻ ബയർ വൈകുന്നു.'), ('A', 'A', 'ഉദ്യം ഉണ്ടെങ്കിൽ 15 ദിവസത്തിനകം പണം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ റിസർവ് ബാങ്ക് നിരക്കിൽ കൂട്ടുപലിശ ലഭിക്കും.')],
 'വൈകുന്ന പണത്തിന്\nകൂട്ടുപലിശ അവകാശമാണ്', topics.CTAS['ud'][1], theme='crm',
 cap_ml='സേവനങ്ങൾക്ക് പണം വൈകിയാൽ എന്ത് ചെയ്യണം?',
 cap_en='What to do if payment for services is delayed?',
 cap_mg='Services-ku payment delay ayal enth cheyyanam?')

duo('yd101', 'supplier_unpaid', 'B', 'metro', 'ബയർ പണം തരാതെ മുങ്ങിയാൽ എവിടെ പരാതി?', [('A', 'wide', 'കിരണേ, സാധനങ്ങൾ കൊടുത്തിട്ട് മാസങ്ങളായി.'), ('V', 'V', 'അഞ്ജലീ, ബയർ ഫോൺ എടുക്കുന്നില്ല.'), ('A', 'A', 'ഇനി എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാം.'), ('V', 'wide', 'ഫെസിലിറ്റേഷൻ കൗൺസിലാണ് ഇതിന് പരിഹാരം കാണുന്നത്.')],
 'പണം തരാത്തവർക്കെതിരെ\nസമാധാൻ പോർട്ടൽ ഉപയോഗിക്കൂ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='പണം കിട്ടാൻ വൈകിയാൽ എവിടെ പരാതി നൽകണം?',
 cap_en='Where to complain if payment is delayed?',
 cap_mg='Payment delay ayal evide complaint cheyyanam?')

duo('yd102', 'manufacturer', 'B', 'classroom', 'മൈക്രോയും സ്മാളും എങ്ങനെ\nതിരിച്ചറിയാം?', [('A', 'wide', 'ആദർശേ, നിക്ഷേപവും വിറ്റുവരവും കൂടിവരുന്നു.'), ('V', 'V', 'നിമ്മീ, ഇത് മൈക്രോ യൂണിറ്റ് തന്നെയാണോ?'), ('A', 'A', 'നിക്ഷേപവും ടേൺഓവറും ഒരേപോലെ കണക്കാക്കണം.'), ('V', 'wide', 'ഏതെങ്കിലും പരിധി കടന്നാൽ അടുത്ത വിഭാഗത്തിലേക്ക് മാറും.')],
 'നിക്ഷേപവും ടേൺഓവറും\nരണ്ടും കണക്കിൽ വേണം', topics.CTAS['ud'][1], theme='faq',
 cap_ml='എംഎസ്എംഇ വിഭാഗങ്ങൾ എങ്ങനെ തിരിച്ചറിയാം?',
 cap_en='How to identify MSME categories?',
 cap_mg='MSME categories engane thirichariyam?')

toon('yx14', 'supplier_unpaid', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സുരേഷ്'}, 'പണം വൈകിയാൽ പരാതി നൽകാൻ\nവഴിയുണ്ടോ', [('A', 'അപ്പൂപ്പേ, പറഞ്ഞ സമയത്ത് പണം തരാത്ത ബയർക്കെതിരെ എവിടെയാണ് പരാതി നൽകേണ്ടത്?'), ('B', 'എം.എസ്.എം.ഇ സമാധാൻ പോർട്ടലിലോ ഫെസിലിറ്റേഷൻ കൗൺസിലിലോ പരാതി നൽകാം.'), ('A', 'പണം വൈകുന്ന ബയർക്ക് വേറെ എന്തെങ്കിലും ബുദ്ധിമുട്ടുകൾ ഉണ്ടോ?'), ('B', 'ഉണ്ട്, പണം നൽകി തീർക്കുന്നത് വരെ ആ തുകയുടെ ആദായനികുതി കിഴിവ് ബയർക്ക് ലഭിക്കില്ല.')],
 {'title': 'പരാതിയും നിയമപരമായ നടപടിയും', 'rows': [('പരാതി നൽകാൻ', 'എം.എസ്.എം.ഇ സമാധാൻ പോർട്ടൽ'), ('നികുതി ആനുകൂല്യം', 'പണം നൽകിയാൽ മാത്രം'), ('വ്യാപാരികൾക്ക്', '45 ദിവസത്തെ പരിധി ബാധകമല്ല')], 'total': ('ശ്രദ്ധിക്കുക', 'നിയമങ്ങൾ പാലിക്കുക')},
 ['പരാതികൾ എം.എസ്.എം.ഇ സമാധാൻ പോർട്ടലിൽ നൽകാവുന്നതാണ്.', 'കൃത്യസമയത്ത് പണം നൽകാത്തവർക്ക് ആദായനികുതി കിഴിവ് ലഭിക്കില്ല.'],
 'വ്യാപാര നിയമങ്ങൾ അറിഞ്ഞ്\nപ്രവർത്തിക്കുക. അടുത്ത\nഎപ്പിസോഡിൽ പുതിയ വിഷയം കാണാം.', topics.CTAS['ud'][1], mentor='B', series='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്', ep=14, next='വ്യാപാരികളുടെ ഉദ്യം രജിസ്ട്രേഷന്റെ പ്രത്യേകതകൾ എന്തൊക്കെയാണ്?', scene='shop', theme='faq',
 cap_ml='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്, എപ്പിസോഡ് 14: പണം വൈകുന്ന ബയർമാർക്കെതിരെ എവിടെ പരാതി നൽകണം എന്ന് നോക്കാം. നിയമങ്ങൾ മനസ്സിലാക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Binuvinte Workshop, episode 14: Where to complain against buyers who delay payments. Understand the rules. Comment your questions below, and we will make a reel for the best ones. Follow so you do not miss the next episode.',
 cap_mg='Binuvinte Workshop, episode 14: Panam vaykunna buyer markethire evide parathi nalkanam ennu nokkaam. Follow cheyyoo.')

