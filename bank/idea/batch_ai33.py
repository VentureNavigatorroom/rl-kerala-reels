# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd377', 'career_switch', 'B', 'rooftop', 'ബിസിനസ് രജിസ്ട്രേഷൻ\nആദ്യം ഏത് വേണം?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് തുടങ്ങുമ്പോൾ\nഏത് ലൈസൻസ് എടുക്കണം?'), ('V', 'V', 'ആര്യേ, തുടക്കത്തിൽ എന്ത്\nരജിസ്ട്രേഷൻ ആണ് വേണ്ടത്?'), ('A', 'A', 'സൗജന്യ ഉദ്യം രജിസ്ട്രേഷനും\nസോൾ പ്രൊപ്രൈറ്റർ ഷിപ്പും മതി.'), ('V', 'wide', 'ആദ്യം ലീഗൽ സ്ട്രക്ചർ\nമനസ്സിലാക്കി തുടങ്ങൂ.')],
 'ഉദ്യം രജിസ്ട്രേഷനോടെ\nതുടങ്ങി നോക്കൂ', topics.CTAS['idea'][1], theme='new',
 cap_ml='ബിസിനസ് തുടങ്ങാൻ ആദ്യത്തെ രജിസ്ട്രേഷൻ ഏതാണ്? ഉദ്യം രജിസ്ട്രേഷനെ കുറിച്ച് അറിയാമോ?',
 cap_en='What is the first registration needed to start a business? Start with free Udyam registration.',
 cap_mg='Business thudangan adutha registration ethaanu? Udyam registration kurichu ariyamo?')

duo('ivd378', 'occasion_products', 'B', 'metro', 'ഗിഫ്റ്റ് ബിസിനസ്\nആദ്യം ഇത് നോക്കൂ', [('A', 'wide', 'കിരണേ, ഗിഫ്റ്റ് ഐറ്റംസ് ഉണ്ടാക്കി\nവിൽക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇതിൽ ശ്രദ്ധിക്കേണ്ട\nപ്രധാന കാര്യം എന്താണ്?'), ('A', 'A', 'ഒറ്റത്തവണ വിൽപ്പനയല്ല,\nറിപ്പീറ്റ് ഓർഡർ വരുന്നുണ്ടോ.'), ('V', 'wide', 'സ്ഥിരമായി വാങ്ങുന്നവർ ഉണ്ടെങ്കിൽ\nമാത്രമേ വിജയിക്കൂ.')],
 'റിപ്പീറ്റ് ഓർഡർ\nവളരെ പ്രധാനം', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങുമ്പോൾ റിപ്പീറ്റ് ഓർഡർ ലഭിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='When starting a gift business, check for repeat orders early. Comment your questions below.',
 cap_mg='Gift business thudangumbol repeat order kittunundo ennu parishodhikkuka. Ningalude samshayangal comment cheyyuka.')

duo('ivd379', 'marketplace_idea', 'A', 'gym', 'കസ്റ്റമറോ സപ്ലയറോ\nആരാണ് കട്ട കഠിനം?', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ് തുടങ്ങുമ്പോൾ\nആരെയാണ് ആദ്യം കണ്ടെത്തേണ്ടത്?'), ('V', 'V', 'റിയാ, കസ്റ്റമറെയാണോ സപ്ലയറെയാണോ\nകൂടുതൽ പ്രയാസം?'), ('A', 'A', 'ഏത് സൈഡ് ആണ് പ്രയാസമെന്ന്\nആദ്യം തിരിച്ചറിയുക.'), ('V', 'wide', 'അതനുസരിച്ച് പ്ലാൻ\nമാറ്റി അമർത്തുക.')],
 'ഏത് സൈഡ്\nകൂടുതൽ പ്രയാസം?', topics.CTAS['idea'][1], theme='faq',
 cap_ml='കസ്റ്റമറെയാണോ സപ്ലയറെയാണോ കണ്ടെത്താൻ കൂടുതൽ പ്രയാസം? നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Is it harder to find customers or reliable suppliers? Comment your thoughts.',
 cap_mg='Customer anoo supplier anoo kandethan kooduthal prayasam? Ningalude abhiprayam comment cheyyuka.')

duo('ivd380', 'career_switch', 'A', 'rooftop', 'ബിസിനസ് വാല്യുവേഷൻ\nഎങ്ങനെ നോക്കണം?', [('A', 'wide', 'ശ്യാമേ, വരുമാനം ഇല്ലാത്ത സ്റ്റാർട്ടപ്പിന്റെ\nവാല്യുവേഷൻ എങ്ങനെ?'), ('V', 'V', 'ആര്യേ, ഇത് എങ്ങനെയാണ്\nകണക്കാക്കുന്നത്?'), ('A', 'A', 'പ്രൊജക്ഷൻ, മാർക്കറ്റ്, ബിസിനസ്\nമോഡൽ എന്നിവ നോക്കുക.'), ('V', 'wide', 'ഒരു ആവശ്യത്തിന് മാത്രമാണ്\nഇത് ഉപയോഗിക്കുന്നത്.')],
 'വരുമാനം ഇല്ലാതെ\nവാല്യുവേഷൻ കാണുക', topics.CTAS['idea'][1], theme='new',
 cap_ml='വരുമാനം ഇല്ലാത്ത ഘട്ടത്തിൽ ബിസിനസ് വാല്യുവേഷൻ എങ്ങനെ കാണും? പുതിയ വിവരങ്ങൾ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='How do you check valuation without revenue? Comment below for more insights.',
 cap_mg='Varumanam illatha ghatathil business valuation engane kaanum? Puthiya vivarangal ariyaan comment cheyyuka.')
