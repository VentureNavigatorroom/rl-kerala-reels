# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd018', 'copied_brand', 'A', 'office', 'ബ്രാൻഡ് നെയിം രജിസ്റ്റർ ചെയ്താൽ\nബ്രാൻഡ് സുരക്ഷിതമാണോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേര് കിട്ടിയതോടെ ബ്രാൻഡ് സേഫ് ആയല്ലോ?'), ('V', 'V', 'നേഹ, അതല്ല കാര്യം! കമ്പനി പേര് ബ്രാൻഡിന് സംരക്ഷണം നൽകില്ല.'), ('A', 'A', 'അപ്പോ പേര് മറ്റൊരാൾ എടുത്താൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ വേറെ ഫയൽ ചെയ്യണം.')],
 'കമ്പനി പേരല്ല\nട്രേഡ്മാർക്ക് വേണം', topics.CTAS['tm'][0], theme='crm',
 cap_ml='കമ്പനി പേര് കിട്ടിയത് കൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല. ട്രേഡ്മാർക്ക് വേറെ തന്നെ ഫയൽ ചെയ്യണം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Company name approval does not protect your brand name. You must file for a trademark separately. Got questions?',
 cap_mg='Company name kittiyathu kondu mathram brand safe aakilla. Trademark vere thanne file cheyyanam. doubts undo?')

duo('tmd019', 'd2c_brand', 'B', 'home', 'ഫയൽ ചെയ്ത ഉടൻ\n® ചിഹ്നം വെയ്ക്കാമോ?', [('A', 'wide', 'അരുണേ, ബ്രാൻഡ് ഫയൽ ചെയ്ത പിറ്റേന്ന് ® ചിഹ്നം വെച്ചോട്ടെ?'), ('V', 'V', 'സ്നേഹേ, പാടില്ല! ഫയൽ ചെയ്താൽ TM ചിഹ്നം മാത്രമേ പാടുള്ളൂ.'), ('A', 'A', '® ചിഹ്നം എപ്പോഴാ ഉപയോഗിക്കുക?'), ('V', 'wide', 'സർട്ടിഫിക്കറ്റ് കിട്ടി രജിസ്ട്രേഷൻ കഴിയുമ്പോൾ മാത്രം.')],
 'ഫയൽ ചെയ്താൽ TM\nരജിസ്റ്റർ ചെയ്താൽ ®', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്താൽ TM ചിഹ്നവും രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ ® ചിഹ്നവുമാണ് ഉപയോഗിക്കേണ്ടത്. നിങ്ങളുടെ ബ്രാൻഡ് രജിസ്റ്റർ ചെയ്തതാണോ?',
 cap_en='Use TM symbol after filing and R symbol only after registration is complete. Is your brand registered?',
 cap_mg='Trademark file cheythal TM symbolum registration poorthiyaayal R symbolum aanu upayogikkendathu. Ningalude brand registered aano?')

