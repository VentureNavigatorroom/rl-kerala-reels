# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd160', 'cloud_kitchen', 'A', 'office', 'കമ്പ്യൂട്ടർ സിസ്റ്റം തന്നെ\nപരിശോധിക്കും ഇൻസ്പെക്ഷൻ എപ്പോൾ?', [('A', 'wide', 'രാഹുലേ, കുറഞ്ഞ പരാതിയുള്ള ബിസിനസുകൾക്ക് പരിശോധന കുറവാണ്.'), ('V', 'V', 'നേഹ, അതെങ്ങനെയാണ് സിസ്റ്റം കണ്ടുപിടിക്കുന്നത്?'), ('A', 'A', 'കപ്ലയൻസ് ഹിസ്റ്ററിയുടെ അടിസ്ഥാനത്തിലാണ് ഈ പരിശോധന.'), ('V', 'wide', 'കൃത്യമായി നിയമങ്ങൾ പാലിച്ചാൽ പരിശോധനകൾ എളുപ്പമാകും.')],
 'നിയമങ്ങൾ പാലിക്കൂ\nപരിശോധന കുറയ്ക്കാം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ബിസിനസിന്റെ കപ്ലയൻസ് ഹിസ്റ്ററി നോക്കിയാണ് സിസ്റ്റം പരിശോധന നിശ്ചയിക്കുന്നത്. FSSAI സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Compliance history decides the frequency of computer-assisted inspections. What are your doubts about FSSAI?',
 cap_mg='Compliance history nokkiyanu inspection. Enthaanu ningalude samshayam?')

duo('fsd161', 'spice_exporter', 'A', 'rooftop', 'വെള്ളം ഉപയോഗിക്കുമ്പോൾ\nഈ പരിശോധന നിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, ഉത്പന്നങ്ങളിൽ ചേർത്ത വെള്ളം വർഷത്തിലൊരിക്കൽ പരിശോധിക്കണം.'), ('V', 'V', 'ആര്യേ, ഏത് ലാബിൽ നിന്നാണ് ഈ പരിശോധന ചെയ്യേണ്ടത്?'), ('A', 'A', 'ബിഐഎസ് നിലവാരത്തിലുള്ള ലാബിൽ നിന്നോ അല്ലെങ്കിൽ മുൻസിപ്പൽ ബില്ലോ വേണം.'), ('V', 'wide', 'വെള്ളത്തിന്റെ ഗുണനിലവാരം ഉറപ്പാക്കാൻ ഇത് ആവശ്യമാണ്.')],
 'വെള്ളം പരിശോധിക്കൂ\nഗുണനിലവാരം ഉറപ്പാക്കൂ', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ഭക്ഷണത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളം കൃത്യമായി പരിശോധിച്ചിരിക്കണം. FSSAI സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Water used as an ingredient must meet BIS standards. Drop your questions below.',
 cap_mg='Vellam strict aayi test cheyyanam. Sambandhicha samshyangal comment cheyyoo.')

duo('fsd162', 'home_baker', 'B', 'home', 'പാക്കറ്റിൽ വെള്ളിയാഴ്ച തീയതി വെച്ചു\nഈ തെറ്റ് ഒഴിവാക്കൂ', [('A', 'wide', 'അരുണേ, പാക്കറ്റ് ചെയ്ത ഭക്ഷണത്തിൽ എല്ലാ വിവരങ്ങളും ഉണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, പേരും ചേരുവകളും മാത്രമാണ് ഞാൻ എഴുതിയത്.'), ('A', 'A', 'അലർജി വിവരങ്ങളും തീയതിയും ലേബലിൽ വേണം.'), ('V', 'wide', 'കൃത്യമായ ലേബലിംഗ് നിയമപരമായി നിർബന്ധമാണ്.')],
 'ലേബൽ ശ്രദ്ധിക്കൂ\nനിയമം പാലിക്കൂ', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷണ പാക്കറ്റുകളിൽ അലർജി വിവരങ്ങളും കൃത്യമായ തീയതിയും ചേർക്കണം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Pre-packaged food labels must include allergen info and dates. Comment FOOD.',
 cap_mg='Labelsilallergen detailsum dateum venam. FOOD ennu comment cheyyoo.')

duo('fst163', 'cafe_owner', 'A', 'library', '3 കാര്യം:\nകഫേയിൽ ലൈസൻസ് ബോർഡ് വെച്ചോ?', [('A', 'wide', 'അനൂപേ, കടയിൽ ലൈസൻസ് നമ്പർ പ്രദർശിപ്പിച്ചിട്ടുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഞാൻ പേപ്പർ ഫയലിൽ വെച്ചിട്ടുണ്ട്.'), ('A', 'A', 'അല്ല, ഉപഭോക്താക്കൾ കാണുന്നിടത്ത് ഇത് വെക്കണം.'), ('V', 'wide', 'സുരക്ഷിതമായി ബിസിനസ് നടത്താൻ ഇത് പ്രധാനമാണ്.')],
 'ബോർഡ് വെക്കൂ\nവിശ്വാസം നേടൂ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='കഫേയിലും റെസ്റ്റോറന്റിലും ലൈസൻസ് നമ്പർ കൃത്യമായി പ്രദർശിപ്പിക്കണം. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Display your licence number prominently at the premises. Comment FSSAI.',
 cap_mg='Licence number display cheyyandi. FSSAI ennu comment cheyyoo.')

