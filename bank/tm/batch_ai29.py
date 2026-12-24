# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd161', 'food_brand', 'A', 'home', '45 ക്ലാസുകളിൽ നമ്മൾ\nഏതാണ് തിരഞ്ഞെടുക്കേണ്ടത്?', [('A', 'wide', 'അരുണേ, പുതിയ ലേബലിൽ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യാൻ നോക്കുമ്പോൾ ആകെ കൺഫ്യൂഷനാണ്.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ വിഭാഗത്തിലും ഒന്നിച്ച് ഫയൽ ചെയ്യണോ അതോ ഓരോന്നായിട്ടോ?'), ('A', 'A', 'നമ്മുടെ ഉൽപ്പന്നം വിൽക്കുന്ന ശരിയായ ക്ലാസിൽ മാത്രം ഫയൽ ചെയ്യുക.'), ('V', 'wide', '45 ക്ലാസുകളിൽ നമ്മുടെ ബിസിനസ് വരുന്ന വിഭാഗം കൃത്യമായി നോക്കണം.')],
 'ശരിയായ ക്ലാസിൽ\nമാത്രം ഫയൽ ചെയ്യുക.', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യുമ്പോൾ 45 ക്ലാസുകളിൽ നിന്ന് എതാണ് തിരഞ്ഞെടുക്കേണ്ടത് എന്ന് സംശയമുണ്ടോ?',
 cap_en='Confused about choosing the right class out of 45 for your trademark filing?',
 cap_mg='Trademark file cheyyumbol 45 classesil ninnu ethannu theranjedukandathu ennu samshayamundo?')

duo('tmd162', 'salon_clinic', 'B', 'hospital', 'ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തു\nനാളെ ലേബലിൽ ® ഇടാമോ?', [('A', 'wide', 'ജോസഫേ, അപേക്ഷ കൊടുത്ത ഉടൻ തന്നെ ബോർഡിൽ ചെറിയ ആർ ചിഹ്നം ഇട്ടു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇങ്ങനെ ചെയ്യാൻ പറ്റുമോ അതോ നിയമം വേറെയാണോ?'), ('A', 'A', 'ഫയൽ ചെയ്തുകഴിഞ്ഞാൽ ടിഎം ചിഹ്നമേ ഉപയോഗിക്കാൻ പാടുകയുള്ളൂ.'), ('V', 'wide', 'ആർ ചിഹ്നം ഇടണമെങ്കിൽ രജിസ്ട്രേഷൻ പൂർണ്ണമായി കിട്ടണം.')],
 'രജിസ്ട്രേഷന് മുമ്പ്\nആർ ചിഹ്നം വേണ്ട.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='അപേക്ഷ കൊടുത്ത ഉടൻ ബ്രാൻഡിന് ഒപ്പം ആർ ചിഹ്നം ഉപയോഗിക്കാൻ പറ്റുമോ?',
 cap_en='Can you use the R symbol right after filing your trademark application?',
 cap_mg='Application kodutha udan brandinu oppam R symbol upayogikkan pattumo?')

