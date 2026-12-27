# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd061', 'home_seller_price', 'B', 'home', 'എല്ലാ ചെലവുകളും കൂട്ടിയോ?', [('A', 'wide', 'അരുണേ, വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവും നോക്കണം.'), ('V', 'V', 'സ്നേഹേ, സാധനങ്ങളും വാടകയും മാത്രമാണോ ഉദ്ദേശിച്ചത്?'), ('A', 'A', 'സ്വന്തം സമയവും പാക്കിംഗ് ചെലവും കൂട്ടണം.'), ('V', 'wide', 'കണക്കിൽ പിഴച്ചാൽ ലാഭം കയ്യിൽ കിട്ടില്ല.')],
 'കൃത്യമായ കണക്ക്\nകച്ചവടത്തിന് അടിത്തറ', topics.CTAS['price'][0], theme='faq',
 cap_ml='വീട്ടിൽ ഉൽപ്പന്നങ്ങൾ ഉണ്ടാക്കി വിൽക്കുന്നവർക്ക് ഈ കണക്കുകൾ അറിയാമോ? എല്ലാ ചെലവുകളും ഉൾപ്പെടുത്തി മാത്രം വില നിശ്ചയിക്കുക. നിങ്ങളുടെ ബിസിനസിൽ ഈ പ്രശ്നം വരാറുണ്ടോ?',
 cap_en='Are you calculating all your costs before setting a price? Share your thoughts below.',
 cap_mg='Veettil nirthi business cheyyunnavar ithu sശ്രദ്ധിക്കുക. Ithu oru peerkkai share cheyyu.')

duo('pzd062', 'service_pricing', 'B', 'office', 'സേവനങ്ങൾക്ക് വിലയിടുന്നത്\nഎങ്ങനെയെന്ന് നോക്കാം', [('A', 'wide', 'രാഹുലേ, മണിക്കൂർ നോക്കിയാണോ സേവനത്തിന് കൂലി ഇടുന്നത്?'), ('V', 'V', 'നേഹ, അതല്ല, കസ്റ്റമറിന് കിട്ടുന്ന മൂല്യം നോക്കിയോ?'), ('A', 'A', 'ഉണ്ടാകുന്ന ഫലം നോക്കി വിലയിടുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'സമയം മാത്രമല്ല, അറിവും വിലമതിക്കുന്നതാണ്.')],
 'മൂല്യം നോക്കി\nവില നിശ്ചയിക്കൂ', topics.CTAS['price'][1], theme='crm',
 cap_ml='സേവനങ്ങൾ നൽകുന്നവർ എങ്ങനെയാണ് നിരക്ക് നിശ്ചയിക്കേണ്ടത്? മണിക്കൂർ നോക്കിയോ അതോ ലഭിക്കുന്ന ഫലം നോക്കിയോ? നിങ്ങളുടെ അഭിപ്രായം പങ്കുവെക്കൂ.',
 cap_en='How do you price your services? Based on hours or value delivered? Let us know.',
 cap_mg='Sevanangalkku vila idumpol enthellam sശ്രദ്ധikkam? Ithu oru frindinu send cheyyu.')

duo('pzd066', 'service_pricing', 'B', 'gym', 'ജിഎസ്ടി ഉൾപ്പെടുത്തിയുള്ള വില', [('A', 'wide', 'ജസ്റ്റിനേ, നൽകുന്ന ബില്ലിൽ ജിഎസ്ടി കൃത്യമായി കാണിക്കണം.'), ('V', 'V', 'റിയാ, ആ തുക കൂടി ചേർത്താണോ ബില്ല് നൽകുന്നത്?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങളുടെ ബില്ല് നിർബന്ധമാണ്.'), ('V', 'wide', 'നികുതി വിവരങ്ങൾ കസ്റ്റമറെ അറിയിച്ചിരിക്കണം.')],
 'ബില്ലിൽ നികുതി\nവ്യക്തമായി ചേർക്കുക', topics.CTAS['price'][0], theme='new',
 cap_ml='ബിസിനസ് ബില്ലുകളിൽ ജിഎസ്ടി എങ്ങനെയാണ് കാണിക്കേണ്ടത്? കൃത്യമായ നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='How to show GST in your business bills and invoices correctly.',
 cap_mg='GST billil eppadi kanikkanam? Ithu oru frindinu send cheyyu.')

toon('pzx11', 'home_seller_price', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മൂമ്മ'}, 'ഡെലിവറി ചെലവ്\nകണക്കാക്കാൻ മറന്നാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'അമ്മൂമ്മേ, ഡെലിവറി ചാർജ് കൂട്ടാത്തതിനാൽ ലാഭം കുറയുന്നു.'), ('B', 'ഫാത്തിമയേ, ഡെലിവറി ചെലവ് കൂടി ഉൽപ്പന്ന വിലയിൽ ഉൾപ്പെടുത്തണം.'), ('A', 'അതെയോ, അത് എങ്ങനെ കൃത്യമായി കണക്കാക്കും?'), ('B', 'ഓരോ യാത്രാ ചെലവും പാക്കിംഗ് ചെലവും മുൻകൂട്ടി നോക്കി വില നിശ്ചയിക്കൂ.')],
 {'title': 'ഡെലിവറി ചെലവ്', 'rows': [('യാത്രാ ചെലവ്', 'കണക്കാക്കുക'), ('പാക്കിംഗ്', 'ഉൾപ്പെടുത്തുക'), ('വില', 'ക്രമീകരിക്കുക')], 'total': ('ആകെ', 'ലാഭം ഉറപ്പാക്കുക')},
 ['ഡെലിവറി ചെലവ് വിലയിൽ ഉൾപ്പെടുത്തുക.', 'യാത്രാ ചെലവും പാക്കിംഗും കണക്കാക്കുക.'],
 'ഡെലിവറി ചെലവ് കൃത്യമാക്കൂ,\nലാഭം ചോർന്നുപോകാതെ നോക്കൂ.', topics.CTAS['price'][0], mentor='B', series='ഫാത്തിമയുടെ കേക്ക് കട', ep=11, next='റിട്ടേൺ വരുന്ന ഉൽപ്പന്നങ്ങളുടെ ചെലവ്', scene='shop', theme='faq',
 cap_ml='ഫാത്തിമയുടെ കേക്ക് കട, എപ്പിസോഡ് 11: ഡെലിവറി ചെലവ് വിലയിൽ ഉൾപ്പെടുത്തുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ഡെലിവറി ചെലവ് കൃത്യമായി കണക്കാക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nPRICING എന്ന് കമന്റ് ചെയ്യൂ.\n\nഫോളോ ചെയ്യാൻ മറക്കരുത്.',
 cap_en="Fatima's Cake Shop, episode 11: Learn how to include delivery cost in pricing. Calculate travel and packing costs properly. Comment your questions!\n\nComment PRICING.\n\nFollow for more.",
 cap_mg='Fathimayude Cake Shop, episode 11: Delivery cost pricing. Comment PRICING. Follow cheyyuka.')

