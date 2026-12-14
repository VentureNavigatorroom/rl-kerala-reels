# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd066', 'first_customers', 'B', 'metro', 'ആദ്യ കസ്റ്റമർ ആരാണെന്ന് ഉറപ്പില്ലേ?', [('A', 'wide', 'കിരണേ, ആദ്യത്തെ കസ്റ്റമർ ആരെന്ന് വ്യക്തതയില്ല.'), ('V', 'V', 'അഞ്ജലീ, എല്ലാർക്കും കൊടുക്കാൻ നോക്കിയാൽ എന്ത് പറ്റും?'), ('A', 'A', 'ആരും വാങ്ങില്ല, ആ പ്ലാൻ അവിടെ തീരും.'), ('V', 'wide', 'ഒരു നിഷും ഒരു സ്ഥലവും ആദ്യം നോക്കൂ.')],
 'ആദ്യം ഒരു കസ്റ്റമർ\nപിന്നെ ബാക്കി വിപണി', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ എല്ലാവർക്കും വിൽക്കാൻ നോക്കരുത്. കൃത്യമായ ഒരു കസ്റ്റമറെ മാത്രം ആദ്യം കണ്ടെത്തുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't try to sell to everyone when starting a business. Find one specific customer first. Send this reel to a friend starting a business.",
 cap_mg='Business thudangumbol ellarkkum vilkkan nokkaruth. Kshipamaya oru customere mathram afindethuka. Ee reel oru business koottukaranu ayachu kodukkoo.')

duo('jmd067', 'd2c_launch', 'B', 'home', 'ലോഞ്ച് ദിവസത്തിന് മുമ്പേ പരസ്യമോ?', [('A', 'wide', 'അരുണേ, എല്ലാ ചാനലിലും ഒരുപോലെ പരസ്യം കൊടുത്തു.'), ('V', 'V', 'സ്നേഹേ, ഓർഡർ വന്നു, പക്ഷേ കൈവശം സ്റ്റോക്കില്ല.'), ('A', 'A', 'ചെറുതായി തുടങ്ങാതെ വലിയ പരസ്യം പാടില്ല.'), ('V', 'wide', 'ഒരു സ്ഥലത്ത് മാത്രം ആദ്യം ലോഞ്ച് ചെയ്യുക.')],
 'ചെറുതായി തുടങ്ങുക\nപിന്നെ വലുതാക്കുക', topics.CTAS['gtm'][0], theme='new',
 cap_ml='ലോഞ്ചിന് മുമ്പ് എല്ലാ സ്ഥലത്തും ഒരേസമയം പരസ്യം നൽകരുത്. ചെറിയ രീതിയിൽ തുടങ്ങി അനുഭവം ഉണ്ടാക്കുക. ഈ വിവരം സംരംഭം തുടങ്ങുന്ന സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't run ads everywhere before launching small. Start small in one place. Send this reel to your brother starting a venture.",
 cap_mg='Launchinu munpu ella sthalathum okesamayam parasyam nalkaruth. Cheriya reethiyil thudangi anubhavam undakkuka. Ee vivaram samrambham thudangunna sahodaranu ayachu kodukkoo.')

duo('jmd069', 'first_customers', 'B', 'office', 'ചെലവ് കണക്കാക്കാതെ പരസ്യം നൽകിയോ?', [('A', 'wide', 'രാഹുലേ, ഓരോ കസ്റ്റമറെ കിട്ടാനും എത്ര ചിലവായി?'), ('V', 'V', 'നേഹ, അയാൾ പിന്നീട് തരുന്ന തുക എത്രയാണ്?'), ('A', 'A', 'ലാഭം തരാത്ത ചാനലുകൾ ഉടൻ നിർത്തണം.'), ('V', 'wide', 'കണക്ക് നോക്കി മാത്രം പരസ്യം ചെയ്യുക.')],
 'ചിലവും വരവും നോക്കുക\nലാഭം ഇല്ലാത്തത് നിർത്തുക', topics.CTAS['gtm'][1], theme='new',
 cap_ml='ഒരു കസ്റ്റമറെ നേടാൻ ആകുന്ന ചിലവും അയാൾ തരുന്ന വരുമാനവും തമ്മിൽ കണക്കാക്കുക. ലാഭം തരാത്ത പരസ്യങ്ങൾ നിർത്തുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Compare the cost to win a customer with what they bring over time. Stop channels that don't pay back. Send this reel to your business brother.",
 cap_mg='Oru customere nedan akunna chilavum ayal tharunna varumanavum thammil kanakku edukkanam. Labham tharatha parasyangal niruthuka. Ee vivaram business cheyyunna sahodaranu ayachu kodukkoo.')

