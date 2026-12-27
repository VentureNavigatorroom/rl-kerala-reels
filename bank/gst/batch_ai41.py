# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd309', 'online_seller', 'B', 'rooftop', 'ബൗട്ടിക്കിൽ നിന്ന് ആദ്യ ഓൺലൈൻ ഓർഡർ\nവരുന്നു', [('A', 'wide', 'ശ്യാമേ, ബൗട്ടിക്കിൽ നിന്ന് ആദ്യ ഓൺലൈൻ ഓർഡർ വരുന്നു'), ('V', 'V', 'ആര്യേ, വേറെ സംസ്ഥാനത്തേക്ക് ആയതുകൊണ്ട് ജി.എസ്.ടി വേണോ?'), ('A', 'A', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ പരിധി നോക്കാതെ ജി.എസ്.ടി നിർബന്ധമാണ്'), ('V', 'wide', 'ആദ്യ വിൽപന മുതൽ ഇത് ബാധകമാണ്')],
 'സംസ്ഥാനത്തിന് പുറത്തേക്ക് ഓർഡർ\nജി.എസ്.ടി വേണം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് ഓൺലൈൻ വഴി സാധനങ്ങൾ വിൽക്കുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. ആദ്യ ഓർഡർ മുതൽ ഇത് ബാധകമാണ്. കൂടുതൽ അറിയാൻ ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Selling goods to other states online makes GST registration compulsory from the first sale itself. Comment GST to learn more.',
 cap_mg='Mattu sthagalekku online vazhi sadhanam vilkkumbol GST registration nirbandamanu. Adya order muthal ithu badhakamaku. Kooduthal ariyaan GST ennu comment cheyyoo.')

duo('gd310', 'trader', 'A', 'office', 'കടയുടെ വാടകക്കരാർ ഓഫീസിൽ\nകൊടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, കടയുടെ വാടകക്കരാർ ഓഫീസിൽ കൊടുക്കുമ്പോൾ'), ('V', 'V', 'നേഹ, ഉടമയുടെ എൻ.ഒ.സി വേണമെന്ന് ഓഫീസർ പറഞ്ഞാൽ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും'), ('V', 'wide', 'ഉടമയുടെ പ്രത്യേക അനുമതി ജി.എസ്.ടಿಗೆ ആവശ്യമില്ല')],
 'വാടകക്കരാർ മാത്രം മതി\nഎൻ.ഒ.സി ആവശ്യമില്ല', topics.CTAS['gst'][0], theme='crm',
 cap_ml='കടയുടെ ജി.എസ്.ടി രജിസ്ട്രേഷന് രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും. ഉടമയുടെ എൻ.ഒ.സി നിർബന്ധമല്ല. സംശയങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='A registered rent agreement alone is sufficient proof for GST registration. Owner NOC is not required. Comment GST for details.',
 cap_mg='Kadakkude GST registrationu registered rent agreement mathram mathiyakum. ഉടമയുടെ NOC nirbandamalla. Samsayangalkku GST ennu comment cheyyoo.')

duo('gd311', 'service_pro', 'B', 'library', 'സേവന മേഖലയിൽ ടേൺഓവർ ഇരുപത് ലക്ഷം\nകടക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, സേവന മേഖലയിൽ ടേൺഓവർ ഇരുപത് ലക്ഷം കടക്കുമ്പോൾ'), ('V', 'V', 'ഗ്രീഷ്മേ, കേരളത്തിന് പുറത്തേക്ക് സർവീസ് ചെയ്യുമ്പോൾ എന്താണ്?'), ('A', 'A', 'ഇന്റർ-സ്റ്റേറ്റ് സേവനങ്ങൾക്കും ഇരുപത് ലക്ഷം വരെ പരിധി ബാധകമാണ്'), ('V', 'wide', 'എന്നാൽ സാധനങ്ങൾക്ക് ഇത് ബാധകമല്ല')],
 'ഇന്റർ-സ്റ്റേറ്റ് സർവീസ്\nപരിധി ഇരുപത് ലക്ഷം', topics.CTAS['gst'][0], theme='new',
 cap_ml='കേരളത്തിന് പുറത്തേക്ക് സേവനങ്ങൾ നൽകുമ്പോൾ ഇരുപത് ലക്ഷം രൂപയുടെ പരിധി ബാധകമാണ്. സേവന മേഖലയിലെ നിയമങ്ങൾ അറിയാൻ ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Inter-state services remain exempt up to 20 lakh turnover. Comment GST to know the rules for service providers.',
 cap_mg='Keralathinu purathekku sevanangal nalkumbol irupathu laksham roopayude paridhi badhakamaku. Sevana mekhalayude niyamangal ariaan GST ennu comment cheyyoo.')