duo('tmd020', 'salon_clinic', 'B', 'gym', 'സലൂൺ ബ്രാൻഡിന്\nക്ലാസ് എങ്ങനെ തിരഞ്ഞെടുക്കും?', [('A', 'wide', 'ജസ്റ്റിനേ, സലൂണിന്റെ പേര് ഒരൊറ്റ ക്ലാസിൽ ഫയൽ ചെയ്താൽ പോരേ?'), ('V', 'V', 'റിയാ, നിങ്ങൾ ചെയ്യുന്ന ബിസിനസ് ഏതാണോ ആ ക്ലാസ് വേണം.'), ('A', 'A', 'ആകെ എത്ര ക്ലാസുകൾ ഉണ്ട് ട്രേഡ്മാർക്കിൽ?'), ('V', 'wide', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്. കൃത്യം ക്ലാസ് നോക്കണം.')],
 'കൃത്യമായ ക്ലാസിൽ\nഫയൽ ചെയ്യുക', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്കിൽ ആകെ 45 ക്ലാസുകൾ ഉണ്ട്. നിങ്ങൾ ബിസിനസ് ചെയ്യുന്ന കൃത്യമായ ക്ലാസിൽ വേണം ഫയൽ ചെയ്യാൻ. നിങ്ങളുടെ ക്ലാസ് അറിയാമോ?',
 cap_en='There are 45 classes in trademark. You must file in the specific classes you trade in. Do you know your class?',
 cap_mg='Trademarkil aake 45 classes undu. Ningal business cheyyunna krithyamaya classil venam file cheyyaan. Ningalude class ariyaamo?')

duo('tmd021', 'food_brand', 'B', 'home', 'ഒബ്ജക്ഷൻ വന്നാൽ\nഎത്ര ദിവസം സമയമുണ്ട്?', [('A', 'wide', 'അരുണേ, ട്രേഡ്മാർക്കിന് ഒബ്ജക്ഷൻ വന്നു! ഇനി സമയം ഉണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, പേടിക്കേണ്ട, മറുപടി നൽകാൻ 30 ദിവസമുണ്ട്.'), ('A', 'A', 'വൈകിയാൽ അപേക്ഷ ക്യാൻസൽ ആകുമോ?'), ('V', 'wide', 'അതെ, 30 ദിവസത്തിനകം കൃത്യമായി മറുപടി നൽകണം.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസത്തിനകം മറുപടി', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകണം. നിങ്ങളുടെ അപേക്ഷയിൽ ഒബ്ജക്ഷൻ ഉണ്ടോ?',
 cap_en='If you get a trademark objection, you must reply within 30 days. Is there an objection on your application?',
 cap_mg='Trademark apekshayil objection vannaal 30 divasathinakam marupadi nalkanam. Ningalude apekshayil objection undo?')

duo('tmd022', 'app_founder', 'A', 'office', 'ട്രേഡ്മാർക്ക് എത്ര വർഷം\nവാലിഡ് ആയിരിക്കും?', [('A', 'wide', 'രാഹുലേ, ആപ്പിന്റെ ട്രേഡ്മാർക്ക് എത്ര കൊല്ലത്തേക്ക് കിട്ടും?'), ('V', 'V', 'നേഹ, ഒരിക്കൽ കിട്ടിയാൽ 10 വർഷം വാലിഡിറ്റി ഉണ്ടാകും.'), ('A', 'A', '10 കൊല്ലം കഴിഞ്ഞാൽ ഇത് നഷ്ടപ്പെടുമോ?'), ('V', 'wide', 'ഇല്ല, 10 കൊല്ലം കൂടുമ്പോൾ പുതുക്കാവുന്നതാണ്.')],
 '10 വർഷം വാലിഡിറ്റി\nതുടർന്ന് പുതുക്കാം', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന് 10 വർഷത്തെ വാലിഡിറ്റി ഉണ്ട്. അത് കഴിഞ്ഞ് പുതുക്കാൻ സാധിക്കും. നിങ്ങളുടെ ബ്രാൻഡ് സംരക്ഷിച്ചോ?',
 cap_en='Trademark registration is valid for 10 years and can be renewed. Have you protected your brand?',
 cap_mg='Trademark registrationu 10 varshathe validity undu. Athu kazhinju puthukkaan saadhikkum. Ningalude brand samrakshicho?')

duo('tmd023', 'food_brand', 'A', 'metro', 'ജേണലിൽ വന്നാൽ\nഎതിർക്കാൻ സമയം എത്ര?', [('A', 'wide', 'കിരണേ, നമ്മുടെ പേരിൽ വേറൊരാൾ ഫയൽ ചെയ്തത് ജേണലിൽ വന്നു!'), ('V', 'V', 'അഞ്ജലീ, ജേണലിൽ പ്രസിദ്ധീകരിച്ചാൽ ഓപ്പോസിഷന് സമയമുണ്ട്.'), ('A', 'A', 'എത്ര മാസത്തിനുള്ളിൽ നമ്മൾ ഓപ്പോസ് ചെയ്യണം?'), ('V', 'wide', '4 മാസത്തിനുള്ളിൽ ഓപ്പോസിഷൻ ഫയൽ ചെയ്യണം.')],
 'ജേണലിൽ വന്നാൽ\n4 മാസം സമയം', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ച് 4 മാസത്തിനുള്ളിൽ ഓപ്പോസിഷൻ ഫയൽ ചെയ്യാം. ബ്രാൻഡ് ജേണൽ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Opposition can be filed within 4 months of journal publication. Do you monitor the trademark journal?',
 cap_mg='Trademark journalil prasiddheekarichu 4 maasathinullil opposition file cheyyaam. Brand journal shraddhikkaarundo?')

duo('tmt024', 'copied_brand', 'A', 'office', '3 കാര്യം:\nബ്രാൻഡ് ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ആദ്യം എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹ, വ്യാപാരം ചെയ്യുന്ന കൃത്യമായ ക്ലാസിൽ ഫയൽ ചെയ്യുക.'), ('A', 'A', 'ഫയൽ ചെയ്ത ഉടൻ ® ചിഹ്നം വെയ്ക്കാമോ?'), ('V', 'wide', 'ഇല്ല, ഫയൽ ചെയ്താൽ TM, രജിസ്റ്റർ ചെയ്താൽ ®.')],
 'ശരിയായ ക്ലാസ്\nശരിയായ ചിഹ്നം', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ബ്രാൻഡ് ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ ഓർക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ?',
 cap_en='3 important things to remember when trademarking your brand. Is your brand safe?',
 cap_mg='Brand trademark cheyyumbol orkkenda 3 pradhaana kaaryangal. Ningalude brand safe aano?')