duo('fsd164', 'packaged_food', 'B', 'classroom', 'തെരുവ് കച്ചവടക്കാർക്ക്\nവേറെ ലൈസൻസ് വേണോ?', [('A', 'wide', 'ആദർശേ, സ്ട്രീറ്റ് വെൻഡർ ആക്ട് പ്രകാരം രജിസ്റ്റർ ചെയ്തവർക്ക് വേറെ ഫുഡ് ലൈസൻസ് വേണോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, അവർ ഇതിനകം തന്നെ രജിസ്റ്റർ ചെയ്തവരായി കണക്കാക്കപ്പെടും.'), ('A', 'A', 'പക്ഷേ ശുചിത്വ നിയമങ്ങൾ കൃത്യമായി പാലിക്കണം.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞു മാത്രം പ്രവർത്തിക്കുക.')],
 'നിയമം അറിയൂ\nവ്യാപാരം നടത്തൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='സ്ട്രീറ്റ് വെൻഡർ ആക്ടിൽ രജിസ്റ്റർ ചെയ്തവർക്ക് പ്രത്യേക ലൈസൻസ് ആവശ്യമില്ല. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Street vendors registered under the Act don't need a second registration. Comment FOOD.",
 cap_mg='Street vendors registered aayavarkku puthiya licence venda. FOOD ennu comment cheyyoo.')

duo('fsd165', 'cloud_kitchen', 'B', 'metro', 'ഡെലിവറി ആപ്പിൽ ലിസ്റ്റ് ചെയ്യാൻ\nഈ നമ്പർ വേണം', [('A', 'wide', 'കിരണേ, ഓൺലൈൻ ആപ്പിൽ ഫുഡ് വിൽക്കാൻ എന്താണ് വേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, അതിന് ഇ-കൊമേഴ്സ് വിഭാഗത്തിൽ പെടുന്ന ലൈസൻസ് വേണം.'), ('A', 'A', 'വിൽപ്പന നടത്തുമ്പോൾ ഈ നമ്പർ ആപ്പിൽ നൽകണം.'), ('V', 'wide', 'കൃത്യമായ നമ്പറില്ലെങ്കിൽ ആപ്പിൽ ലിസ്റ്റ് ചെയ്യാൻ പറ്റില്ല.')],
 'നമ്പർ നൽകൂ\nഓൺലൈനിൽ വിൽക്കൂ', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഡെലിവറി ആപ്പുകളിൽ ഫുഡ് വിൽക്കാൻ പ്രത്യേക ലൈസൻസ് വിഭാഗം വേണം. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Online food platforms require a proper licence category. Comment FSSAI.',
 cap_mg='Online delivery appsil vilkkan licence venam. FSSAI ennu comment cheyyoo.')

desk('fsk002', 'cloud_kitchen', 'A', 'രണ്ടാമത്തെ കിച്ചൺ\nതുടങ്ങിയാൽ ലൈസൻസ് വേണോ?', [('W', 'wide', 'രണ്ടാമത്തെ കിച്ചൺ തുടങ്ങിയാൽ പുതിയ FSSAI വേണോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. ഓരോ യൂണിറ്റിനും പ്രത്യേക ലൈസൻസ് വേണം.'), ('W', 'close', 'പഴയ നമ്പർ തന്നെ ഇതിനും ഉപയോഗിച്ചുകൂടേ?'), ('K', 'panel:cross', 'ഒരു പ്രിമിസിസിന് ഒരു ലൈസൻസ് നിയമമുണ്ട്.'), ('K', 'wide', 'സിമി പുതിയ യൂണിറ്റിനായി വെവ്വേറെയാണ് എടുത്തത്.'), ('W', 'think:laptop', 'വിലാസം മാറുമ്പോൾ നമ്പർ മാറുമോ?'), ('K', 'panel:tick', 'അഡ്രസ് മാറിയാലും പഴയ നമ്പർ തന്നെ നിലനിൽക്കും.'), ('K', 'panel:notice', 'എന്നാൽ പുതിയ ഉൽപ്പന്നങ്ങൾ മാറ്റങ്ങൾ വരുത്തി ചേർക്കണം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും.'), ('K', 'react:smile', 'എല്ലാം ഫോസ്\u200cകോസ് പോർട്ടലിലൂടെ എളുപ്പത്തിൽ ചെയ്യാം.'), ('W', 'close', 'ഇനി കൃത്യമായി ചെയ്യാൻ നോക്കാം.')],
 'ഓരോ യൂണിറ്റിനും\nലൈസൻസ് വേണം', topics.CTAS['fssai'][1], example='സിമി', theme='faq', opener='shop',
 cap_ml='രണ്ടാമതൊരു കിച്ചൺ കൂടി തുടങ്ങുമ്പോൾ FSSAI ലൈസൻസിനെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെ?',
 cap_en='Everything you need to know about separate FSSAI licenses for multiple kitchen premises.',
 cap_mg='Do you need a separate FSSAI license for a second kitchen unit? Learn the rules for premises licensing.')

