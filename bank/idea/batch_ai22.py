# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd317', 'marketplace_idea', 'B', 'office', 'ആപ്പ് പണിയും മുമ്പ്\nഡ്രോപ്പ് ചെയ്യണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യം ആപ്പ് നിർമ്മിക്കുന്നത് എന്തിന്?'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെ കസ്റ്റമറെ കണ്ടെത്തുക?'), ('A', 'A', 'കൈകൊണ്ട് ഓർഡറുകൾ കണക്റ്റ് ചെയ്യുക.'), ('V', 'wide', 'യഥാർത്ഥ ഡിമാൻഡ് അറിഞ്ഞ് തുടങ്ങൂ.')],
 'ആപ്പ് വേണ്ട,\nഓർഡർ നോക്കൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ആപ്പ് ഉണ്ടാക്കും മുമ്പ് യഥാർത്ഥ ഓർഡറുകൾ പരിശോധിക്കുക. കസ്റ്റമറും സപ്ലയറും തമ്മിൽ നേരിട്ട് കണക്റ്റ് ചെയ്യുക. ഈ ആശയം നിങ്ങൾക്ക് എങ്ങനെ തോന്നുന്നു?',
 cap_en='Check real orders before building an app. Connect buyers and sellers directly. How do you find this idea?',
 cap_mg='App undakkum mumbe yatharthya orderukal parishodikkuka. Buyer and seller direct connect cheyyuka. Ee ashayam ningalkku engane thonnunnu?')

duo('ivd320', 'occasion_products', 'B', 'metro', 'ഗിഫ്റ്റ് ബിസിനസ്\nതുടങ്ങുന്നുവോ?', [('A', 'wide', 'കിരണേ, ഗിഫ്റ്റ് ഓർഡറുകൾ വരുന്നുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, റിപ്പീറ്റ് ഓർഡറുകൾ കിട്ടുന്നുണ്ടോ?'), ('A', 'A', 'കസ്റ്റമർ വീണ്ടും വരുന്നുണ്ടോ എന്ന് നോക്കൂ.'), ('V', 'wide', 'തുടർച്ചയായ ഓർഡറുകൾ ആണ് പ്രധാനം.')],
 'റിപ്പീറ്റ് ഓർഡർ\nവളർച്ചയുടെ ലക്ഷണം', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഗിഫ്റ്റ് പോലുള്ള അവസര ഉൽപ്പന്നങ്ങളിൽ കസ്റ്റമർ വീണ്ടും വരുന്നുണ്ടോ എന്ന് പരിശോധിക്കുക. ഇത് ബിസിനസിന്റെ വളർച്ചയ്ക്ക് അത്യാവശ്യമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Check if customers return for occasion products like gifts. This is essential for growth. Comment your doubts.',
 cap_mg='Gift poulla avasara ulpnnangalil customer veendum varunundo ennu parishodikkuka. Idhu businessinte valarchakku atyavasyamanu. Ningalude samshayangal comment cheyyu.')

duo('ivd321', 'marketplace_idea', 'B', 'gym', 'പരസ്യത്തിന് പണം\nപോയോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പരസ്യം കണ്ടിട്ടും ആൾക്കാർ വരുന്നില്ലേ?'), ('V', 'V', 'റിയാ, എന്തുകൊണ്ടാണ് കസ്റ്റമർ കുറയുന്നത്?'), ('A', 'A', 'ഓരോ കസ്റ്റമറെയും കിട്ടാനുള്ള ചെലവ് നോക്കൂ.'), ('V', 'wide', 'ഓർഡർ വരുമാനവുമായി ഇത് താരതമ്യം ചെയ്യുക.')],
 'ചെലവും വരവും\nകണക്കാക്കുക', topics.CTAS['idea'][0], theme='crm',
 cap_ml='ഓരോ കസ്റ്റമറെയും നേടാൻ ആകുന്ന ചെലവും ഓർഡർ വഴി കിട്ടുന്ന വരുമാനവും താരതമ്യം ചെയ്യുക. ബിസിനസ് ലാഭകരമാകാൻ ഇത് വേണം. ഈ കണക്കുകൾ നോക്കാറുണ്ടോ?',
 cap_en='Compare customer acquisition cost with order revenue. This is needed for a profitable business. Do you check these numbers?',
 cap_mg='Oru customerem nedan akuna chelavum order vazhi kittuna varumanavum tharatamya cheyyuka. Business labhakaramanakku idhu venum. Ee kanakukal nokkarundo?')

