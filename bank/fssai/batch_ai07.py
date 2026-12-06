# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd048', 'cloud_kitchen', 'A', 'office', 'കിച്ചണിൽ റിസ്ക് ഇൻസ്പെക്ഷൻ വരുന്നു.\nഎങ്ങനെ കുറയ്ക്കും?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കിച്ചണിൽ അടുത്ത മാസം ഇൻസ്പെക്ഷൻ ഉണ്ട്.'), ('V', 'V', 'നേഹ, എല്ലാ പരിശോധനയും ഒരുപോലെയാണോ വരുന്നത്?'), ('A', 'A', 'അല്ല, കംപ്ലയൻസ് ഹിസ്റ്ററി നോക്കിയാണ് സിസ്റ്റം തീരുമാനിക്കുന്നത്.'), ('V', 'wide', 'കൃത്യമായി നിയമങ്ങൾ പാലിച്ചാൽ പരിശോധനകൾ കുറയും.')],
 'കൃത്യത പാലിക്കൂ\nപരിശോധന കുറയ്ക്കാം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='കിച്ചണിലെ കംപ്ലയൻസ് ഹിസ്റ്ററി എങ്ങനെ ഇൻസ്പെക്ഷനെ ബാധിക്കുമെന്ന് നോക്കാം. FSSAI സംശയങ്ങൾക്ക് ഞങ്ങളെ ബന്ധപ്പെടൂ. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how compliance history affects kitchen inspections. Comment FSSAI for details.',
 cap_mg='Kitchen compliance history engane inspections baadhikkum enn nokkaam. FSSAI enn comment cheyyoo.')

duo('fsd049', 'spice_exporter', 'B', 'library', 'വെള്ളം പരിശോധിക്കാൻ മറക്കരുത്.\nബിൽ മതിയോ?', [('A', 'wide', 'അനൂപേ, ഉൽപ്പന്നത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളം ടെസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, മുൻപത്തെ ബിൽ ഉണ്ടെങ്കിൽ പ്രശ്നമില്ലേ?'), ('A', 'A', 'മുനിസിപ്പൽ സപ്ലൈ ബിൽ ഉണ്ടെങ്കിൽ വേറെ ടെസ്റ്റ് വേണ്ട.'), ('V', 'wide', 'സ്വകാര്യ സപ്ലൈ എങ്കിൽ ഒരു വർഷത്തിനകം ടെസ്റ്റ് വേണം.')],
 'വെള്ളത്തിൻ്റെ ഗുണനിലവാരം\nഉറപ്പാക്കുക തന്നെ വേണം', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഭക്ഷണ നിർമ്മാണത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിൻ്റെ പരിശോധനയെക്കുറിച്ച് അറിയാം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand the water testing requirements for food manufacturing. Comment FOOD.',
 cap_mg='Vellathinte parishodhana kurich ariyan FOOD enn comment cheyyoo.')

duo('fsd051', 'cafe_owner', 'B', 'metro', 'കഫേയുടെ ഹൈജീൻ റേറ്റിംഗ്.\nഎങ്ങനെ കിട്ടും?', [('A', 'wide', 'കിരണേ, ഞങ്ങളുടെ കഫേയിൽ നല്ല വൃത്തിയുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഹൈജീൻ റേറ്റിംഗ് എങ്ങനെയാണ് ലഭിക്കുന്നത്?'), ('A', 'A', 'അംഗീകൃത ഓഡിറ്റ് ഏജൻസി വന്ന് പരിശോധിക്കും.'), ('V', 'wide', 'സ്മൈലി റേറ്റിംഗ് രണ്ടു വർഷത്തേക്ക് ലഭിക്കും.')],
 'ഹൈജീൻ റേറ്റിംഗ്\nബിസിനസിന് കരുത്ത്', topics.CTAS['fssai'][0], theme='new',
 cap_ml='കഫേകൾക്കും റെസ്റ്റോറന്റുകൾക്കുമുള്ള ഹൈജീൻ റേറ്റിംഗിനെക്കുറിച്ച് അറിയാം. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how cafes and restaurants get hygiene ratings. Comment FSSAI.',
 cap_mg='Hygiene ratingne kurich ariyan FSSAI enn comment cheyyoo.')

duo('fst052', 'home_baker', 'B', 'beach', '3 കാര്യം:\nതെരുവ് കച്ചവടക്കാർ അറിയാൻ.', [('A', 'wide', 'നിഖിലേ, സ്ട്രീറ്റ് വെൻഡിങ് ആക്ട് വഴി രജിസ്റ്റർ ചെയ്തിട്ടുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, എങ്കിൽ പിന്നെ FSSAI വേറെ എടുക്കണോ?'), ('A', 'A', 'ഇല്ല, അത് ഡീമ്ഡ് രജിസ്ട്രേഷൻ ആയി കണക്കാക്കും.'), ('V', 'wide', 'പക്ഷേ ശുചിത്വ നിയമങ്ങൾ കർശനമായി പാലിക്കണം.')],
 'രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിലും\nശുചിത്വം പ്രധാനം', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='തെരുവ് കച്ചവടക്കാർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Check important FSSAI points for street food vendors. Comment FOOD.',
 cap_mg='Street food vendors arinjirikkenda karyangal ariyan FOOD enn comment cheyyoo.')

