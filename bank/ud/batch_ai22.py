# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd150', 'manufacturer', 'B', 'office', 'ഉദ്യമിൽ റീട്ടെയ്ൽ കട ചേർത്താൽ\n45 ദിവസത്തെ സംരക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, റീട്ടെയ്ൽ കടയ്ക്ക് ഉദ്യം എടുത്തു.'), ('V', 'V', 'നേഹ, 45 ദിവസത്തിനുള്ളിൽ പണം കിട്ടുമോ?'), ('A', 'A', 'റീട്ടെയ്ൽ വ്യാപാരികൾക്ക് ആ സംരക്ഷണം ഇല്ല.'), ('V', 'wide', 'മുൻഗണനാ വായ്പയ്ക്ക് മാത്രമേ ഇത് നടക്കൂ.')],
 'വ്യാപാരികൾ അറിയാൻ\nശരിയായ നിയമം നോക്കൂ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ഉദ്യമിൽ റീട്ടെയ്ൽ കട രജിസ്റ്റർ ചെയ്താൽ 45 ദിവസത്തെ പണ സംരക്ഷണം കിട്ടുമോ? ഈ നിയമം അറിയൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Does registering a retail shop on Udyam give 45-day payment protection? Know the rule. Comment your questions below.',
 cap_mg='Udyamil retail kada register cheythal 45 divasatha pana samrakshanam kittumo? ee nniyam ariyoo. ningalude sanchayangal comment cheyoo.')

duo('yd151', 'trader_ud', 'A', 'rooftop', 'ഉദ്യം ക്ലാസിഫിക്കേഷൻ മാറ്റം\nവ്യാപാരികൾ അറിയേണ്ടത്', [('A', 'wide', 'ശ്യാമേ, ടേൺഓവർ കൂടിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, മൈക്രോ പരിധി കഴിഞ്ഞു.'), ('A', 'A', 'പുതിയ മാനദണ്ഡപ്രകാരം ലിമിറ്റ് പരിശോധിക്കണം.'), ('V', 'wide', 'രണ്ട് പരിധികളും പാലിക്കണം.')],
 'വ്യവസ്ഥകൾ മാറിയിട്ടുണ്ട്\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['ud'][1], theme='new',
 cap_ml='ഉദ്യം ക്ലാസിഫിക്കേഷൻ നിയമങ്ങൾ മാറിയത് എങ്ങനെയെന്ന് അറിയാമോ? വിശദമായി മനസ്സിലാക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know how Udyam classification rules have changed? Understand in detail. Comment your questions below.',
 cap_mg='Udyam classification nniyamangal mariyathu eganeyennu ariyamo? vishadamyi manasilakoo. ningalude sanchayangal comment cheyoo.')

duo('yd152', 'loan_seeker', 'A', 'classroom', 'പി.എം.ഇ.ജി.പി. ലോണിനായി\nഇപ്പോൾ അപേക്ഷിക്കാമോ?', [('A', 'wide', 'ആദർശേ, പുതിയ ലോണിന് അപേക്ഷ നൽകി.'), ('V', 'V', 'നിമ്മീ, പോർട്ടലിൽ അപേക്ഷ സ്വീകരിക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഇപ്പോൾ പുതിയ അപേക്ഷകൾ താൽക്കാലികമായി ലഭ്യമല്ല.'), ('V', 'wide', 'ബാങ്കിൽ മുദ്ര വായ്പകൾ അന്വേഷിക്കുക.')],
 'പദ്ധതി താൽക്കാലികമായി നിന്നു\nമറ്റു വഴികൾ നോക്കൂ', topics.CTAS['ud'][1], theme='crm',
 cap_ml='പി.എം.ഇ.ജി.പി. ലോണിനായി ഇപ്പോൾ അപേക്ഷിക്കാൻ പറ്റുമോ? നിലവിലെ സ്ഥിതി എന്താണ്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Can you apply for PMEGP loan now? What is the current status? Comment your questions below.',
 cap_mg='PMEGP loaninayi ippol abeshikkan pattumo? nilavile sthiti enthanu? ningalude sanchayangal comment cheyoo.')

duo('yt153', 'supplier_unpaid', 'A', 'home', '3 കാര്യം:\nബിൽ തുക വൈകിയാൽ ചെയ്യേണ്ടത്', [('A', 'wide', 'അരുണേ, ബിൽ തുക നൽകാൻ വൈകുന്നു.'), ('V', 'V', 'സ്നേഹേ, എവിടെയാണ് പരാതിപ്പെടേണ്ടത്?'), ('A', 'A', 'ഉദ്യം ഉണ്ടെങ്കിൽ പോർട്ടലിൽ പരാതി നൽകാം.'), ('V', 'wide', 'പലിശ സഹിതം തുക ചോദിക്കാനുള്ള അവകാശമുണ്ട്.')],
 'നിയമപരമായ വഴി\nതേടുക', topics.CTAS['ud'][0], theme='tip',
 cap_ml='ബിൽ തുക വൈകിയാൽ ചെയ്യേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? അറിഞ്ഞിരിക്കേണ്ട വിവരങ്ങൾ. കമന്റ് ചെയ്യൂ.',
 cap_en='What are the 3 main things to do when bill amount is delayed? Information you should know. Comment below.',
 cap_mg='Bill thuka vaiythal cheyenda 3 pradhana karyangal enthokkeyanu? arinjirikenda vivarangal. comment cheyoo.')

duo('yd154', 'manufacturer', 'A', 'metro', 'ഉദ്യം പുതുക്കേണ്ട\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'കിരണേ, രജിസ്ട്രേഷൻ എടുത്തു കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് દર വർഷം പുതുക്കണോ?'), ('A', 'A', 'ഉദ്യമിന് പുതുക്കൽ ആവശ്യമില്ല.'), ('V', 'wide', 'വിവരങ്ങൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.')],
 'പുതുക്കൽ വേണ്ട\nവിവരങ്ങൾ മാറ്റുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ വർഷം തോറും പുതുക്കേണ്ട ആവശ്യമുണ്ടോ? അറിയേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Is there any need to renew Udyam registration every year? Things to know. Comment your questions below.',
 cap_mg='Udyam registration varsham thorum puthukenda avashyamundo? arinjirikenda karyangal. ningalude sanchayangal thazhe comment cheyoo.')

duo('yd155', 'trader_ud', 'A', 'office', 'ഈ സുഹൃത്തിന്\nഉദ്യം അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ കട തുടങ്ങാൻ പോവുകയാണ്.'), ('V', 'V', 'നേഹ, ഇതിന് രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഉദ്യം എടുത്താൽ പല ആനുകൂല്യങ്ങളും കിട്ടും.'), ('V', 'wide', 'ഇത് ഉടൻ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന\nഈ സുഹൃത്തിന് അയക്കൂ', topics.CTAS['ud'][1], theme='new',
 cap_ml='പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വിവരം അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Send this information to your friend who is starting a new business. Comment your questions below.',
 cap_mg='Puthiya business thudanguna suhruthinu ee vivaram ayachu kodukoo. ningalude sanchayangal thazhe comment cheyoo.')

