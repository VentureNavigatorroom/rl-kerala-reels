# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd079', 'home_seller_price', 'A', 'home', 'സ്റ്റോക്ക് അല്ലെങ്കിൽ മെറ്റീരിയൽ\nചെലവ് മാത്രം കൂട്ടിയാണോ\nവിലയിടുന്നത്?', [('A', 'wide', 'അരുണേ, സ്റ്റോക്ക് അല്ലെങ്കിൽ മെറ്റീരിയൽ വില മാത്രം നോക്കി ഉൽപ്പന്നത്തിന് വിലയിട്ടാൽ കച്ചവടം നഷ്ടത്തിലാകാം.'), ('V', 'V', 'സ്നേഹേ, മറ്റെല്ലാ ചെലവുകളും കണക്കിൽ കൂട്ടണ്ടേ?'), ('A', 'A', 'സ്വന്തം സമയവും വാടകയും പാക്കിംഗ് ചാർജും ജിഎസ്ടിയും എല്ലാം ഇതിൽ ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'എല്ലാ ചെലവുകളും കൂട്ടിയാൽ മാത്രമേ കൃത്യമായ മാർജിൻ ലഭിക്കൂ.')],
 'എല്ലാ ചെലവുകളും കൂട്ടുക,\nമാർജിൻ ഉറപ്പാക്കുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='ഉൽപ്പന്നത്തിന് വിലയിടുമ്പോൾ മെറ്റീരിയൽ വില മാത്രമല്ല നോക്കേണ്ടത്. വാടകയും സ്വന്തം സമയവും അടക്കം എല്ലാ ചെലവുകളും കണക്കാക്കണം.',
 cap_en="When pricing products, don't just count material costs. Include rent, your time, and all other expenses.",
 cap_mg='Ulpannathinu vilayidumpol material vila mathram nokkaruth. Rentum samayavum ellam include cheyyuka. PRICING enn comment cheyyu')

duo('pzt080', 'service_pricing', 'A', 'office', '3 കാര്യം: സേവന നിരക്ക് നിശ്ചയിക്കാൻ', [('A', 'wide', 'രാഹുലേ, സേവനങ്ങൾ നൽകാൻ മണിക്കൂറിന് ചാർജ് ചെയ്യണോ അതോ ജോലിക്ക് മൊത്തമായി നിരക്ക് ഇടണോ?'), ('V', 'V', 'നേഹ, ഇതിൽ ഏതാണ് നല്ലത് എന്ന് പലർക്കും സംശയമുണ്ട്.'), ('A', 'A', 'കസ്റ്റമർക്ക് ലഭിക്കുന്ന മൂല്യവും നിങ്ങളുടെ സമയവും നോക്കി വേണം നിരക്ക് തീരുമാനിക്കാൻ.'), ('V', 'wide', 'മത്സര വില ഒരു പരിശോധന മാത്രമാണ്, ഉത്തരമല്ല.')],
 'മൂല്യം നോക്കി വിലയിടുക,\nവിജയം സ്വന്തമാക്കുക', topics.CTAS['price'][1], theme='tip',
 cap_ml='സേവനങ്ങൾക്കായി നിരക്ക് നിശ്ചയിക്കുമ്പോൾ മണിക്കൂർ നിരക്കോ അതോ ജോലിക്ക് മൊത്തമായോ നൽകാം. കസ്റ്റമർക്ക് കിട്ടുന്ന മൂല്യം പ്രധാനം.',
 cap_en='When pricing services, you can choose hourly or whole-job rates based on the value delivered.',
 cap_mg='Servicesinu vilayidumpol value nokki rate fix cheyyuka. Competitor price oru check mathram aanu. MARGIN enn comment cheyyu')

