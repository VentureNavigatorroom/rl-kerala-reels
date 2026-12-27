# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd139', 'home_baker', 'B', 'home', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി\nവിൽക്കുമ്പോൾ ലൈസൻസ് വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് ചെറിയ രീതിയിൽ കേക്ക് ഉണ്ടാക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് FSSAI രജിസ്ട്രേഷൻ വേണോ എന്ന് സംശയമുണ്ട്.'), ('A', 'A', 'ഒന്നര കോടി വരെ ടേൺഓവർ ഉള്ളവർക്ക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'എന്നാൽ ഇത് എടുക്കാൻ മറക്കരുത്.')],
 'ചെറിയ യൂണിറ്റുകൾക്കും വേണം\nഅടിസ്ഥാന രജിസ്ട്രേഷൻ.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='വീട്ടിൽ ഭക്ഷണ സാധനങ്ങൾ ഉണ്ടാക്കി വിൽക്കുന്നവർക്കും FSSAI രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Home-based food businesses need registration too. Drop your questions in the comments.',
 cap_mg='വീട്ടിൽ നിന്ന് ഫുഡ് ബിസിനസ് ചെയ്യുന്നവർക്കും registration വേണം. doubts ഉണ്ടെങ്കിൽ comment ചെയ്യൂ.')

duo('fsd140', 'spice_exporter', 'A', 'library', 'സുഗന്ധവ്യഞ്ജനങ്ങൾ കയറ്റി അയക്കാൻ\nഏത് FSSAI വേണം?', [('A', 'wide', 'അനൂപേ, വിദേശത്തേക്ക് മസാലപ്പൊടികൾ കയറ്റി അയക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിന് ഏത് തരം ലൈസൻസ് ആണ് വേണ്ടത്?'), ('A', 'A', 'കയറ്റുമതി ചെയ്യുന്നവർക്ക് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('V', 'wide', 'ടേൺഓവർ എത്രയായാലും ഇത് ബാധകമാണ്.')],
 'കയറ്റുമതിക്ക് വേണം\nസെൻട്രൽ ലൈസൻസ്.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഇറക്കുമതിയും കയറ്റുമതിയും ചെയ്യുന്ന എല്ലാ ബിസിനസുകൾക്കും സെൻട്രൽ ലൈസൻസ് ആണ് വേണ്ടത്. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='All import and export food businesses require a central license. Comment FOOD to get details.',
 cap_mg='കയറ്റുമതി ചെയ്യുന്നവർക്ക് central license ആണ് വേണ്ടത്. കൂടുതൽ അറിയാൻ FOOD എന്ന് comment ചെയ്യൂ.')

duo('fst141', 'cafe_owner', 'A', 'rooftop', '3 കാര്യം:\nകഫേയിൽ FSSAI നമ്പർ വെക്കുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, കഫേ തുറക്കുമ്പോൾ ലൈസൻസ് നമ്പർ എവിടെയാണ് വെക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, ഉപഭോക്താക്കൾ കാണുന്ന രീതിയിൽ പ്രദർശിപ്പിക്കണം.'), ('A', 'A', 'പ്രധാന സ്ഥലത്ത് ബോർഡ് വെക്കുന്നത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇത് പരിശോധനകളിൽ സഹായകരമാകും.')],
 'ലൈസൻസ് നമ്പർ എല്ലായ്പ്പോഴും\nവ്യക്തമായി കാണിക്കണം.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='കഫേയിലും റെസ്റ്റോറന്റിലും ലൈസൻസ് നമ്പർ കൃത്യമായി പ്രദർശിപ്പിക്കണം. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Display your license number prominently at your eatery. Comment FSSAI for details.',
 cap_mg='കഫേയിൽ license number എല്ലാവരും കാണുന്ന പോലെ വെക്കണം. FSSAI എന്ന് comment ചെയ്യൂ.')

duo('fsd142', 'packaged_food', 'B', 'classroom', 'പാക്കറ്റിൽ 14 ഡിജിറ്റ് നമ്പർ\nഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ആദർശേ, ഉൽപ്പന്നങ്ങളുടെ പാക്കറ്റിൽ നമ്പർ കൊടുത്തിട്ടുണ്ട്.'), ('V', 'V', 'നിമ്മീ, ഇത് നിർബന്ധമാണോ എന്ന് ചിലർ ചോദിക്കാറുണ്ട്.'), ('A', 'A', '14 ഡിജിറ്റ് നമ്പർ പാക്കറ്റിൽ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.')],
 'പാക്കറ്റ് ഫുഡിൽ വേണം\n14 ഡിജിറ്റ് നമ്പർ.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണങ്ങളിൽ 14 ഡിജിറ്റ് FSSAI നമ്പർ കൃത്യമായി അച്ചടിച്ചിരിക്കണം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Packaged food items must display the 14-digit license number. Comment FOOD for info.',
 cap_mg='പാക്ക് ചെയ്ത ഫുഡിൽ 14 digit number mandatory ആണ്. FOOD എന്ന് comment ചെയ്യൂ.')

duo('fsd144', 'cloud_kitchen', 'B', 'metro', 'ഡെലിവറി ആപ്പിൽ വിൽക്കാൻ\nഎന്ത് ലൈസൻസ് വേണം?', [('A', 'wide', 'കിരണേ, ഓൺലൈൻ ആപ്പുകൾ വഴി ഫുഡ് വിൽക്കാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് പ്രത്യേക അനുമതി ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഇ-കൊമേഴ്സ് വിഭാഗത്തിൽ ലൈസൻസ് എടുക്കണം.'), ('V', 'wide', 'ആപ്പുകളിൽ ലിസ്റ്റ് ചെയ്യാൻ ഇത് വേണം.')],
 'ഓൺലൈൻ വിൽപ്പനയ്ക്ക് വേണം\nഇ-കൊമേഴ്സ് ലൈസൻസ്.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഡെലിവറി ആപ്പുകൾ വഴി ഫുഡ് വിൽക്കുന്നവർ ഇ-കൊമേഴ്സ് വിഭാഗത്തിൽ ലൈസൻസ് എടുക്കണം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Selling through delivery apps requires an e-commerce category license. Comment FOOD.',
 cap_mg='online delivery apps വഴി വിൽക്കാൻ e-commerce license വേണം. FOOD എന്ന് comment ചെയ്യൂ.')

