# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('yd190', 'manufacturer', 'A', 'home', 'ഉത്പന്നങ്ങൾ നൽകി, പണം കിട്ടിയില്ലേ?', [('A', 'wide', 'അരുണേ, സാധനങ്ങൾ കൊടുത്തിട്ട് മാസങ്ങളായി, പണം തരുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ പരിഹാരം ഉണ്ടോ?'), ('A', 'A', 'നിശ്ചിത ദിവസത്തിനകം പണം തന്നില്ലെങ്കിൽ പരാതി നൽകാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'പണം വൈകിയാൽ\nനടപടി എടുക്കാം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ഉത്പന്നങ്ങൾ നൽകി പണം കിട്ടാതെ ബുദ്ധിമുട്ടുന്നുവോ? ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് സഹായമുണ്ട്.',
 cap_en='Facing delayed payments from buyers for goods supplied? Udyam registration offers protection.',
 cap_mg='Uthpannangal nalki panam kittathe budhimuttunundo? Udyam registration ullavarkku sahayamundu.')

duo('yd191', 'service_unit', 'A', 'rooftop', 'സർവീസ് യൂണിറ്റിന് ഉദ്യം ആവശ്യമാണോ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ ചെറിയ സർവീസ് സ്ഥാപനത്തിന് ഇത് എടുക്കണോ?'), ('V', 'V', 'ആര്യേ, സർവീസ് യൂണിറ്റുകൾക്കും ഉദ്യം എടുക്കാവുന്നതാണ്.'), ('A', 'A', 'ആധാർ നമ്പറും പാനും ഉണ്ടെങ്കിൽ എളുപ്പത്തിൽ ചെയ്യാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സർവീസ് യൂണിറ്റിനും\nഉദ്യം എടുക്കാം', topics.CTAS['ud'][0], theme='new',
 cap_ml='സർവീസ് യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Can service units get Udyam registration? Here is what you need to know.',
 cap_mg='Service unitukalkku udyam registration edkkunnathu enganeyennu ariyaam.')

duo('yd193', 'supplier_unpaid', 'B', 'metro', 'ബിൽ കൊടുത്തിട്ട് നാളുകൾ കഴിഞ്ഞു?', [('A', 'wide', 'കിരണേ, ബയർ ഫോൺ എടുക്കുന്നില്ല, പണവും തരുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് എന്തെങ്കിലും നിയമപരമായ പരിഹാരം ഉണ്ടോ?'), ('A', 'A', 'നിശ്ചിത ദിവസത്തിനകം തുക നൽകിയില്ലെങ്കിൽ പലിശ സഹിതം ചോദിക്കാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വൈകിയുള്ള പണത്തിന്\nനിയമപരമായ പരിഹാരം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിൽ തുക വൈകുന്നതിനെതിരെ എന്ത് ചെയ്യണം? നിയമപരമായ വഴികൾ അറിയാം.',
 cap_en='What to do when bill payments are delayed? Know your options.',
 cap_mg='Bill thuka vaigunnathinethire enthu cheyyanam? Niyamaparamaaya vazhikal ariyaam.')

duo('yt195', 'trader_ud', 'A', 'classroom', '3 കാര്യം: ഉദ്യം രജിസ്ട്രേഷനെ\nകുറിച്ച് അറിയേണ്ടത്', [('A', 'wide', 'ആദർശേ, ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം.'), ('V', 'V', 'നിമ്മീ, ഇത് തികച്ചും ഓൺലൈൻ വഴിയാണ് ചെയ്യുന്നത്.'), ('A', 'A', 'ആധാർ നമ്പറും പാൻ വിവരങ്ങളും മാത്രം മതിയാകും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഉദ്യം രജിസ്ട്രേഷൻ\nഎളുപ്പത്തിൽ ചെയ്യാം', topics.CTAS['ud'][0], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഓൺലൈനായി എങ്ങനെ ചെയ്യാം എന്ന് മനസ്സിലാക്കാം.',
 cap_en='Here are 3 important things to know about getting your Udyam registration online.',
 cap_mg='Udyam registration online aayi engane cheyyam ennu manassilakkaam.')

screen('ys002', 'manufacturer', 'A', 'ടേൺഓവർ 8 കോടി.\nമൈക്രോയോ സ്മോളോ?', [({'t': 'sheet', 'title': 'Audit Report', 'cols': ['Metric', 'Investment', 'Turnover'], 'rows': [['Plant', '2 Crore', '8 Crore']], 'mark': 0, 'empty': []}, 'ബിസിനസ് വളരുമ്പോൾ ഉദ്യം ക്ലാസിഫിക്കേഷൻ മാറുന്നത് ശ്രദ്ധിക്കണം.'), ({'t': 'notify', 'title': 'MSME Limits', 'items': [['Micro limit', 'Inv 2.5 Cr / Turn 10 Cr', 'Both apply']]}, 'രണ്ട് പരിധികളും ഒരേപോലെ പാലിക്കേണ്ടതുണ്ട്.'), ({'t': 'chat', 'name': 'CA Rajesh', 'msgs': [[0, 'ടേൺഓവർ കൂടിയാൽ കാറ്റഗറി മാറും'], [1, 'ഞങ്ങൾ ഇത് അപ്ഡേറ്റ് ചെയ്തില്ല.']]}, 'ഏതെങ്കിലും ഒരു പരിധി കടന്നാൽ അടുത്ത വിഭാഗത്തിലേക്ക് മാറും.'), ({'t': 'title', 'text': 'ഇത് നിങ്ങൾ\nനേരിട്ടിട്ടുണ്ടോ?'}, 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?'), ({'t': 'title', 'text': 'ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്'}, 'ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്')],
 'വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിസിനസ് വളരുമ്പോൾ ഉദ്യം ക്ലാസിഫിക്കേഷൻ മാറുന്നത് ശ്രദ്ധിക്കാത്തത് പ്രശ്നമാകുമോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ, അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Does ignoring Udyam reclassification as your business grows cause issues? We have a solution for this. Call or WhatsApp us.',
 cap_mg='ബിസിനസ് വളരുമ്പോൾ ഉദ്യം ക്ലാസിഫിക്കേഷൻ മാറുന്നത് ശ്രദ്ധിക്കാത്തത് പ്രശ്നമാകുമോ? We have a solution for this. Call or WhatsApp us.')