duo('pzd081', 'new_product_price', 'A', 'library', 'പുതിയ ഉൽപ്പന്നത്തിന് വിലയിടുമ്പോൾ ഈ\nഅബദ്ധം പറ്റാറുണ്ടോ?', [('A', 'wide', 'അനൂപേ, മാർജിനും മാർക്കപ്പും ഒന്നാണെന്ന് കരുതി വിലയിടുന്നതാണ് പലരുടെയും വലിയ അബദ്ധം.'), ('V', 'V', 'ഗ്രീഷ്മേ, രണ്ടും തമ്മിൽ വ്യത്യാസം ഉണ്ടോ?'), ('A', 'A', 'മാർജിൻ എന്നത് വിൽക്കുന്ന വിലയുടെ ലാഭമാണ്, മാർക്കപ്പ് ചെലവിന്റെയും.'), ('V', 'wide', 'ഇത് തെറ്റിയാൽ കണക്കുകൾ മുഴുവൻ തെറ്റും.')],
 'മാർജിനും മാർക്കപ്പും,\nവ്യത്യാസം മനസ്സിലാക്കുക', topics.CTAS['price'][0], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും ഒന്നാണെന്ന് കരുതരുത്. മാർജിൻ വിൽപന വിലയെ ആശ്രയിക്കുമ്പോൾ മാർക്കപ്പ് ചെലവിനെ ആശ്രയിക്കുന്നു.',
 cap_en="Don't confuse margin and markup. Margin is based on selling price, while markup is based on cost.",
 cap_mg='Marginum markuppum onnalla. Randum randu kanakkaanu. PRICING enn comment cheyyu')

duo('pzd084', 'service_pricing', 'B', 'office', 'മാർക്കറ്റ് പ്ലേസ് ചാർജുകൾ ഉൽപ്പന്ന\nവിലയിൽ കൂട്ടാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ വഴി സാധനങ്ങൾ വിൽക്കുമ്പോൾ ഗേറ്റ്\u200cവേ ചാർജും കമ്മീഷനും പലരും കണക്കിൽ കൂട്ടാറില്ല.'), ('V', 'V', 'നേഹ, ഇത് വലിയ നഷ്ടത്തിന് കാരണമാകില്ലേ?'), ('A', 'A', 'ഓരോ പ്ലാറ്റ്\u200cഫോം ചാർജും റിട്ടേൺ ചെലവുകളും ഉൽപ്പന്ന വില നിശ്ചയിക്കുമ്പോൾ തന്നെ ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ ലാഭം ഉറപ്പാക്കാം.')],
 'ചാർജുകൾ ഒഴിവാക്കരുത്,\nവില കൃത്യമായി ഇടുക', topics.CTAS['price'][1], theme='new',
 cap_ml='ഓൺലൈൻ പ്ലാറ്റ്\u200cഫോം ചാർജുകളും ഗേറ്റ്\u200cവേ ഫീസും റിട്ടേൺ വരുന്ന ചെലവുകളും ഉൽപ്പന്ന വിലയിടുമ്പോൾ തന്നെ കണക്കിൽ ഉൾപ്പെടുത്തണം.',
 cap_en='Always include marketplace fees, gateway charges, and return costs when calculating your product price.',
 cap_mg='Online platform chargesum return costum vilayidumbol thanne add cheyyuka. MARGIN enn comment cheyyu')

desk('pzk003', 'service_pricing', 'A', 'സേവനങ്ങൾക്ക് വിലയിടുന്നത്\nഎങ്ങനെയെന്ന് നോക്കാം', [('W', 'wide', 'സത്യം പറ, സേവനങ്ങൾക്ക് വിലയിടുമ്പോൾ ഞാൻ എവിടെയാണ് തെറ്റ് ചെയ്യുന്നത്?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ സമയം മാത്രം നോക്കാതെ മൂല്യം കൂടി നോക്കി നീ വിലയിടണം.'), ('W', 'close', 'മണിക്കൂർ കണക്കാക്കിയല്ലേ എല്ലാവരും നിരക്ക് നിശ്ചയിക്കുന്നത്?'), ('K', 'panel:laptop', 'മെൽവിൻ ഓരോ പ്രൊജക്റ്റും ചെയ്തപ്പോൾ സമയം മാത്രമല്ല നോക്കിയത്.'), ('K', 'panel:growth', 'കസ്റ്റമറിന് ലഭിക്കുന്ന ഫലത്തിന്റെ മൂല്യം കൂടി അവൻ കണക്കിലെടുത്തു.'), ('W', 'think:idea', 'അപ്പോൾ കസ്റ്റമറിന് കിട്ടുന്ന നേട്ടമല്ലേ നമ്മൾ നോക്കേണ്ടത്?'), ('K', 'panel:scale', 'ചെലവുകളും സ്വന്തം സമയവും കൂട്ടിയതിന് ശേഷം കൃത്യമായി ചെയ്യുക.'), ('K', 'panel:tick', 'വിപണിയിലെ മറ്റ് നിരക്കുകൾ പരിശോധനയ്ക്കായി മാത്രം ഉപയോഗിക്കുക.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ഞാൻ ഇതുവരെ കണക്കിൽ എടുത്തിരുന്നില്ലേ!'), ('K', 'react:laugh', 'ശരിയായ രീതിയിൽ കണക്കുകൂട്ടി ചെയ്താൽ കൃത്യമായി മുന്നോട്ട് പോകാം.'), ('W', 'close', 'ഇനി മുതൽ ഈ രീതി തന്നെ പിന്തുടരാം.')],
 'സമയമല്ല മൂല്യമാണ്\nവില നിശ്ചയിക്കേണ്ടത്', topics.CTAS['price'][0], example='മെൽവിൻ', theme='faq', opener='notice',
 cap_ml='സേവനങ്ങൾക്ക് വിലയിടുമ്പോൾ സമയത്തിനൊപ്പം കസ്റ്റമറിന് ലഭിക്കുന്ന മൂല്യം കൂടി കണക്കിലെടുക്കുക. വിപണി നിരക്കുകൾ പരിശോധനയ്ക്കായി മാത്രം ഉപയോഗിക്കുക.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Price your services based on the value delivered to the customer rather than just hours spent. Use competitor rates only as a check.',
 cap_mg='PRICING')

