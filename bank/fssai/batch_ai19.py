# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd114', 'home_baker', 'B', 'home', 'വെള്ളത്തിന് ടെസ്റ്റ്\nവേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നവർ വെള്ളത്തിന്റെ ടെസ്റ്റ് സർട്ടിഫിക്കറ്റ് വെക്കണം.'), ('V', 'V', 'സ്നേഹേ, മുനിസിപ്പാലിറ്റി വെള്ളമാണെങ്കിൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'ബില്ല് കൈവശം ഉണ്ടെങ്കിൽ പ്രത്യേക ജല പരിശോധന ആവശ്യമില്ല.'), ('V', 'wide', 'സ്വകാര്യ സ്രോതസ്സ് ആണെങ്കിൽ ഒരു വർഷത്തിനകത്തെ റിപ്പോർട്ട് വേണം.')],
 'ശുദ്ധജല പരിശോധന\nകൃത്യമായി സൂക്ഷിക്കുക.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യ ഉൽപന്നങ്ങൾക്ക് ഉപയോഗിക്കുന്ന വെള്ളത്തിന്റെ ഗുണനിലവാരം പരിശോധിക്കേണ്ടതുണ്ട്. മുനിസിപ്പൽ വെള്ളത്തിന്റെ ബില്ല് ഉണ്ടെങ്കിൽ പ്രത്യേക പരിശോധന വേണമെന്നില്ല. ഇതുപോലുള്ള സംശയങ്ങൾ തീർക്കാൻ ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Water used as an ingredient in food preparation needs proper verification. Municipal supply bills keep you safe from separate tests, while private sources need annual reports. Comment FOOD to clear your doubts.',
 cap_mg='Vellathinte gunanilavaram parisohikkendathundu. Municipal vellathinte bill undengil prathyeka parisohana venamenilla. Ithupolaulla samshayangal theerkkan FOOD ennu comment cheyyoo.')

duo('fsd115', 'packaged_food', 'A', 'library', '14 അക്കം ഇല്ലെങ്കിൽ\nപിഴ വരും.', [('A', 'wide', 'അനൂപേ, പാക്കറ്റ് ഫുഡിൽ FSSAI നമ്പർ ചേർത്തില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് വലിയ പ്രശ്നമാകുമോ?'), ('A', 'A', 'വില്പന നടത്തിയാൽ വലിയ തുക പിഴയും തടവും വരാം.'), ('V', 'wide', 'ഡെലിവറി ആപ്പുകളും നമ്പർ നിർബന്ധമായും ചോദിക്കും.')],
 'പാക്കറ്റുകളിൽ നമ്പർ\nഇല്ലെങ്കിൽ സൂക്ഷിക്കുക.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണങ്ങളിൽ പതിനാല് അക്ക നമ്പർ നിർബന്ധമായും പ്രിന്റ് ചെയ്തിരിക്കണം. ഇത് ഇല്ലാതെ വിറ്റഴിച്ചാൽ വലിയ നിയമനടപടികൾ നേരിടേണ്ടി വരും. കൂടുതൽ വിവരങ്ങൾക്ക് ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Every packaged food item must display the fourteen digit FSSAI registration number clearly on the label. Selling without it invites severe penalties. Comment FOOD to learn more about packaging rules.',
 cap_mg='Pack cheytha bhakshangalil padinalu akka number nirbandhamayum print cheythirikkanam. Ithillathe vithenjil valiya niyamam nadapatikal nerendivarum. Kooduthal vivarangalkku FOOD ennu comment cheyyoo.')

