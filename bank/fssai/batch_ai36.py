# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd208', 'home_baker', 'B', 'home', 'വീട്ടുപ്പണി കൂട്ടാൻ പുതിയ\nFSSAI നിബന്ധനയോ?', [('A', 'wide', 'അരുണേ, വീട്ടിലെ കേക്ക് ബിസിനസിന് FSSAI പെർപെച്വൽ രജിസ്ട്രേഷൻ വന്നു.'), ('V', 'V', 'സ്നേഹേ, അപ്പോ ഇനി പുതുക്കാൻ പണം അടയ്ക്കേണ്ടതില്ലേ?'), ('A', 'A', 'രജിസ്ട്രേഷൻ കാലാവധി തീരില്ല, പക്ഷേ വാർഷിക അടവ് വേണം.'), ('V', 'wide', 'ലൈസൻസ് എടുക്കും മുൻപ് FoSCoS പോർട്ടൽ പരിശോധിക്കണം.')],
 'നിയമങ്ങൾ കൃത്യമായി\nമനസ്സിലാക്കി മുന്നോട്ട് പോകാം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='വീട്ടിൽ ഉണ്ടാക്കുന്ന ഭക്ഷ്യവസ്തുക്കൾ വിൽക്കുമ്പോഴും FSSAI നിബന്ധനകൾ അറിയേണ്ടതുണ്ട്. പുതിയ രീതി അനുസരിച്ച് ലൈസൻസുകൾക്ക് പെർപെച്വൽ കാലാവധിയുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ ഇവിടെ ചോദിക്കൂ?',
 cap_en='FSSAI rules apply even for home bakers. Know the latest compliance details under FoSCoS portal. What doubts do you have?',
 cap_mg='Veettil undakkunna bakshyam vilkkumbozhum FSSAI niyamangal ariyanam. Pudiya reethi anusarichu licence validity maarittundu. Ningalude doubt comment cheyyu?')

duo('fsd209', 'cloud_kitchen', 'B', 'office', 'ക്ലൗഡ് കിച്ചണ് ഒരു ലൈസൻസ്\nമാത്രം മതിയോ?', [('A', 'wide', 'രാഹുലേ, ക്ലൗഡ് കിച്ചൻ നടത്തുമ്പോൾ ഓരോ യൂണിറ്റിനും FSSAI വേണം.'), ('V', 'V', 'നേഹ, രണ്ട് സ്ഥലത്തുണ്ടെങ്കിൽ ഒരു നമ്പർ ഉപയോഗിച്ചൂടെ?'), ('A', 'A', 'ഇല്ല, ഒരു അഡ്രസിന് ഒരു ലൈസൻസ് എന്നതാണ് നിയമം.'), ('V', 'wide', 'സ്ഥലം മാറിയാൽ അതേ നമ്പർ അപ്ഡേറ്റ് ചെയ്യാം.')],
 'ഓരോ യൂണിറ്റിനും\nവ്യത്യസ്ത ലൈസൻസ് വേണം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചൻ നടത്തുന്നവർ ഓരോ സ്ഥലത്തെ യൂണിറ്റിനും വേറെ ലൈസൻസ് എടുക്കണം. ബിസിനസ്സ് അഡ്രസ്സ് മാറുമ്പോൾ നമ്പർ നിലനിൽക്കും. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Cloud kitchens need separate licences for each location. Keep your business compliant without hassle. Have questions? Comment below.',
 cap_mg='Cloud kitchen nadathunnavar oro sthalaththe unitinum veverey licence edukkanam. Sthalam maarukayanenkil number maarilla. Ningalkku enthanu samshayam?')

duo('fsd210', 'packaged_food', 'A', 'library', 'പാക്കറ്റിൽ കാണുന്ന 14 അക്കം\nഎന്തിനാണ്?', [('A', 'wide', 'അനൂപേ, പാക്ക് ചെയ്ത ഭക്ഷണത്തിൽ FSSAI 14 ഡിജിറ്റ് നമ്പർ നിർബന്ധമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ചെറിയ ബിസിനസുകാർക്കും ഈ നമ്പർ പ്രിന്റ് ചെയ്യണമെന്നുണ്ടോ?'), ('A', 'A', 'ഉണ്ട്, രജിസ്ട്രേഷൻ നമ്പറും ലേബലിൽ ചേർത്തേ തീരൂ.'), ('V', 'wide', 'നിയമം പാലിക്കാത്ത ഉൽപ്പന്നങ്ങൾ വിപണിയിൽ വിൽക്കരുത്.')],
 'ലേബലിലെ 14 അക്കം\nഉപഭോക്താവിൻ്റെ സുരക്ഷയാണ്', topics.CTAS['fssai'][0], theme='new',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷ്യ ഉൽപന്നങ്ങളിൽ 14 അക്ക FSSAI നമ്പർ പ്രിന്റ് ചെയ്യേണ്ടത് നിർബന്ധമാണ്. ചെറുകിട സ്ഥാപനങ്ങൾക്കും ഇത് ബാധകമാണ്. ഭക്ഷണ ബിസിനസ്സ് ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Printing the 14-digit FSSAI number on food packages is mandatory. Ensure all label guidelines are followed properly. Send this to a friend running a food business.',
 cap_mg='Pack cheytha bakshya uthpadangalil 14 digit FSSAI number print cheyyanam. Cherukida samrambhakarum ithu paalikanam. Food business thudangan agrahikkunna suhruthinayachu kodukkoo.')

duo('fsd211', 'cafe_owner', 'B', 'rooftop', 'കഫേയിലെ വെള്ളം പരിശോധിക്കേണ്ട\nകാര്യമുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, കഫേയിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിന് IS 10500 പരിശോധന വേണം.'), ('V', 'V', 'ആര്യേ, വാട്ടർ അതോറിറ്റിയുടെ വാട്ടർ കണക്ഷൻ ആണെങ്കിലും പരിശോധിക്കണോ?'), ('A', 'A', 'നഗരസഭയുടെ ബിൽ കയ്യിലുണ്ടെങ്കിൽ വേറെ ടെസ്റ്റ് റിപ്പോർട്ട് വേണ്ട.'), ('V', 'wide', 'മറ്റ് സ്രോതസ്സുകളാണെങ്കിൽ ഒരു വർഷത്തിനുള്ളിലെ റിപ്പോർട്ട് വേണം.')],
 'ഭക്ഷണ ശുചിത്വത്തിൽ\nവെള്ളത്തിന്റെ ഗുണനിലവാരം\nപ്രധാനം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='കഫേകളിലും റെസ്റ്റോറന്റുകളിലും ഉപയോഗിക്കുന്ന വെള്ളത്തിന്റെ ഗുണനിലവാരം ഉറപ്പാക്കണം. മുൻസിപ്പൽ വെള്ളമാണെങ്കിൽ ബില്ലുകൾ സൂക്ഷിച്ചാൽ മതിയാകും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Water used in food businesses must meet safety standards. Municipal water bills are sufficient proof. Comment FOOD to know more details.',
 cap_mg='Cafeyil upayogikkunna vellam IS 10500 standard anusarichulla akayirakkanam. Municipal bill ullavarkku prathyeka report vendathilla. Comment FOOD for details.')