toon('jmx14', 'local_shop_gtm', 'B', {'A': 'അഖിൽ', 'B': 'അപ്പൂപ്പൻ'}, 'കടയിൽ നിന്ന് വിളി\nമൂന്ന് ചോദ്യങ്ങൾ\nഉത്തരം തയ്യാറാക്കൂ', [('A', 'അപ്പൂപ്പൻ, കടയിൽ നിന്ന് വിളി വന്നു. എന്ത് ചോദിക്കും?'), ('B', 'അവർക്ക് എത്ര ലാഭം ലഭിക്കും? പേയ്മെന്റ് എപ്പോൾ? മറ്റുള്ളവർ എങ്ങനെ വിൽക്കുന്നു?'), ('A', 'ഞാൻ എല്ലാ ചോദ്യത്തിനും ഉത്തരം തയ്യാറാക്കിയിട്ടുണ്ട്.'), ('B', 'ശരി. ആദ്യ വിൽപ്പന ഫൗണ്ടർ തന്നെ ചെയ്യണം. എതിർപ്പുകൾ പഠിച്ച്, പിന്നെ സ്ക്രിപ്റ്റ് എഴുതുക.')],
 {'title': 'ആദ്യ വിൽപ്പന തയ്യാറെടുപ്പ്', 'rows': [('ചോദ്യം 1', 'ലാഭം എത്ര?'), ('ചോദ്യം 2', 'പേയ്മെന്റ് എപ്പോൾ?'), ('ചോദ്യം 3', 'മറ്റുള്ളവർ എങ്ങനെ?')], 'total': ('രീതി', 'ഫൗണ്ടർ തന്നെ വിൽക്കുക')},
 ['കസ്റ്റമർ ചോദിക്കുന്ന ചോദ്യങ്ങൾക്ക് മുൻകൂട്ടി ഉത്തരം തയ്യാറാക്കുക.', 'ആദ്യ വിൽപ്പന ഫൗണ്ടർ തന്നെ ചെയ്ത്, എതിർപ്പുകൾ പഠിക്കുക.'],
 'ചോദ്യങ്ങൾക്ക് ഉത്തരം തയ്യാറാക്കി\nഫൗണ്ടർ തന്നെ വിൽക്കുക.', topics.CTAS['gtm'][1], mentor='B', series='അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ', ep=14, next='പിന്നെ എന്ത്? വിൽപ്പന സ്ക്രിപ്റ്റ് എഴുതാം', scene='shop', theme='new',
 cap_ml='അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ, എപ്പിസോഡ് 14:\nകടയിൽ നിന്ന് വിളി വന്നു. മൂന്ന് ചോദ്യങ്ങൾ: ലാഭം എത്ര? പേയ്മെന്റ് എപ്പോൾ? മറ്റുള്ളവർ എങ്ങനെ വിൽക്കുന്നു? ആദ്യ വിൽപ്പന ഫൗണ്ടർ തന്നെ ചെയ്യണം.\n\nനിങ്ങളുടെ മൂന്ന് ചോദ്യങ്ങൾ എന്താണ്? FIRSTSALE എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് കളയരുത്, ഫോളോ ചെയ്യൂ.',
 cap_en="Akile's First Customers, episode 14:\nCall from the shop. Three questions: How much profit? When is payment? How do others sell? The founder must make the first sale.\n\nWhat are your three questions? Comment FIRSTSALE. Don't miss the next episode, follow us.",
 cap_mg="Akile's First Customers, episode 14:\nCall from the shop. Three questions: How much profit? When is payment? How do others sell? The founder must make the first sale.\n\nWhat are your three questions? Comment FIRSTSALE. Don't miss the next episode, follow us.")