duo('fsd116', 'cafe_owner', 'A', 'metro', 'സ്മൈലി റേറ്റിംഗ്\nഎങ്ങനെ കിട്ടും?', [('A', 'wide', 'കിരണേ, കഫേയുടെ പുറത്ത് ഫുഡ് സേഫ്റ്റി സ്മൈലി ബോർഡ് കണ്ടു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് എങ്ങനെയാണ് ലഭിക്കുന്നത്?'), ('A', 'A', 'അംഗീകൃത ഓഡിറ്റ് ഏജൻസി പരിശോധന നടത്തി റേറ്റിംഗ് നൽകും.'), ('V', 'wide', 'കൃത്യമായ ശുചിത്വം പാലിച്ചാൽ അഞ്ച് സ്മൈലി വരെ നേടാം.')],
 'ശുചിത്വ റേറ്റിംഗ്\nബിസിനസിന് കരുത്താണ്.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഭക്ഷ്യ ശാലകളിലെ ശുചിത്വ നിലവാരം കാണിക്കാൻ സ്മൈലി റേറ്റിംഗ് സഹായിക്കും. അംഗീകൃത ഏജൻസികൾ നടത്തുന്ന ഓഡിറ്റിന് ശേഷം ഈ റേറ്റിംഗ് ലഭിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Hygiene ratings with smiley boards help customers trust your cafe or restaurant easily. Recognised agencies audit your premises for this rating. Comment FOOD to know the audit process.',
 cap_mg='Bhakshya shalalakalile shuchithva nilavaram kaanikkaan smiley rating sahajikkum. Angeekrutha agencikal nadathunna auditinu sesham ee rating labhikkum. Ithinekkurichu kooduthal ariyaan FOOD ennu comment cheyyoo.')

