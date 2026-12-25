# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzt047', 'service_pricing', 'B', 'office', '3 കാര്യം: സേവനങ്ങൾക്ക് വില\nനിശ്ചയിക്കാൻ', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിന് ലഭിക്കുന്ന ഫലം നോക്കി വില ഇടാം.'), ('V', 'V', 'നേഹ, മണിക്കൂർ നോക്കി മാത്രം എടുത്താൽ നഷ്ടമല്ലേ?'), ('A', 'A', 'വലിയ പ്രോജക്റ്റുകളിൽ വാല്യൂ ബേസ്ഡ് രീതി നോക്കൂ.'), ('V', 'wide', 'സമയം അല്ല, റിസൾട്ട് ആണ് കസ്റ്റമർ വാങ്ങുന്നത്.')],
 'വിലയല്ല പ്രധാനം\nഫലമാണ് പ്രധാനം', topics.CTAS['price'][0], theme='tip',
 cap_ml='സേവനങ്ങൾക്ക് എങ്ങനെ വിലയിടണം എന്ന് നോക്കാം. മണിക്കൂർ നോക്കാതെ റിസൾട്ട് നോക്കി വില നിശ്ചയിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='How to price services based on value rather than hours. What is your pricing strategy? Comment below.',
 cap_mg='Sevanangalkku eppadi vilayidanam? Comment cheyyoo.')

duo('pzd048', 'home_seller_price', 'B', 'home', 'വീട്ടിൽ ഉണ്ടാക്കുന്ന പലഹാരം\nവിൽക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, പച്ചക്കറിയുടെ വില മാത്രം കൂട്ടിയാൽ പോരാ.'), ('V', 'V', 'സ്നേഹേ, കറന്റ് ബില്ലും പാക്കിങ് ചെലവും നോക്കിയോ?'), ('A', 'A', 'എല്ലാ ചെലവുകളും ചേർത്താൽ മാത്രമേ കൃത്യമാകൂ.'), ('V', 'wide', 'ഓരോ ചെറിയ ചെലവും കണക്കിൽ കൂട്ടൂ.')],
 'ചെലവുകൾ കൃത്യമായാൽ\nലാഭം വ്യക്തമാകും', topics.CTAS['price'][1], theme='crm',
 cap_ml='വീട്ടിൽ നിന്ന് ബിസിനസ് ചെയ്യുന്നവർ എല്ലാ ചെലവുകളും കണക്കിൽ കൂട്ടുന്നുണ്ടോ? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Make sure to count every hidden cost when pricing home-made products. Comment your pricing questions.',
 cap_mg='Veetil ninnu business cheyyunnavar ella selavukalum kanakkil koottunundo?')

duo('pzd050', 'discount_trap', 'A', 'hospital', 'എല്ലാ ദിവസവും ഡിസ്കൗണ്ട് കൊടുത്താൽ', [('A', 'wide', 'ജോസഫേ, കച്ചവടം കൂടുന്നുണ്ടോ എന്ന് നോക്കിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, ചെലവിനേക്കാൾ താഴെ പോയാൽ പണിയാകും.'), ('A', 'A', 'ഓഫർ നൽകിയാലും ലാഭം ബാക്കി വേണം.'), ('V', 'wide', 'ഡിസ്കൗണ്ട് നൽകും മുൻപ് കണക്ക് നോക്കൂ.')],
 'ഡിസ്കൗണ്ട് കൂടിയാൽ\nകണക്ക് പിഴയ്ക്കും', topics.CTAS['price'][1], theme='new',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en="Things to keep in mind while offering discounts so you don't run into losses. Comment below.",
 cap_mg='Discount nalkumbol sraddhikkenda karyangal.')

duo('pzd051', 'price_raise', 'B', 'rooftop', 'ഉൽപ്പന്നങ്ങളുടെ വില ഉയർത്തുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, പെട്ടെന്ന് വില കൂട്ടിയാൽ കസ്റ്റമർ പോകും.'), ('V', 'V', 'ആര്യേ, കാര്യങ്ങൾ മുൻകൂട്ടി അറിയിച്ചിരുന്നോ?'), ('A', 'A', 'യഥാർത്ഥ കാരണം കസ്റ്റമറെ ബോധ്യപ്പെടുത്തൂ.'), ('V', 'wide', 'വില വർദ്ധനവിന് കൃത്യമായ സമയം വേണം.')],
 'പറഞ്ഞു മനസ്സിലാക്കി\nവില കൂട്ടുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='വില കൂട്ടേണ്ടി വരുമ്പോൾ കസ്റ്റമേഴ്സിനെ എങ്ങനെ അറിയിക്കണം? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='How to raise prices without losing customers. Drop your comments.',
 cap_mg='Vila koottendi varumbol customersine eppadi ariyikkanam?')