desk('pzk004', 'discount_trap', 'A', 'ഡിസ്കൗണ്ട് ഇടും മുമ്പ്\nഇത് അറിയാമോ?', [('W', 'wide', 'സത്യം പറ, ഹന്ന പോലെ ഡിസ്കൗണ്ട് കൊടുത്താൽ എന്റെ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഓരോ ഡിസ്കൗണ്ടും നൽകും മുമ്പ് നീയും ചെലവ് നോക്കണം.'), ('W', 'close', 'വില കുറച്ച് വിറ്റാൽ കസ്റ്റമേഴ്സിനെ കിട്ടില്ലേ?'), ('K', 'panel:shop', 'അവൾ ഡിസ്കൗണ്ട് നൽകിയപ്പോഴും യഥാർത്ഥ ചെലവ് കൃത്യമായി കണക്കാക്കിയിരുന്നു.'), ('K', 'panel:shield', 'മറ്റുള്ളവർ കുറയ്ക്കുന്നത് കണ്ട് ഒരിക്കലും നഷ്ടത്തിൽ വിൽക്കരുത്.'), ('W', 'wide', 'ചെലവുകൾ കഴിഞ്ഞുള്ള തുകയിലാണോ ഡിസ്കൗണ്ട് നൽകേണ്ടത്?'), ('K', 'panel:scale', 'ഓരോ ഡിസ്കൗണ്ടും നിർബന്ധമായും യഥാർത്ഥ ചെലവിനും മുകളിലായിരിക്കണം.'), ('K', 'panel:calendar', 'പരിമിത ദിവസങ്ങളിൽ മാത്രം ഇത്തരം ഓഫറുകൾ കൃത്യമായി നൽകുക.'), ('W', 'gag:papers', 'ഇങ്ങനെ കണക്ക് കൂട്ടാതെയാണ് ഞാൻ ഇതുവരെ ഡിസ്കൗണ്ട് കൊടുത്തത്!'), ('K', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ കച്ചവടത്തിൽ എപ്പോഴും വിജയം കണ്ടെത്താം.'), ('W', 'close', 'ഇനി മുതൽ കണക്കില്ലാതെ ഡിസ്കൗണ്ട് നൽകില്ല.')],
 'ഡിസ്കൗണ്ട് നൽകും മുമ്പ്\nചെലവ് കണക്കാക്കൂ', topics.CTAS['price'][1], example='ഹന്ന', theme='faq', opener='notice',
 cap_ml='ഡിസ്കൗണ്ട് നൽകും മുമ്പ് ഉൽപ്പന്നത്തിന്റെ യഥാർത്ഥ ചെലവ് കണക്കാക്കുക. ഡിസ്കൗണ്ട് തുക എപ്പോഴും ചെലവിനേക്കാൾ മുകളിലായിരിക്കണം.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Always calculate your actual costs before offering discounts, ensuring prices remain well above your base expenses.',
 cap_mg='MARGIN')

