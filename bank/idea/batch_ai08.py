# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd253', 'side_project', 'A', 'rooftop', 'സൈഡ് പ്രൊജക്റ്റിൽ നിന്ന് ലാഭം\nകിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, ചെറിയ തോതിൽ തുടങ്ങിയാൽ മതി.'), ('V', 'V', 'ആര്യേ, ഓർഡറുകൾ എങ്ങനെ കൂട്ടാം?'), ('A', 'A', 'ഓരോ കസ്റ്റമറെയും നേടാനുള്ള ചെലവ് നോക്കൂ.'), ('V', 'wide', 'ലഭിക്കുന്ന വരുമാനവും കണക്കാക്കുക.')],
 'ചെലവും വരവും\nകൃത്യമായി നോക്കൂ', topics.CTAS['idea'][0], theme='new',
 cap_ml='സൈഡ് പ്രൊജക്റ്റുകൾ ചെയ്യുമ്പോൾ ചെലവും വരവും കൃത്യമായി ട്രാക്ക് ചെയ്യുക. കസ്റ്റമറെ നേടാനുള്ള ചെലവ് പ്രധാനമാണ്. VALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Track your customer acquisition cost and earnings carefully in side projects. Comment VALIDATE to know more.',
 cap_mg='Side projectil cost and earnings track cheyyu. Comment VALIDATE.')

duo('ivd256', 'career_switch', 'A', 'home', 'ഐഡിയ വാലിഡേഷൻ എങ്ങനെ ചെയ്യണം?', [('A', 'wide', 'അരുണേ, ആദ്യം ഒരു നിഷ് തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'സ്നേഹേ, എങ്ങനെ ഡിമാൻഡ് അറിയും?'), ('A', 'A', 'സോഷ്യൽ മീഡിയയിലൂടെ കസ്റ്റമറെ കണ്ടെത്തുക.'), ('V', 'wide', 'ഓർഡറുകൾ നേരിട്ട് കൈകാര്യം ചെയ്യുക.')],
 'യഥാർത്ഥ ഓർഡറുകൾ\nതീരുമാനിക്കട്ടെ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഐഡിയ വാലിഡേഷൻ ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് മനസ്സിലാക്കൂ. ഒരു നിഷ് തിരഞ്ഞെടുത്ത് യഥാർത്ഥ ഓർഡറുകൾ വഴി മുന്നോട്ട് പോകാം. IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand how to validate your idea by picking a niche and testing with real orders. Comment IDEA.',
 cap_mg='Idea validation engane cheyyanamennu nokku. Comment IDEA.')

toon('ivx08', 'occasion_products', 'B', {'A': 'വിഷ്ണു', 'B': 'അപ്പൂപ്പൻ', 'C': 'മീര'}, 'ഗിഫ്റ്റ് ഓർഡർ കൂടി.\nആവർത്തിച്ചു വാങ്ങുമോ\nഎന്ന് നോക്കൂ.', [('A', 'അപ്പൂപ്പേ, ഗിഫ്റ്റ് ബിസിനസിൽ ഓർഡർ കൂടുന്നുണ്ടല്ലോ.'), ('B', 'അനഘേ, ഗിഫ്റ്റ് പോലുള്ള കാര്യങ്ങളിൽ ആവർത്തിച്ചു വാങ്ങുന്ന കസ്റ്റമേഴ്സ് ഉണ്ടോ എന്ന് ആദ്യം നോക്കണം.'), ('A', 'അതായത് ഇടയ്ക്കിടെ വന്ന് വാങ്ങുന്നവരെ കണ്ടെത്തണം എന്നാണോ?'), ('B', 'അതെ, പുതിയ കസ്റ്റമേഴ്സിനെ കിട്ടുന്നതിനൊപ്പം പഴയവർ വീണ്ടും വരുന്നുണ്ടോ എന്ന് ഉറപ്പാക്കുക.')],
 {'title': 'ഗിഫ്റ്റ് ബിസിനസ്', 'rows': [('ഓർഡർ', 'കൂടുതൽ'), ('റിപ്പീറ്റ്', 'ആവശ്യം'), ('പരിശോധന', 'ആദ്യം')], 'total': ('ലക്ഷ്യം', 'സ്ഥിരത')},
 ['ഗിഫ്റ്റ് പോലുള്ള അവസര ürünlerine ആവർത്തിച്ചു വാങ്ങുന്നവരെ പരിശോധിക്കുക.', 'പുതിയവരോടൊപ്പം പഴയ കസ്റ്റമേഴ്സിന്റെ സാന്നിധ്യം ഉറപ്പാക്കുക.'],
 'ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങും\nമുൻപ് റിപ്പീറ്റ്\nകസ്റ്റമേഴ്സിനെ നോക്കുക.', topics.CTAS['idea'][0], mentor='B', series='വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്', ep=8, next='അടുത്തത് ഘട്ടം ഘട്ടമായുള്ള രജിസ്ട്രേഷൻ', scene='shop', theme='faq',
 cap_ml='വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്, എപ്പിസോഡ് 8: ഗിഫ്റ്റ് ബിസിനസിൽ ആവർത്തിച്ചു വാങ്ങുന്ന കസ്റ്റമേഴ്സ് എത്രപേരുണ്ട് എന്ന് നോക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ്സ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Vishnu's Gift Box, episode 8: Check for repeat buyers early in occasion products. Comment your questions, and we will make a reel for good ones. Follow so you don't miss the next episode.",
 cap_mg='Vishnruvnte Gift Box, episode 8: Occasion productsil repeat buyersine check cheyyuka. Ningalude sanchayam comment cheyyoo, nalla chodyangalkku njangal reel cheyyum. Follow cheyyoo.')
