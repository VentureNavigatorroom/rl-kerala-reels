# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd152', 'food_brand', 'B', 'home', 'ബ്രാൻഡ് ലേബലിൽ ® ചിഹ്നം\nഇപ്പോൾ ഉപയോഗിക്കാമോ?', [('A', 'wide', 'അരുണേ, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത പിറ്റേന്ന് ലേബലിൽ ® ചിഹ്നം ഇടാമോ?'), ('V', 'V', 'സ്നേഹേ, അപേക്ഷ കൊടുത്താൽ ഉടൻ ® ചിഹ്നം വെക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇല്ല, അപേക്ഷിച്ചാൽ TM ചിഹ്നവും രജിസ്ട്രേഷൻ കിട്ടിയാൽ മാത്രമേ ® ഉപയോഗിക്കാവൂ.'), ('V', 'wide', 'തെറ്റായി ® ചിഹ്നം ഉപയോഗിക്കുന്നത് നിയമവിരുദ്ധമാണ്.')],
 'അപേക്ഷിച്ചാൽ TM ചിഹ്നം,\nരജിസ്ട്രേഷൻ കിട്ടിയാൽ ®.', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകിയ ഉടൻ TM ചിഹ്നമാണ് ഉപയോഗിക്കേണ്ടത്. രജിസ്ട്രേഷൻ പൂർത്തിയായ ശേഷം മാത്രമേ ® ചിഹ്നം ഉപയോഗിക്കാൻ പാടുള്ളൂ. ഇതിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Use the TM symbol after filing your trademark application. The R symbol can only be used after official registration. Do you have doubts about trademark status?',
 cap_mg='Application koduthal TM symbol mathrame use cheyyavu. Registration kittiyaal mathram R symbol vekkaam. Ningalkk doubt undo?')

duo('tmd153', 'salon_clinic', 'A', 'gym', 'ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നു!\nഎത്ര നാൾ സമയമുണ്ട്?', [('A', 'wide', 'ജസ്റ്റിനേ, ബ്രാൻഡിന്റെ ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നു, ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'റിയാ, മറുപടി നൽകാൻ സമയം കുറെ കാണുമല്ലോ അല്ലേ?'), ('A', 'A', 'ഇല്ല, ഒബ്ജക്ഷൻ നോട്ടീസ് വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് മറുപടി നൽകിയില്ലെങ്കിൽ അപേക്ഷ തള്ളിപ്പോകും.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ ഓർക്കുക,\n30 ദിവസത്തിനുള്ളിൽ മറുപടി.', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം. വൈകിയാൽ അപേക്ഷ ഉപേക്ഷിക്കപ്പെടാം. നിങ്ങളുടെ അപേക്ഷയുടെ സ്റ്റാറ്റസ് പരിശോധിച്ചോ?',
 cap_en='If you receive a trademark objection, you must file a reply within 30 days. Delaying it can lead to rejection. Have you checked your application status?',
 cap_mg='Trademark objection vannal 30 days ullil reply kodukkanam. Onnukoodi check cheydho?')

duo('tmd154', 'copied_brand', 'A', 'metro', 'ട്രേഡ്മാർക്ക് കാലാവധി കഴിഞ്ഞോ?\nഎപ്പോഴാണ് പുതുക്കേണ്ടത്?', [('A', 'wide', 'കിരണേ, ബ്രാൻഡിന്റെ ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ കിട്ടി, ഇത് ആയുഷ്കാലം മുഴുവൻ നിൽക്കുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഒരിക്കൽ കിട്ടിയാൽ പിന്നെ പുതുക്കേണ്ട ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഉണ്ട്, ട്രേഡ്മാർക്ക് 10 വർഷത്തേക്കാണ് സാധുതയുള്ളത്, അതിന് ശേഷം പുതുക്കണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് പുതുക്കിയാൽ ബ്രാൻഡ് പേര് എന്നെന്നും നിങ്ങളുടേതായിരിക്കും.')],
 'ട്രേഡ്മാർക്ക് കാലാവധി 10 വർഷം,\nമറക്കാതെ പുതുക്കുക.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ഒരു ട്രേഡ്മാർക്കിന്റെ സാധുത 10 വർഷമാണ്. അത് കഴിഞ്ഞ് പുതുക്കിയില്ലെങ്കിൽ ബ്രാൻഡ് സംരക്ഷണം നഷ്ടപ്പെടാം. നിങ്ങളുടെ ബ്രാൻഡിന്റെ കാലാവധി എപ്പോഴാണ് തീരുന്നത്?',
 cap_en="A registered trademark is valid for 10 years and can be renewed indefinitely. Don't forget to renew it on time. When does your trademark expire?",
 cap_mg='Trademark validity 10 years aanu. Adhu kazhinju renew cheyyanam. Ningalude brand validity eppozha thirunnadhu?')

duo('tmd155', 'food_brand', 'B', 'beach', 'ഒരേ ബ്രാൻഡ് പേര്\nവ്യത്യസ്ത ബിസിനസിന് സാദ്ധ്യമോ?', [('A', 'wide', 'നിഖിലേ, ഭക്ഷണ ബ്രാൻഡിന്റെ അതേ പേരിൽ വസ്ത്ര ബിസിനസ് തുടങ്ങാൻ പറ്റുമോ?'), ('V', 'V', 'ദിവ്യേ, രണ്ടും വ്യത്യസ്ത ബിസിനസ് അല്ലേ, കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'ട്രേഡ്മാർക്ക് 45 ക്ലാസുകളിലായി തിരിച്ചിട്ടുണ്ട്, ബിസിനസ് ചെയ്യുന്ന ക്ലാസിൽ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'മറ്റൊരു ക്ലാസിൽ അതേ പേര് വേറെ ഒരാൾക്ക് രജിസ്റ്റർ ചെയ്യാൻ സാധിച്ചേക്കാം.')],
 '45 ക്ലാസുകൾ ഉണ്ട്,\nനിങ്ങളുടെ ബിസിനസ് ക്ലാസ് ഏതാണ്?', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ 45 ക്ലാസുകളായാണ് വേർതിരിച്ചിരിക്കുന്നത്. നിങ്ങൾ ബിസിനസ് ചെയ്യുന്ന ശരിയായ ക്ലാസിലാണ് ഫയൽ ചെയ്യേണ്ടത്. ഗൾഫിൽ ബിസിനസ് നടത്തുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Trademarks are categorized into 45 classes. You must file under the specific classes in which you trade. Send this to a friend running a business in the Gulf.',
 cap_mg='Trademark 45 classes aayi thirichittund. Ningal business cheyyunna correct class-il file cheyyanam. Gulf-il business cheyyunna koottukaranu idhu ayachu kodukku.')