duo('pzd052', 'home_seller_price', 'A', 'metro', 'ഓൺലൈൻ വഴി ഉൽപ്പന്നം വിൽക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, പാ്ലാറ്റ്\u200cഫോം ചാർജ് കണക്കിൽ കൂട്ടിയോ?'), ('V', 'V', 'അഞ്ജലീ, ഡെലിവറി ചെലവ് ആരുടെ തലയിലാണ്?'), ('A', 'A', 'എല്ലാ ചെറിയ ഫീസും വിലയിൽ ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'ഓൺലൈൻ വിൽപ്പനയിൽ കണക്ക് കൃത്യമാകണം.')],
 'ഓൺലൈൻ കച്ചവടത്തിൽ\nചെലവുകൾ ഏറെയാണ്', topics.CTAS['price'][1], theme='crm',
 cap_ml='ഓൺലൈൻ വഴി വിൽക്കുമ്പോൾ പ്ലാറ്റ്\u200cഫോം ചാർജുകൾ എങ്ങനെ കണക്കാക്കണം? കമന്റ് ചെയ്യൂ.',
 cap_en='How to factor in platform and delivery charges for online sales. Comment your thoughts.',
 cap_mg='Online vazhi vilkkumbol platform charges eppadi kanakakkanam?')

duo('pzt053', 'service_pricing', 'B', 'office', 'സേവനങ്ങൾക്ക് ജിഎസ്ടി ചേർക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, നൽകുന്ന ബില്ലിൽ ജിഎസ്ടി ഉണ്ടോ?'), ('V', 'V', 'നേഹ, രജിസ്റ്റർ ചെയ്ത സ്ഥാപനം നിർബന്ധമായും വേണം.'), ('A', 'A', 'തുക ജിഎസ്ടി ഉൾപ്പെടെയാണോ എന്ന് വ്യക്തമാക്കൂ.'), ('V', 'wide', 'ബില്ലിൽ കൃത്യമായ വിവരങ്ങൾ കാണിക്കണം.')],
 'നിയമപരമായ ബില്ലുകൾ\nനൽകാൻ മറക്കരുത്', topics.CTAS['price'][0], theme='tip',
 cap_ml='സേവനങ്ങൾക്ക് ബില്ല് നൽകുമ്പോൾ ജിഎസ്ടി എങ്ങനെ രേഖപ്പെടുത്തണം? കമന്റ് ചെയ്യൂ.',
 cap_en='How to show GST in service invoices correctly. Drop your comments.',
 cap_mg='Sevanangalkku bill nalkumbol GST eppadi rekeduthanam?')

