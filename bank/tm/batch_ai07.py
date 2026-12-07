# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd047', 'd2c_brand', 'B', 'home', 'ഫയൽ ചെയ്തു,\nനാളെ മുതൽ ® ചിഹ്നം?', [('A', 'wide', 'അരുണേ, ഞാൻ ട്രേഡ്മാർക്ക് അപേക്ഷ കൊടുത്തു, ഇനി ലോഗോയിൽ ആ സിംബോൾ ഇടാം.'), ('V', 'V', 'സ്നേഹേ, അത് വലിയ തെറ്റാണ് സുഹൃത്തേ.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ഇടാൻ പറ്റുക?'), ('V', 'wide', 'അപ്പ്രൂവ് ആയി സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ മാത്രം ആർ സിംബോൾ ഇടാം.')],
 'ഫയൽ ചെയ്ത ഉടൻ\n® ചിഹ്നം ഇടരുത്.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടുന്നതുവരെ ആർ സിംബോൾ ഉപയോഗിക്കാൻ പാടില്ല. അപേക്ഷിച്ച ഉടൻ ടിഎം ചിഹ്നം വേണം ഉപയോഗിക്കാൻ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do not use the R symbol until you get the final registration certificate. Use the TM symbol after filing. Send this to someone who needs to know this rule.',
 cap_mg='Registration certificate kittunathu vare R symbol upayogikkaruth. Send this to a friend who needs to know this rule.')

duo('tmd048', 'salon_clinic', 'B', 'hospital', 'മെയിലിൽ വന്നു\nഒബ്ജക്ഷൻ നോട്ടിസ്?', [('A', 'wide', 'ജോസഫേ, ഞങ്ങളുടെ ബ്രാൻഡ് നെയിമിന് തടസ്സം വന്നിരിക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ആദ്യം പരിഭ്രാന്തരാകേണ്ട കാര്യമില്ല.'), ('A', 'A', 'പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'മുപ്പത് ദിവസത്തിനുള്ളിൽ കൃത്യമായി മറുപടി നൽകണം.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\nസമയം കളയാതെ മറുപടി നൽകുക.', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ നോട്ടിസ് ലഭിച്ചാൽ മുപ്പത് ദിവസത്തിനുള്ളിൽ മറുപടി നൽകേണ്ടതുണ്ട്. ഇത് സമയം വൈകിയാൽ അപേക്ഷ തള്ളാൻ ഇടയാകും. ഈ വിവരം ഒരു ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you receive a trademark objection, reply within thirty days without delay. Send this to a friend who runs a business.',
 cap_mg='Objection vannal 30 divasathinullil marupadi nalkanam. Send this to a friend who runs a business.')

duo('tmd049', 'app_founder', 'B', 'library', 'പത്ത് വർഷം\nകഴിഞ്ഞാൽ എന്ത്?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ ആപ്പിന്റെ ട്രേഡ്മാർക്ക് കാലാവധി തീരാറായി.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് പുതുക്കാൻ സാധിക്കുമല്ലോ.'), ('A', 'A', 'എങ്ങനെയാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'പത്ത് വർഷം കൂടുമ്പോൾ കൃത്യമായി റിന്യൂ ചെയ്യണം.')],
 'ട്രേഡ്മാർക്ക് കാലാവധി\nകൃത്യമായി പുതുക്കുക.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന് പത്ത് വർഷം വരെയാണ് കാലാവധി ഉള്ളത്. ഇത് കൃത്യസമയത്ത് പുതുക്കിയില്ലെങ്കിൽ സംരക്ഷണം നഷ്ടമാകും. ഈ വിവരം ഒരു ഫൗണ്ടർ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Trademark registration is valid for ten years and must be renewed on time. Send this to an app founder or business owner you know.',
 cap_mg='Trademark kalavathi 10 varsham aanu, athu pinne renew cheyyanam. Send this to a friend who runs a business.')

duo('tmd050', 'food_brand', 'B', 'rooftop', 'നാല് മാസം\nകഴിഞ്ഞു,\nഎതിർപ്പ് വന്നു?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ ജ്യൂസ് ബ്രാൻഡിനെതിരെ ജേണലിൽ ആരെങ്കിലും എതിർപ്പ് പറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, അതാണ് ഓപ്പോസിഷൻ.'), ('A', 'A', 'ഇനി എന്താണ് വഴി?'), ('V', 'wide', 'നാല് മാസത്തിനുള്ളിൽ അതിനുള്ള മറുപടി ഫയൽ ചെയ്യണം.')],
 'ജേണൽ പ്രസിദ്ധീകരണത്തിന് ശേഷം\nനാല് മാസമാണ് സമയം.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നതിനു ശേഷം നാല് മാസത്തിനുള്ളിൽ എതിർപ്പ് ഉന്നയിക്കാം അല്ലെങ്കിൽ മറുപടി നൽകാം. ഈ നിയമം പലപ്പോഴും ആളുകൾക്ക് അറിയാത്ത ഒന്നാണ്. ഈ വിവരം ഒരു സംരംഭകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Opposition can be filed within four months of journal publication. Send this to a business owner who needs to know.',
 cap_mg='Journal publication-nu shesham 4 masamanu opposition time. Send this to a business owner.')