duo('fst117', 'spice_exporter', 'A', 'rooftop', '3 കാര്യം:\nകയറ്റുമതി ലൈസൻസ്.', [('A', 'wide', 'ശ്യാമേ, സുഗന്ധവ്യഞ്ജനങ്ങൾ കയറ്റുമതി ചെയ്യാൻ എന്ത് വേണം?'), ('V', 'V', 'ആര്യേ, ഏത് തരം ലൈസൻസ് ആണ് എടുക്കേണ്ടത്?'), ('A', 'A', 'അമ്പത് കോടിക്ക് മുകളിലുള്ള വിറ്റുവരവിന് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('V', 'wide', 'കയറ്റുമതി ചെയ്യുന്ന എല്ലാവർക്കും സെൻട്രൽ ലൈസൻസ് ബാധകമാണ്.')],
 'കയറ്റുമതിക്ക്\nസെൻട്രൽ ലൈസൻസ്.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='കയറ്റുമതി നടത്തുന്ന എല്ലാ ബിസിനസുകളും സെൻട്രൽ ലൈസൻസിന് അർഹരാണ്. ടേൺഓവർ എത്രയായാലും കയറ്റുമതിക്ക് സെൻട്രൽ ലൈസൻസ് നിർബന്ധമാണ്. കൂടുതൽ വ്യവസ്ഥകൾ അറിയാൻ ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='All food importers and exporters need a central FSSAI licence regardless of their annual turnover size. Proper classification is crucial. Comment FOOD for export guidelines.',
 cap_mg='Kayatumathi nadathunna ella businessukalum central licenceinu arharanu. Turn-over ethrayayalum kayatumathikku central licence nirbandhamanu. Kooduthal vyavasthakal ariyaan FOOD ennu comment cheyyoo.')

duo('fsd118', 'cloud_kitchen', 'A', 'classroom', 'ഫാം ഡി-വൺ\nആര് കൊടുക്കണം?', [('A', 'wide', 'ആദർശേ, എല്ലാ ഫുഡ് ബിസിനസുകാരും ആർഷിക റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ചെറുകിട രജിസ്ട്രേഷൻ ഉള്ളവരും ഇത് നൽകണോ?'), ('A', 'A', 'ഇല്ല, ലൈസൻസ് എടുത്ത നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും മാത്രം മതി.'), ('V', 'wide', 'ചില്ലറ വ്യാപാരികൾക്കും ചെറിയ രജിസ്ട്രേഷനുകൾക്കും ഇത് ബാധകമല്ല.')],
 'വർഷാവസാന റിട്ടേൺ\nനിയമങ്ങൾ അറിയുക.', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ലൈസൻസ് എടുത്ത നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും മാത്രമാണ് വാർഷിക റിട്ടേൺ ആയ ഫോം ഡി-വൺ നൽകേണ്ടത്. ചെറിയ രജിസ്ട്രേഷൻ ഉള്ളവർ ഇത് നൽകേണ്ടതില്ല. വ്യക്തതയ്ക്കായി ഫുഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Annual return Form D-1 is mandatory only for licensed manufacturers and importers, not for petty registration holders or retailers. Comment FOOD to understand who needs to file.',
 cap_mg='Licence edutha nirmakkalum irakkumathikkarum mathramanu varshika return aaya Form D-1 nalkendathu. Cheriya registration ullavar ithu nalkendathilla. Vyakthathekkai FOOD ennu comment cheyyoo.')

duo('fsd119', 'packaged_food', 'A', 'beach', 'പുതിയ ലേബൽ\nആര് ശ്രദ്ധിക്കും?', [('A', 'wide', 'നിഖിലേ, പാക്കറ്റുകളിൽ അലർജി വിവരങ്ങൾ ചേർത്തിട്ടുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, ഇത് ലേബലിൽ നിർബന്ധമാണോ?'), ('A', 'A', 'ഉള്ളടക്കവും അലർജി വിവരങ്ങളും വ്യക്തമായി രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'ബ്രാൻഡ് ഉടമയുടെ വിവരങ്ങളും ലേബലിൽ ഉണ്ടായിരിക്കണം.')],
 'പാക്കറ്റ് ലേബലിംഗ്\nവളരെ പ്രധാനമാണ്.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യ ഉൽപന്നങ്ങളുടെ പാക്കറ്റിൽ ചേരുവകളും അലർജി വിവരങ്ങളും നിർബന്ധമായും ചേർക്കണം. സുഹൃത്തായ പുതിയൊരു ബിസിനസ് തുടങ്ങുന്ന ആർക്കെങ്കിലും ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Pre-packaged food labels must clearly list ingredients, allergen details, and brand owner information. Send this reel to a friend starting a new food business.',
 cap_mg='Bhakshya ulpankalude packetil cheruvalum allergen vivarangalum nirbandhamayum cherakkanam. Suhruthaya puthiya oru business thudangunna aarkkagilum ee reel anachu kodukkoo.')

toon('fsy21', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'വെള്ളം പരിശോധിച്ചില്ലെങ്കിൽ\nപരിശോധനയിൽ പണികിട്ടും!', [('A', 'അമ്മൂമ്മേ, ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം എപ്പോഴൊക്കെ പരിശോധിക്കണം?'), ('B', 'അനഘേ, ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം.'), ('A', 'സ്വകാര്യ സപ്ലൈ ആണെങ്കിൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('B', 'മുനിസിപ്പൽ സപ്ലൈ ബില്ലുകൾ സൂക്ഷിച്ചാൽ സെപ്പറേറ്റ് ടെസ്റ്റ് വേണ്ട, സ്വകാര്യത്തിന് ഒരു വർഷം പഴക്കമുള്ള റിപ്പോർട്ട് വേണം.')],
 {'title': 'വെള്ളം പരിശോധന', 'rows': [('ആവൃത്തി', 'വർഷത്തിൽ ഒരിക്കൽ'), ('മുനിസിപ്പൽ', 'ബില്ലുകൾ സൂക്ഷിക്കുക'), ('സ്വകാര്യ സപ്ലൈ', 'ഒരു വർഷത്തിനകം')], 'total': ('മാനദണ്ഡം', 'ബി ഐ എസ് ടെസ്റ്റ്')},
 ['ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം.', 'മുനിസിപ്പൽ സപ്ലൈ ബില്ലുകൾ സൂക്ഷിച്ചാൽ സെപ്പറേറ്റ് ടെസ്റ്റ് വേണ്ട.'],
 'വെള്ളം കൃത്യമായി പരിശോധിക്കുക,\nഭക്ഷ്യസുരക്ഷ ഉറപ്പാക്കുക.', topics.CTAS['fssai'][0], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=20, next='അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ എങ്ങനെ ലേബലിൽ കാണിക്കും?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 20: ചേരുവകളിൽ ഉപയോഗിക്കുന്ന വെള്ളം എങ്ങനെ പരിശോധിക്കണമെന്ന് നോക്കാം. ഇത് ഭക്ഷ്യസുരക്ഷയിൽ വളരെ പ്രധാനപ്പെട്ട ഒന്നാണ്. നിങ്ങളുടെ ബിസിനസിൽ ഇത് പാലിക്കുന്നുണ്ടോ? FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Suma's Home Bakery, episode 20: Let us see how to test water used as an ingredient in your food business. Follow these rules for safety. Comment FSSAI.",
 cap_mg="Suma's Home Bakery, episode 20: Cheruvakalil upayogikkunna vellam engane parishodikkam ennariyamo? ithu food safetykkrom romba mukhyam. comment FSSAI.")

toon('fsy22', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'അലർജി ചേരുവകൾ\nഎങ്ങനെ ലേബലിൽ കാണിക്കും?', [('A', 'അമ്മൂമ്മേ, അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ ലേബലിൽ എങ്ങനെയാണ് എഴുതേണ്ടത്?'), ('B', 'സുമേ, അലർജി ഉണ്ടാക്കുന്നവ കണ്ടൈൻസ് എന്ന് പ്രത്യേകം ഡിക്ലയർ ചെയ്യണം.'), ('A', 'മറ്റെന്തൊക്കെ വിവരങ്ങളാണ് ലേബലിൽ ഉണ്ടാകേണ്ടത്?'), ('B', 'ബ്രാൻഡ് ഉടമയുടെ വിലാസവും പച്ച അല്ലെങ്കിൽ ബ്രൗൺ വെജ് സിംബലും നിർബന്ധമാണ്.')],
 {'title': 'ലേബൽ വിവരങ്ങൾ', 'rows': [('അലർജി', 'കണ്ടൈൻസ് എന്ന് എഴുതുക'), ('ചിഹ്നം', 'വെജ് നോൺ വെജ് സിംബൽ'), ('വിലാസം', 'ബ്രാൻഡ് ഉടമയുടെ പേര്')], 'total': ('ശ്രദ്ധിക്കുക', 'കൃത്യമായ ലേബലിങ്')},
 ['അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ കണ്ടൈൻസ് എന്ന് പ്രത്യേകം ഡിക്ലയർ ചെയ്യണം.', 'ബ്രാൻഡ് ഉടമയുടെ വിലാസവും വെജ് സിംബലും ലേബലിൽ കാണിക്കണം.'],
 'കൃത്യമായ ലേബൽ നൽകുക,\nഉപഭോക്താക്കളെ അറിയിക്കുക.', topics.CTAS['fssai'][1], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=21, next='റിസ്ക് അടിസ്ഥാനമാക്കിയുള്ള പരിശോധന എന്താണ്?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 21: ലേബലിൽ അലർജി വിവരങ്ങളും മറ്റ് കാര്യങ്ങളും എങ്ങനെ ചേർക്കണമെന്ന് അറിയാം. ഭക്ഷ്യസുരക്ഷാ ചട്ടങ്ങൾ കൃത്യമായി പാലിക്കുക. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Suma's Home Bakery, episode 21: Learn how to declare allergens and other details on food product labels. Follow food safety rules. Comment FOOD.",
 cap_mg="Suma's Home Bakery, episode 21: Labelil allergy vivarangal engane ezhuthanam ennariyuka. food safety rules follow cheyyu. comment FOOD.")