toon('pzx09', 'price_raise', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മൂമ്മ'}, 'പുതിയ നിരക്ക്.\nകസ്റ്റമർ അറിയാൻ\nഎന്ത് വേണം?', [('A', 'അമ്മൂമ്മേ, നിരക്ക് മാറ്റം അറിയിക്കാൻ എന്ത് ചെയ്യണം?'), ('B', 'ഫാത്തിമേ, പുതിയ നിരക്ക് വ്യക്തമായ നോട്ടീസോടെ, കാരണത്തോടെ കസ്റ്റമേഴ്സിനെ മുൻകൂട്ടി അറിയിക്കണം.'), ('A', 'പെട്ടെന്ന് മാറ്റിയാൽ അവർക്ക് വിഷമമാകില്ലേ?'), ('B', 'തീർച്ചയായും, കൃത്യമായ മുൻകൂർ നോട്ടീസ് നൽകിയാൽ കസ്റ്റമേഴ്സിന് അത് മനസ്സിലാക്കാൻ എളുപ്പമാകും.')],
 {'title': 'നിരക്ക് മാറ്റം', 'rows': [('മുൻകൂർ നോട്ടീസ്', 'നൽകുക'), ('കാരണം', 'വ്യക്തമാക്കുക'), ('വിശ്വാസം', 'നിലനിർത്തുക')], 'total': ('വില', 'ശ്രദ്ധിക്കുക')},
 ['നിരക്ക് മാറ്റം നോട്ടീസോടെ നൽകുക.', 'മാറ്റത്തിനുള്ള കാരണം വ്യക്തമാക്കുക.'],
 'നിരക്ക് മാറ്റുമ്പോൾ കസ്റ്റമർ\nഅറിയട്ടെ, വിശ്വാസം ഒട്ടും\nകുറയാതെ നോക്കട്ടെ.', topics.CTAS['price'][0], mentor='B', series='ഫാത്തിമയുടെ കേക്ക് കട', ep=9, next='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം', scene='shop', theme='faq',
 cap_ml='ഫാത്തിമയുടെ കേക്ക് കട, എപ്പിസോഡ് 9: പുതിയ നിരക്ക് നടപ്പിലാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കൃത്യമായ മുൻകൂർ നോട്ടീസും കാരണവും നൽകേണ്ടത് എങ്ങനെയെന്ന് ഈ വീഡിയോയിൽ കാണാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. പുതിയ എപ്പിസോഡുകൾ നഷ്ടമാകാതിരിക്കാൻ ഫോളോ ചെയ്യൂ PRICING',
 cap_en='Fathimayude Cake Kada, episode 9: Learn how to announce price changes with proper notice and reasons for your business. Drop your questions in comments, and follow for more! PRICING',
 cap_mg='Fathimayude Cake Kada, episode 9: New prices appol notice nalkunnathu eppadi ennariyu. Comment cheyyu, follow cheyyu! PRICING')

toon('pzx10', 'discount_trap', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മൂമ്മ'}, 'മാർജിനും മാർക്കപ്പും\nതമ്മിലുള്ള വ്യത്യാസം\nഎന്താണ്?', [('A', 'അമ്മൂമ്മേ, മാർജിനും മാർക്കപ്പും ഒന്നുതന്നെയാണോ?'), ('B', 'അല്ല ഫാത്തിമേ, മാർജിൻ എന്നത് വിൽപ്പന വിലയെ ആശ്രയിച്ചും, മാർക്കപ്പ് ചെലവിനെ ആശ്രയിച്ചുമാണ്.'), ('A', 'ഇത് കണക്കാക്കാൻ എന്ത് ചെയ്യണം?'), ('B', 'അമ്പത് ശതമാനം മാർക്കപ്പ് എന്നാൽ ഏകദേശം മുപ്പത്തിമൂന്ന് ശതമാനം മാർജിൻ മാത്രമാണ്.')],
 {'title': 'മാർജിനും മാർക്കപ്പും', 'rows': [('മാർജിൻ', 'വിൽപ്പന വില അടിസ്ഥാനം'), ('മാർക്കപ്പ്', 'ചെലവ് അടിസ്ഥാനം'), ('വ്യത്യാസം', 'തിരിച്ചറിയുക')], 'total': ('കണക്ക്', 'കൃത്യമാക്കുക')},
 ['മാർജിനും മാർക്കപ്പും തിരിച്ചറിയുക.', 'കൃത്യമായ ശതമാനം കണക്കാക്കുക.'],
 'മാർജിൻ മാർക്കപ്പ് കണക്കുകൾ\nഅറിയുക, വില നിശ്ചയിക്കുമ്പോൾ\nതെറ്റുകൾ ഒഴിവാക്കുക.', topics.CTAS['price'][1], mentor='B', series='ഫാത്തിമയുടെ കേക്ക് കട', ep=10, next='ഓൺലൈൻ ആപ്പിൽ വിൽക്കുമ്പോൾ', scene='shop', theme='faq',
 cap_ml='ഫാത്തിമയുടെ കേക്ക് കട, എപ്പിസോഡ് 10: മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ? ബിസിനസിൽ ഇത് എങ്ങനെ കണക്കാക്കണമെന്ന് ഈ വീഡിയോയിൽ കാണാം. പുതിയ എപ്പിസോഡുകൾക്കായി പേജ് ഫോളോ ചെയ്യൂ MARGIN',
 cap_en='Fathimayude Cake Kada, episode 10: Learn the difference between margin and markup for your small business. Follow for more episodes! MARGIN',
 cap_mg='Fathimayude Cake Kada, episode 10: Margin um markup um thammilulla vyathyasam ariyu. Follow cheyyu! MARGIN')

