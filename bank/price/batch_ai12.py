# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd085', 'new_product_price', 'A', 'home', 'മാർജിനും മാർക്കപ്പും ഒന്നാണെന്ന് \nകരുതാറുണ്ടോ?', [('A', 'wide', 'അരുണേ, വില നിശ്ചയിക്കുമ്പോൾ പലരും ഈ രണ്ടു വാക്കുകൾ മാറി ഉപയോഗിക്കാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, രണ്ടും ഒന്നല്ലേ?'), ('A', 'A', 'മാർജിൻ ലാഭത്തിന്റെ ശതമാനമാണ്, മാർക്കപ്പ് ചെലവിന്റെയും.'), ('V', 'wide', 'ഇത് തമ്മിലുള്ള വ്യത്യാസം അറിഞ്ഞിരിക്കണം.')],
 'കണക്കുകൾ കൃത്യമായി \nമനസ്സിലാക്കൂ', topics.CTAS['price'][0], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം ബിസിനസ് കണക്കുകളിൽ വളരെ പ്രധാനപ്പെട്ടതാണ്.',
 cap_en='Margin and markup are different calculations in business pricing.',
 cap_mg='Marginum markappum thammilulla vyathyasam business kanakkalil valare pradhanappettathanu.')

toon('pzx12', 'discount_trap', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മൂമ്മ'}, 'എല്ലാ ദിവസവും ഡിസ്കൗണ്ട് കൊടുത്താൽ\nകച്ചവടത്തിന് എന്ത് സംഭവിക്കും?', [('A', 'അമ്മൂമ്മേ, എല്ലാ ദിവസവും ഡിസ്കൗണ്ട് കൊടുത്താൽ കച്ചവടം കൂടില്ലേ?'), ('B', 'ഫാത്തിമയേ, ഡിസ്കൗണ്ട് എപ്പോഴും കോസ്റ്റിന് മുകളിലായിരിക്കണം.'), ('A', 'എല്ലാ ദിവസവും കുറഞ്ഞ വിലയ്ക്ക് വിറ്റാൽ പിന്നെ എന്താ ബാക്കി?'), ('B', 'ഡിസ്കൗണ്ട് ട്രാപ്പിൽ വീഴാതെ നോക്കണം. ലാഭം താഴെ പോകും.')],
 {'title': 'ഡിസ്കൗണ്ട് നിയമങ്ങൾ', 'rows': [('കോസ്റ്റ്', 'അടിസ്ഥാന തുക'), ('ഡിസ്കൗണ്ട്', 'സുരക്ഷിത പരിധി'), ('ലാഭം', 'ഉറപ്പാക്കുക')], 'total': ('നിയമം', 'കോസ്റ്റിന് മുകളിൽ')},
 ['ഡിസ്കൗണ്ട് എപ്പോഴും കോസ്റ്റിന് മുകളിൽ നിൽക്കണം.', 'തുടർച്ചയായ വിലക്കുറവ് ബിസിനസിനെ തളർത്തും.'],
 'ഡിസ്കൗണ്ട് നൽകും മുൻപ്\nകോസ്റ്റ് കൃത്യമായി\nകണക്കാക്കുക.', topics.CTAS['price'][0], mentor='B', series='ഫാത്തിമയുടെ കേക്ക് കട', ep=12, next='പുതിയ ഉൽപ്പന്നത്തിന്റെ വില എങ്ങനെ നിശ്ചയിക്കാം', scene='shop', theme='faq',
 cap_ml='ഫാത്തിമയുടെ കേക്ക് കട, എപ്പിസോഡ് 12: എല്ലാ ദിവസവും ഡിസ്കൗണ്ട് കൊടുത്താൽ കച്ചവടം എങ്ങോട്ട് പോകും? ഡിസ്കൗണ്ട് നൽകും മുൻപ് കോസ്റ്റ് പരിശോധിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Fatima's Cake Shop, episode 12: What happens if you give daily discounts? Check costs before offering discounts. Comment your questions, and we will make a reel on good questions. Follow so you don't miss the next episode.",
 cap_mg='Fatimayude Cake Shop, episode 12: Ellaa divasavum discount koduthal kachavadam engottu pokum? Discout nalkum munpu cost parishodhikkuka. Ningalkku ithil enthu sanshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum. Adutha episode nashtappedathirikkan follow cheyyu.')

desk('pzk005', 'service_pricing', 'A', 'സേവനങ്ങൾക്ക് വിലയിടാൻ\nമണിക്കൂർ നോക്കണോ?', [('W', 'wide', 'സേവനങ്ങൾക്ക് വിലയിടാൻ മണിക്കൂർ നോക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ തന്നെ ചെയ്യുന്ന രീതി മാറ്റണം.'), ('W', 'close', 'മണിക്കൂർ നോക്കിയില്ലെങ്കിൽ പിന്നെ എങ്ങനെ?'), ('K', 'panel:laptop', 'കിരൺ ചെയ്തത് മുഴുവൻ ജോലിക്കും ഒരു തുകയാണ്.'), ('K', 'panel:growth', 'ഉപഭോക്താവിന് കിട്ടുന്ന ഫലത്തിന്റെ വില നോക്കുക.'), ('W', 'wide', 'സമയം പോകുന്നതങ്ങ് മറന്നേക്കാമെന്നോ?'), ('K', 'panel:scale', 'സമയം മാത്രമല്ല, ആ സേവനത്തിന്റെ മൂല്യമാണ്.'), ('K', 'panel:tick', 'മുഴുവൻ ജോലിയുടെയും നിരക്ക് മുൻകൂട്ടി പറയുക.'), ('W', 'gag:papers', 'ഓഹോ, സംഗതി പിടി കിട്ടി!'), ('K', 'react:laugh', 'അതെ, മൂല്യത്തിന് വിലയിട്ടാൽ കച്ചവടം മാറും.'), ('W', 'close', 'ഇനി മുതൽ അങ്ങനെ നോക്കാം.')],
 'സമയമല്ല മൂല്യം\nവിലയിടാൻ', topics.CTAS['price'][0], example='കിരൺ', theme='faq', opener='phone',
 cap_ml='സേവനങ്ങൾക്ക് വിലയിടുമ്പോൾ മണിക്കൂർ മാത്രമല്ല നോക്കേണ്ടത്. ഉപഭോക്താവിന് കിട്ടുന്ന ഫലത്തിന്റെ മൂല്യം കൂടി കണക്കിലെടുക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='How to price your services based on value rather than just hours worked.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')
