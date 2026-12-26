# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd094', 'manufacturer', 'A', 'office', 'ഉദ്യമിൽ തുക തെറ്റായി കൊടുത്താൽ\nഅപകടം അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, ഉദ്യമിൽ കണക്കുകൾ നൽകിയത് മാറിയോ?'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റ്മെന്റും ടേൺഓവറും തെറ്റിയോ?'), ('A', 'A', 'പരിധി മാറുമ്പോൾ ആനുകൂല്യങ്ങളും മാറും.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.')],
 'കൃത്യമായ കണക്കുകൾ നൽകുക\nവലിയ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനിൽ കണക്കുകൾ തെറ്റിയാൽ എന്ത് സംഭവിക്കും? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='What happens if you enter wrong numbers in Udyam? Comment your doubts below.',
 cap_mg='Udyam registration-il kanakkukal thetiyal enthu sambavikkum? Ningalude samshayangal thazhe comment cheyyoo.')

duo('yd095', 'trader_ud', 'A', 'rooftop', 'വ്യാപാര സ്ഥാപനങ്ങൾക്ക് ഉദ്യം\nകിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാമോ?'), ('V', 'V', 'ആര്യേ, റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്കും ഇത് ലഭിക്കും.'), ('A', 'A', 'എന്നാൽ മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് ഈ പരിധി.'), ('V', 'wide', 'മറ്റ് നിയമപരമായ ആനുകൂല്യങ്ങൾ ഇതിൽ ലഭ്യമല്ല.')],
 'വ്യാപാരികൾ അറിയുക ഉദ്യമിന്റെ\nപരിധികൾ മനസ്സിലാക്കുക', topics.CTAS['ud'][0], theme='new',
 cap_ml='വ്യാപാരികൾ ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What should traders keep in mind while getting Udyam registration? Send this to a friend.',
 cap_mg='Vyaparikal Udyam registration edukkumbol enthokke ശ്രദ്ധikkanam? Suhruthukalkku ithu ayachu kodukku.')

duo('yd096', 'supplier_unpaid', 'B', 'beach', 'ബയർ പണം തരാൻ വൈകിയാൽ എന്ത്?', [('A', 'wide', 'നിഖിലേ, സാധനങ്ങൾ നൽകി മാസങ്ങൾ കഴിഞ്ഞിട്ടും പണം കിട്ടിയില്ലേ?'), ('V', 'V', 'ദിവ്യേ, ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് ഇതിൽ പരിഹാരമുണ്ട്.'), ('A', 'A', 'നിശ്ചിത ദിവസത്തിനകം പണം നൽകിയില്ലെങ്കിൽ പലിശ ഈടാക്കാം.'), ('V', 'wide', 'പോർട്ടൽ വഴി പരാതി നൽകാനുള്ള സൗകര്യവുമുണ്ട്.')],
 'വൈകുന്ന പണത്തിന്\nനിയമപരമായ പരിഹാരമുണ്ട്', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ബയർ പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യണം? കമന്റ് ചെയ്യൂ, മറുപടി നൽകാം.',
 cap_en='What to do if the buyer delays payment? Comment and we will reply.',
 cap_mg='Buyer panam tharan vaikiyal enthu cheyyanam? Comment cheyyoo, marupadi nalkam.')

duo('yt097', 'manufacturer', 'B', 'home', '3 കാര്യം: ഉദ്യം അപ്ഡേറ്റ് ചെയ്യാൻ', [('A', 'wide', 'അരുണേ, ഉദ്യം സർട്ടിഫിക്കറ്റ് എടുത്തു വെച്ചോ?'), ('V', 'V', 'സ്നേഹേ, ബിസിനസ് വളരുമ്പോൾ കണക്കുകൾ മാറില്ലേ?'), ('A', 'A', 'വിവരങ്ങൾ കൃത്യമായി പോർട്ടലിൽ മാറ്റണം.'), ('V', 'wide', 'പുതിയ ടേൺഓവർ അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്.')],
 'കണക്കുകൾ മാറ്റുമ്പോൾ\nഉദ്യമും അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം സർട്ടിഫിക്കറ്റിലെ വിവരങ്ങൾ എപ്പോൾ അപ്ഡേറ്റ് ചെയ്യണം? പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ അറിയൂ.',
 cap_en='When should you update details in your Udyam certificate? Know 3 important things.',
 cap_mg='Udyam certificate-ile vivarangal eppol update cheyyanam? Pradhanappetta 3 karyangal ariyoo.')