duo('gd312', 'new_company', 'B', 'rooftop', 'പുതിയ ബിസിനസിന് ജി.എസ്.ടി കിട്ടാൻ\nഎത്ര ദിവസം?', [('A', 'wide', 'ശ്യാമേ, പുതിയ ബിസിനസിന് ജി.എസ്.ടി കിട്ടാൻ എത്ര ദിവസം?'), ('V', 'V', 'ആര്യേ, ചിലപ്പോൾ മൂന്ന് ദിവസം കൊണ്ട് അപ്പ്രൂവൽ കിട്ടും'), ('A', 'A', 'കുറഞ്ഞ റിസ്ക് ഉള്ള അപേക്ഷകൾ വേഗത്തിൽ തീർപ്പാക്കും'), ('V', 'wide', 'പരിശോധന ആവശ്യമുണ്ടെങ്കിൽ മുപ്പത് ദിവസം വരെ ആകാം')],
 'അപ്പ്രൂവൽ സമയം\nമൂന്ന് മുതൽ മുപ്പത് ദിവസം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='കുറഞ്ഞ റിസ്ക് ഉള്ള ജി.എസ്.ടി അപേക്ഷകൾ മൂന്ന് പ്രവൃത്തി ദിവസത്തിനകം അംഗീകാരം ലഭിക്കാറുണ്ട്. കൂടുതൽ വിവരങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Low-risk GST applications get auto-approval within three working days. Comment GST for complete timelines.',
 cap_mg='Kuranja risk ulla GST abekshakal moonu pravruthi divasathinakum angeekaram labhikkarundu. Kooduthal vivarangalkku GST ennu comment cheyyoo.')

duo('gd315', 'trader', 'B', 'office', 'ബിസിനസ് താൽക്കാലികമായി നിർത്താൻ\nആഗ്രഹിക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് താൽക്കാലികമായി നിർത്താൻ ആഗ്രഹിക്കുമ്പോൾ'), ('V', 'V', 'നേഹ, ജി.എസ്.ടി രജിസ്ട്രേഷൻ എങ്ങനെ ഒഴിവാക്കും?'), ('A', 'A', 'കുടിശ്ശികകളും എല്ലാ റിട്ടേണുകളും തീർത്താൽ രജിസ്ട്രേഷൻ റദ്ദാക്കാം'), ('V', 'wide', 'ഓട്ടോമാറ്റിക് ആയി ഇത് പ്രോസസ്സ് ചെയ്യപ്പെടും')],
 'രജിസ്ട്രേഷൻ റദ്ദാക്കൽ\nഎങ്ങനെ എളുപ്പമാക്കാം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='എല്ലാ റിട്ടേണുകളും ഫയൽ ചെയ്ത് കുടിശ്ശികകൾ തീർത്താൽ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എളുപ്പത്തിൽ റദ്ദാക്കാം. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST registration can be cancelled smoothly once all pending returns and dues are cleared. Send this to a friend who needs it.',
 cap_mg='Ella returnukalum file cheythu kudishikakal theerthal GST registration eluppathil raddakkam. Snehitharkku ithu ayachu kodukkoo.')