duo('tmd051', 'copied_brand', 'A', 'metro', '45 ക്ലാസുകൾ\nഉണ്ടെന്ന്\nഅറിയാമോ?', [('A', 'wide', 'കിരണേ, ഞങ്ങൾ തുണിക്കട നടത്തി, ഫുഡ് ഐറ്റത്തിനും ആ പേര് വെക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, രണ്ടും വേറെ വേറെ ക്ലാസുകളിലാണ് വരുന്നത്.'), ('A', 'A', 'അപ്പോൾ എന്ത് വേണം?'), ('V', 'wide', 'വ്യാപാരം ചെയ്യുന്ന ക്ലാസിൽ തന്നെ ട്രേഡ്മാർക്ക് എടുക്കണം.')],
 'വ്യാപാരം ചെയ്യുന്ന ക്ലാസിൽ\nമാത്രം ഫയൽ ചെയ്യുക.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്കിൽ നാൽപ്പത്തഞ്ച് വ്യത്യസ്ത ക്ലാസുകൾ ഉണ്ട്. നിങ്ങൾ ഏത് ഉൽപ്പന്നമാണോ വിൽക്കുന്നത് ആ ക്ലാസിൽ വേണം രജിസ്റ്റർ ചെയ്യാൻ. ഈ വിവരം ഒരു ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='There are forty five classes in trademarks. You must file in the specific class where you trade. Send this to a business friend.',
 cap_mg='45 classes undu, njan trade cheyyunna class-il file cheyyanam. Send this to a business friend.')

duo('tmt052', 'food_brand', 'B', 'office', '3 കാര്യം:\nട്രേഡ്മാർക്ക്\nരഹസ്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ബ്രാൻഡ് രജിസ്റ്റർ ചെയ്യാൻ മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'നേഹ, അത് എന്തൊക്കെയാണ്?'), ('A', 'A', 'ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുക, ഒബ്ജക്ഷൻ വന്നാൽ മറുപടി നൽകുക, കൃത്യമായി റിന്യൂ ചെയ്യുക.'), ('V', 'wide', 'ഇത് കൃത്യമായി ചെയ്താൽ പേര് സുരക്ഷിതം.')],
 'ശരിയായ രീതിയിൽ\nബ്രാൻഡ് സംരക്ഷിക്കുക.', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷനിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ ഇതാണ്. ക്ലാസ് തിരഞ്ഞെടുപ്പ് മുതൽ റിന്യൂവൽ വരെ കൃത്യമായി പാലിക്കുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to keep in mind for trademark protection. Send this to a friend who is starting a business.',
 cap_mg='3 karyangal: class, objection, renewal. Send this to a friend who is starting a business.')

