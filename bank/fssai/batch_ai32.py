# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd182', 'home_baker', 'A', 'home', '80 ലക്ഷം ടേൺഓവർ.\nകയ്യിൽ പഴയ FSSAI രജിസ്ട്രേഷൻ.\nപുതിയ ലൈസൻസ് വേണോ?', [('A', 'wide', 'അരുണേ, ടേൺഓവർ ഒന്നര കോടി വരെയാണ് പുതിയ നിയമത്തിൽ രജിസ്ട്രേഷൻ.'), ('V', 'V', 'സ്നേഹേ, അപ്പോൾ സ്റ്റേറ്റ് ലൈസൻസ് ആവശ്യമില്ലേ?'), ('A', 'A', 'ഇല്ല, ഒന്നര കോടിക്ക് താഴെയാണെങ്കിൽ രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'പോർട്ടലിൽ നോക്കി തരം കൃത്യമായി മനസ്സിലാക്കുക.')],
 'പരിധി നോക്കുക,\nശരിയായത് തിരഞ്ഞെടുക്കുക.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഹോം ബേക്കറിക്ക് ഒന്നര കോടി വരെ ടേൺഓവർ ഉള്ളപ്പോൾ രജിസ്ട്രേഷൻ മതിയാകും. പുതിയ നിയമത്തിലെ പരിധികൾ പരിശോധിക്കൂ.',
 cap_en='Check your turnover limit for FSSAI registration. Up to 1.5 crore is basic registration.',
 cap_mg='Turnover 1.5 crore vare registration mathi. Puthiya niyamangal parishodhikkuka.')

duo('fsd183', 'cloud_kitchen', 'B', 'office', 'രണ്ടാമത്തെ കിച്ചൺ.\nപഴയ ലൈസൻസ് മതിയോ?\nFoSCoS പോർട്ടൽ പരിശോധിക്കൂ', [('A', 'wide', 'രാഹുലേ, രണ്ട് സ്ഥലത്താണ് യൂണിറ്റ് എങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹ, ഓരോ പ്രിമിസിസിനും പ്രത്യേകം ലൈസൻസ് വേണം.'), ('A', 'A', 'ഒരേ ലൈസൻസ് എല്ലാ സ്ഥലത്തും ഉപയോഗിക്കാൻ പറ്റില്ല.'), ('V', 'wide', 'ഓരോ യൂണിറ്റിനും പ്രത്യേകം രജിസ്ട്രേഷൻ എടുക്കുക.')],
 'പ്രിമിസിസ് മാറുമ്പോൾ,\nലൈസൻസ് മാറ്റുക.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഓരോ പുതിയ പ്രിമിസിസിനും പ്രത്യേകം FSSAI ലൈസൻസ് എടുക്കണം. ഒരേ ലൈസൻസ് വേറെ യൂണിറ്റിൽ ഉപയോഗിക്കാൻ പറ്റില്ല.',
 cap_en='Separate FSSAI licence is needed for each kitchen premises. One licence cannot cover multiple units.',
 cap_mg='Ororo kitchen-um thanne license venam. Oru license vechu ella sthalathum nadathaan patilla.')

duo('fsd185', 'cafe_owner', 'B', 'rooftop', 'കഫേ തുറന്നു.\nFSSAI നമ്പർ എവിടെ\nപ്രദർശിപ്പിക്കണം?', [('A', 'wide', 'ശ്യാമേ, കസ്റ്റമർ കാണുന്ന സ്ഥലത്ത് നമ്പർ വെക്കണോ?'), ('V', 'V', 'ആര്യേ, ഉപഭോക്താക്കൾക്ക് കാണുന്ന രീതിയിൽ പ്രദർശിപ്പിക്കണം.'), ('A', 'A', 'ഭക്ഷണം സ്റ്റോർ ചെയ്യുന്നിടത്തും ഇത് ബാധകമാണോ?'), ('V', 'wide', 'ഭക്ഷണം ഉണ്ടാക്കുന്ന സ്ഥലത്തും ഇത് നിർബന്ധമാണ്.')],
 'നമ്പർ പ്രദർശിപ്പിക്കുക,\nവ്യക്തത ഉറപ്പാക്കുക.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഭക്ഷണം സൂക്ഷിക്കുന്നതും വിൽക്കുന്നതുമായ സ്ഥലങ്ങളിൽ FSSAI ലൈസൻസ് നമ്പർ കൃത്യമായി പ്രദർശിപ്പിച്ചിരിക്കണം.',
 cap_en='Display your FSSAI registration number prominently in every food preparation and storage premises.',
 cap_mg='License number sthalathu kanikkunna reethiyil display cheyyuka.')

duo('fsd187', 'cloud_kitchen', 'A', 'metro', 'പുതിയ ഉൽപ്പന്നങ്ങൾ\nലൈസൻസിൽ ചേർത്തോ?\nFoSCoS പരിശോധന', [('A', 'wide', 'കിരണേ, പുതിയ വിഭവം ഉണ്ടാക്കാൻ തുടങ്ങുമ്പോൾ എന്ത് ചെയ്യണം?'), ('V', 'V', 'അഞ്ജലീ, ലൈസൻസിൽ ആ ഉൽപ്പന്നം മോഡിഫിക്കേഷൻ വഴി ചേർക്കണം.'), ('A', 'A', 'നേരത്തെ ഉൽപ്പന്നം ഉണ്ടാക്കാൻ പാടില്ലേ?'), ('V', 'wide', 'അംഗീകാരം ലഭിച്ച ശേഷം മാത്രം ഉൽപ്പന്നം ഉണ്ടാക്കുക.')],
 'ഉൽപ്പന്ന മാറ്റങ്ങൾ\nഉടൻ അപ്ഡേറ്റ് ചെയ്യുക.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പുതിയ ഭക്ഷണ ഉൽപ്പന്നങ്ങൾ നിർമ്മിക്കുന്നതിന് മുൻപ് FoSCoS പോർട്ടൽ വഴി ലൈസൻസിൽ മോഡിഫിക്കേഷൻ ചെയ്യണം.',
 cap_en='Endorse new products on your FSSAI licence through modification before starting production.',
 cap_mg='Puthiya product undakkum munpu license-il modification cheythu chernnaal mathi.')