duo('ivd322', 'career_switch', 'B', 'classroom', 'ബിസിനസ് മാറ്റണോ\nഅതോ നിർത്തണോ?', [('A', 'wide', 'ആദർശേ, ഐഡിയ മുന്നോട്ട് പോകാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'നിമ്മീ, എങ്ങനെയാണ് തീരുമാനം എടുക്കേണ്ടത്?'), ('A', 'A', 'യഥാർത്ഥ ഓർഡറുകളുടെ ഡാറ്റ നോക്കൂ.'), ('V', 'wide', 'ഓർഡറുകൾ തീരുമാനിക്കട്ടെ അടുത്ത വഴി.')],
 'ഓർഡർ പറയട്ടെ\nഅടുത്ത വഴി', topics.CTAS['idea'][1], theme='new',
 cap_ml='ബിസിനസ് തുടരണോ, മാറ്റണോ, അതോ നിർത്തണോ എന്ന് യഥാർത്ഥ ഓർഡറുകൾ തീരുമാനിക്കട്ടെ. ഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Let real orders decide whether to continue, change direction, or stop. Send this to a friend starting a shop.',
 cap_mg='Business thudaranō, mattanō, atho nirthanō ennu yatharthya orderukal തീരുമാനikkatte. Ee suhruthu ayachu kodukku.')

toon('ivx11', 'side_project', 'B', {'A': 'വിഷ്ണു', 'B': 'അപ്പൂപ്പൻ', 'C': 'മീര'}, 'ജോലി വിടരുത്\nസൈഡ് പ്രൊജക്റ്റ് ആക്കി\nതുടങ്ങൂ', [('A', 'വിഷ്ണു: ജോലി വിട്ട് ഫുൾടൈം ബിസിനസ് തുടങ്ങാമെന്ന് കരുതുന്നു.'), ('B', 'അപ്പൂപ്പൻ: ജോലി ഒറ്റയടിക്ക് ഉപേക്ഷിക്കല്ലേ മകനേ, സൈഡ് പ്രൊജക്റ്റ് ആയി ടെസ്റ്റ് ചെയ്യൂ.'), ('A', 'വിഷ്ണു: അത് എങ്ങനെയാണ് ശരിയാവുന്നത്? സമയം കിട്ടുമോ?'), ('B', 'അപ്പൂപ്പൻ: ജോലി കളയാതെ തന്നെ ഒഴിവുസമയത്ത് ഇത് ചെയ്ത് ഡിമാൻഡ് ഉറപ്പിക്കാം.')],
 {'title': 'സൈഡ് പ്രൊജക്റ്റ്', 'rows': [('ജോലി', 'ഉപേക്ഷിക്കരുത്'), ('സമയം', 'ഒഴിവുസമയം ഉപയോഗിക്കുക'), ('ഡിമാൻഡ്', 'തുടക്കത്തിൽ തന്നെ പരിശോധിക്കുക')], 'total': ('ലക്ഷ്യം', 'സുരക്ഷിതമായി ടെസ്റ്റ് ചെയ്യുക')},
 ['ജോലി പെട്ടെന്ന് ഉപേക്ഷിക്കരുത്.', 'സൈഡ് പ്രൊജക്റ്റ് ആയി ടെസ്റ്റ് ചെയ്യുക.'],
 'ജോലി കളയാതെ റിസ്ക് കുറച്ചു\nതുടങ്ങാം. സുരക്ഷിതമായി ബിസിനസ്\nവളർത്താം.', topics.CTAS['idea'][1], mentor='B', series='വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്', ep=11, next='തെറ്റായ രീതികൾ ഒഴിവാക്കി ബിസിനസ് എങ്ങനെ തുടങ്ങാം.', scene='shop', theme='faq',
 cap_ml='വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്, എപ്പിസോഡ് 11: ജോലി വിട്ട് പെട്ടെന്ന് ബിസിനസ് തുടങ്ങാൻ നോക്കാറുണ്ടോ? എന്നാൽ റിസ്ക് ഒഴിവാക്കാൻ സൈഡ് പ്രൊജക്റ്റ് ആയി ആദ്യം തുടങ്ങുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Vishnu's Gift Box, episode 11: Thinking of quitting your job for a business? Learn why starting as a side project is safer. Comment your doubts, we will make a reel for good questions. Follow so you don't miss the next episode.",
 cap_mg="Vishnu's Gift Box, episode 11: Job vittu business thudanganda. Side project aayi test cheyyoo. Comment cheyyoo, next episodeinu follow cheyyoo.")