desk('pzk002', 'discount_trap', 'A', 'എല്ലാ ദിവസവും ഡിസ്കൗണ്ട്\nകൊടുത്താൽ എന്താകും?', [('W', 'wide', 'സത്യം പറ, ബിസിനസിൽ ഡിസ്കൗണ്ട് കൊടുത്താൽ ഞാൻ കട പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഡിസ്കൗണ്ട് ഒരിക്കലും സ്വന്തം ചെലവിനേക്കാൾ താഴെ പോകരുത്.'), ('W', 'close', 'ഡിസ്കൗണ്ട് നൽകുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('K', 'panel:scale', 'ഫൈസൽ ഉൽപ്പന്നം വിൽക്കുമ്പോൾ എല്ലാ ചെലവുകളും കൃത്യമായി കണക്കാക്കാറുണ്ട്.'), ('K', 'panel:growth', 'ഡിസ്കൗണ്ട് നൽകുമ്പോഴും മാർജിൻ നഷ്ടപ്പെടാതെ അവൻ കൃത്യമായി നോക്കും.'), ('W', 'think:shop', 'ഉൽപ്പന്നത്തിന്റെ വില തീരുമാനിക്കാൻ ചെലവ് മാത്രം നോക്കിയാൽ മതിയോ?'), ('K', 'panel:docs', 'സ്റ്റോക്ക്, വാടക, ഡെലിവറി, ജിഎസ്ടി അടക്കം എല്ലാ ചെലവും കൂട്ടണം.'), ('K', 'panel:tick', 'ചെലവും മാർജിനും ചേർത്ത ശേഷം വേണം ഡിസ്കൗണ്ട് നൽകാൻ.'), ('W', 'gag:shake', 'ഇനിമുതൽ ലാഭം നോക്കാതെ ഒരു ഡിസ്കൗണ്ടും നൽകില്ല!'), ('K', 'wide', 'കൃത്യമായ കണക്കുകളോടെയുള്ള ഓഫറുകൾ ബിസിനസിനെ വളർത്തും.')],
 'ഡിസ്കൗണ്ട് നൽകാം\nകണക്കുകൾ സൂക്ഷിക്കാം', topics.CTAS['price'][1], example='ഫൈസൽ', theme='faq', opener='shop',
 cap_ml='ബിസിനസിൽ സ്ഥിരമായി ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ഉണ്ടാകുന്ന അപകടങ്ങൾ എന്തൊക്കെയാണ്? ശരിയായ മാർജിൻ എങ്ങനെ കണക്കാക്കാം? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Understanding the discount trap and how to protect your profit margins. Comment your questions below.',
 cap_mg='ഡിസ്കൗണ്ട് നൽകും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.')

