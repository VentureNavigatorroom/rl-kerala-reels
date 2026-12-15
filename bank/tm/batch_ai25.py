# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd139', 'food_brand', 'B', 'home', 'ഫയൽ ചെയ്ത പിറ്റേന്ന് ലേബലിൽ\nആർ സിംബൽ ഇടാമോ', [('A', 'wide', 'അരുണേ, ഫയൽ ചെയ്ത ഉടനെ ലേബലിൽ ആർ ചിഹ്നം ഇടാമോ?'), ('V', 'V', 'സ്നേഹേ, ഇടാൻ പാടില്ല, അപേക്ഷ കൊടുത്ത ശേഷം ടിഎം ചിഹ്നമാണ് ഇടേണ്ടത്.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം ഇടാൻ പറ്റുക?'), ('V', 'wide', 'മുഴുവൻ രജിസ്ട്രേഷനും കഴിഞ്ഞതിന് ശേഷം മാത്രമെ ആർ ചിഹ്നം ഇടാവൂ.')],
 'രജിസ്ട്രേഷൻ കഴിഞ്ഞാൽ മാത്രം\nആർ ചിഹ്നം ഇടുക', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ഉടൻ ആർ ചിഹ്നം ഉപയോഗിക്കാമോ? ഇല്ല, രജിസ്ട്രേഷൻ കഴിയണം.',
 cap_en='Can you use the R symbol right after filing a trademark? No, only after complete registration.',
 cap_mg='Trademark file cheytha udan R symbol upayogikkamo? Illa, registration kazhiyanam.')

duo('tmd140', 'salon_clinic', 'A', 'hospital', 'നാൽപത്തിയഞ്ച് ക്ലാസുകൾ അറിയാമോ\nനിങ്ങളുടെ ബിസിനസിന്', [('A', 'wide', 'ജോസഫേ, നമ്മുടെ ഉൽപ്പന്നം വരുന്ന ക്ലാസിൽ തന്നെയാണോ ഫയൽ ചെയ്തത്?'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെയാണ് നോക്കുന്നത്?'), ('A', 'A', 'മൊത്തം നാൽപത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ട്, നമ്മൾ വ്യാപാരം ചെയ്യുന്ന ക്ലാസിൽ വേണം ഫയൽ ചെയ്യാൻ.'), ('V', 'wide', 'തെറ്റായ ക്ലാസിൽ കൊടുത്താൽ പിന്നീട് പ്രശ്നമാകില്ലേ?')],
 'ശരിയായ ക്ലാസിൽ തന്നെ\nഫയൽ ചെയ്യുക', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്കിൽ നാൽപത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ട്. നിങ്ങളുടെ ബിസിനസ് ഏത് ക്ലാസിലാണ് വരുന്നത് എന്ന് നോക്കി ഫയൽ ചെയ്യുക.',
 cap_en='There are 45 trademark classes. Make sure to file in the exact class your business trades in.',
 cap_mg='Trademarkil 45 classes und. Ningalude business ethu classil aanu varunnathu ennu nokki file cheyyuka.')

duo('tmd141', 'app_founder', 'B', 'metro', 'മുപ്പത് ദിവസത്തിനുള്ളിൽ മറുപടി\nനൽകിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും', [('A', 'wide', 'കിരണേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'അഞ്ജലീ, വന്ന തീയതി മുതൽ മുപ്പത് ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം.'), ('A', 'A', 'വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നം ഉണ്ടോ?'), ('V', 'wide', 'അപേക്ഷ തള്ളിപ്പോകാൻ സാധ്യതയുണ്ട്.')],
 'മുപ്പത് ദിവസത്തിനുള്ളിൽ\nമറുപടി നൽകുക', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ ലെറ്റർ വന്നാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം. ഇല്ലെങ്കിൽ അപേക്ഷ തള്ളിയേക്കാം.',
 cap_en='If a trademark objection comes, reply within 30 days. Otherwise, the application may be abandoned.',
 cap_mg='Trademark objection letter vannal 30 ദിവസത്തിനകം marupadi nalkanam. Illenkil application thalliyeッカam.')

duo('tmd142', 'copied_brand', 'A', 'rooftop', 'ജേണലിൽ വന്നാൽ പിന്നെ\nനാല് മാസം ശ്രദ്ധിക്കണം', [('A', 'wide', 'ശ്യാമേ, ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നാൽ പിന്നെ പേര് സേഫ് അല്ലേ?'), ('V', 'V', 'ആര്യേ, അല്ല, ജേണലിൽ പ്രസിദ്ധീകരിച്ച് നാല് മാസത്തിനകം ആർക്കെങ്കിലും എതിർപ്പ് ഉന്നയിക്കാം.'), ('A', 'A', 'അതായത് ഓപ്പോസിഷൻ വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, ആ നാല് മാസം വളരെ ശ്രദ്ധയോടെ നോക്കണം.')],
 'ജേണൽ പ്രസിദ്ധീകരണത്തിന് ശേഷം\nനാല് മാസം ശ്രദ്ധിക്കുക', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ജേണലിൽ വന്നതിന് ശേഷം നാല് മാസമാണ് എതിർപ്പുകൾക്കുള്ള സമയം. ഈ സമയം പ്രത്യേകം ശ്രദ്ധിക്കുക.',
 cap_en='After journal publication, there is a 4-month window for opposition. Keep an eye on it.',
 cap_mg='Journalil vannathinu sesham 4 masamanu ethirppukalkulla samayam. Ee samayam prathyekam shraddikkuka.')

duo('tmt143', 'd2c_brand', 'A', 'library', '3 കാര്യം: ട്രേഡ്മാർക്ക്\nരജിസ്ട്രേഷനെക്കുറിച്ച് അറിയാൻ', [('A', 'wide', 'അനൂപേ, ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ എത്ര കാലത്തേക്ക് കിട്ടും?'), ('V', 'V', 'ഗ്രീഷ്മേ, പത്ത് വർഷത്തേക്കാണ് ഇതിന്റെ കാലാവധി.'), ('A', 'A', 'അതിനുശേഷം എന്തുചെയ്യണം?'), ('V', 'wide', 'കാലാവധി തീരുന്നതിന് മുമ്പ് പുതുക്കി എടുക്കണം.')],
 'പത്ത് വർഷം കഴിയുമ്പോൾ\nപുതുക്കാൻ മറക്കരുത്', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് പത്ത് വർഷത്തേക്ക് മാത്രമാണ് വാലിഡ്. അത് സമയത്തിന് പുതുക്കാൻ ശ്രദ്ധിക്കുക.',
 cap_en='A trademark is valid for 10 years. Remember to renew it on time.',
 cap_mg='Trademark 10 varshathekku mathramanu valid. Athu samayathinu puthukkan shraddikkuka.')

