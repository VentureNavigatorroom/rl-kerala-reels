# gtm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd049', 'first_customers', 'A', 'classroom', 'ആദ്യ വിൽപ്പന എങ്ങനെ ലഭിക്കും?', [('A', 'wide', 'ആദർശേ, എല്ലാവരും എന്റെ ഗസ്റ്റമർ എന്ന് കരുതി. ഒരാൾ പോലും വിൽക്കാൻ കിട്ടിയില്ല.'), ('V', 'V', 'നിമ്മീ, എങ്ങനെ കണ്ടെത്താൻ?'), ('A', 'A', 'ഒരു പോക്കറ്റ്, ഒരു പ്രശ്നം, ഒരു ഇടം. അവിടെ മാത്രം ശ്രദ്ധിക്കൂ.'), ('V', 'wide', 'വ്യാപകമായി വിളിക്കേണ്ടതില്ല. കൃത്യമായ ഉത്തരം വേണം.')],
 'നാളിതു മുതൽ\nഒരു പോക്കറ്റ് മാത്രം', topics.CTAS['gtm'][0], theme='faq',
 cap_ml="പലർക്കും ആദ്യ വിൽപ്പന ലഭിക്കാത്തത് 'എല്ലാവരും' എന്നോട് വിൽക്കാൻ ശ്രമിക്കുന്നതുകൊണ്ടാണ്. ഒരു പ്രത്യേക ഗ്രൂപ്പിനെ, ഒരു പ്രശ്നത്തെ, ഒരു ഇടത്തെ മാത്രം നോക്കൂ. നിങ്ങളുടെ ആദ്യ ഗസ്റ്റമർ ആരാ?",
 cap_en='Yes, the first sale is hard when you try to sell to everyone. Focus on one niche, one problem, and one place. Who is your first customer?',
 cap_mg='ennamele kelle vellam vittu valayamma koodayilla. oru poket, oru prashnam, oru idam. ningu kuttathu ennak? oru poket tharunna koodi.')

duo('jmd050', 'local_shop_gtm', 'B', 'office', 'ഏത് ചാനലാണ് ആദ്യം?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈനും ഓഫ്ലൈനും ഒരേസമയം ചെയ്തു. ഒരു തരത്തിലും വിജയിച്ചില്ല.'), ('V', 'V', 'നേഹ, എന്താണ് പിശകു?'), ('A', 'A', 'ഒരു പ്രധാന ചാനൽ മാത്രം. അത് പ്രവർത്തിച്ചാൽ മാത്രം അടുത്തത്.'), ('V', 'wide', 'ചാനലുകൾ ഒന്നിച്ച് തുടങ്ങാൻ പറ്റില്ല.')],
 'ഒരു ചാനൽ മാത്രം\nപിന്നെ അടുത്തത്', topics.CTAS['gtm'][0], theme='new',
 cap_ml='എല്ലാ ചാനലുകളും ഒരേസമയം തുടങ്ങിയാൽ ശ്രദ്ധ വിഭജിക്കപ്പെടും. ഒന്നിനെ പൂർണ്ണമായും പഠിച്ച് അടുത്തതിലേക്ക് പോകുക. നിങ്ങൾക്ക് ഏത് ചാനലാണ് ഉപയോഗിക്കുന്നത്?',
 cap_en='Yes, the first sale is hard when you try to sell to everyone. Focus on one niche, one problem, and one place. Who is your first customer?',
 cap_mg='channalluke orusamayangal thudangal. onnu puranam koodi. ningu kuttathu ennak? oru channel tharunna koodi.')

duo('jmd051', 'b2b_service_gtm', 'A', 'metro', 'മൂന്ന് മാസം മുമ്പത്തെ കസ്റ്റമർ', [('A', 'wide', 'കിരണേ, മൂന്ന് മാസം മുമ്പ് വിൽത്ത കസ്റ്റമർ ഇപ്പോൾ എവിടെയാണ്?'), ('V', 'V', 'അഞ്ജലീ, എന്താണ് ചെയ്തത്?'), ('A', 'A', 'അവർക്ക് വീണ്ടും വേണ്ടതെന്തെന്ന് ചോദിക്കുക. അവരുടെ അഭിപ്രായം എടുക്കുക.'), ('V', 'wide', 'പഴയ കസ്റ്റമർ പുതിയ വിൽപ്പനയുടെ കണ്ണാടിയാണ്.')],
 'പുതിയ വിൽപ്പന\nപഴയ കസ്റ്റമർ വഴി', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='പുതിയ കസ്റ്റമർമാരെ തേടുന്നതിന് മുൻപ് പഴയവരെ ചോദിക്കൂ. അവരുടെ അഭിപ്രായം പുതിയ വിൽപ്പനയ്ക്ക് വഴി തുറക്കും. നിങ്ങളുടെ പഴയ കസ്റ്റമർമാർക്ക് വീണ്ടും വിൽക്കാൻ സാധിക്കുമോ?',
 cap_en='Yes, the first sale is hard when you try to sell to everyone. Focus on one niche, one problem, and one place. Who is your first customer?',
 cap_mg='pazhayakusthamar evide? unayakusthamar ekkum koodi. ningu kuttathu ennachu aalichu.')

duo('jmd052', 'distributor_route', 'B', 'beach', 'ഇത് കൂടെക്കൊണ്ടുപോകൂ', [('A', 'wide', 'നിഖിലേ, പുതിയ മൊബൈൽ ഫോൺ വാങ്ങിയ ശേഷം എന്റെ കസ്റ്റമർമാർ എവിടെ?'), ('V', 'V', 'ദിവ്യേ, എന്താണ് ചെയ്തത്?'), ('A', 'A', 'അവർക്ക് വീണ്ടും വേണ്ടതെന്തെന്ന് ചോദിക്കുക. അവരുടെ അഭിപ്രായം എടുക്കുക.'), ('V', 'wide', 'പുതിയ വിൽപ്പനയ്ക്ക് ഒരു മൊബൈൽ ഫോൺ പോലെ എല്ലാം വേണ്ടതില്ല.')],
 'ഒരു മൊബൈൽ ഫോൺ\nഒരു കസ്റ്റമർ മാത്രം', topics.CTAS['gtm'][1], theme='new',
 cap_ml='പുതിയ മൊബൈൽ ഫോൺ വാങ്ങിയ ശേഷം എന്റെ കസ്റ്റമർമാർ എവിടെ? ഒരു മൊബൈൽ ഫോൺ പോലെ എല്ലാം വേണ്ടതില്ല. ഒരു കസ്റ്റമർ മാത്രം വേണം. നിങ്ങളുടെ കസ്റ്റമർമാർക്ക് വീണ്ടും വിൽക്കാൻ സാധിക്കുമോ?',
 cap_en='Yes, the first sale is hard when you try to sell to everyone. Focus on one niche, one problem, and one place. Who is your first customer?',
 cap_mg='pazhayakusthamar evide? unayakusthamar ekkum koodi. ningu kuttathu ennachu aalichu.')

duo('jmt053', 'first_customers', 'B', 'gym', '3 കാര്യം', [('A', 'wide', 'ജസ്റ്റിനേ, എല്ലാവരും എന്റെ ഗസ്റ്റമർ എന്ന് കരുതി. ഒരാൾ പോലും വിൽക്കാൻ കിട്ടിയില്ല.'), ('V', 'V', 'റിയാ, എങ്ങനെ കണ്ടെത്താൻ?'), ('A', 'A', 'ഒരു പോക്കറ്റ്, ഒരു പ്രശ്നം, ഒരു ഇടം. അവിടെ മാത്രം ശ്രദ്ധിക്കൂ.'), ('V', 'wide', 'വ്യാപകമായി വിളിക്കേണ്ടതില്ല. കൃത്യമായ ഉത്തരം വേണം.')],
 'നാളിതു മുതൽ\nഒരു പോക്കറ്റ് മാത്രം', topics.CTAS['gtm'][0], theme='tip',
 cap_ml="പലർക്കും ആദ്യ വിൽപ്പന ലഭിക്കാത്തത് 'എല്ലാവരും' എന്നോട് വിൽക്കാൻ ശ്രമിക്കുന്നതുകൊണ്ടാണ്. ഒരു പ്രത്യേക ഗ്രൂപ്പിനെ, ഒരു പ്രശ്നത്തെ, ഒരു ഇടത്തെ മാത്രം നോക്കൂ. നിങ്ങളുടെ ആദ്യ ഗസ്റ്റമർ ആരാ?",
 cap_en='Yes, the first sale is hard when you try to sell to everyone. Focus on one niche, one problem, and one place. Who is your first customer?',
 cap_mg='ennamele kelle vellam vittu valayamma koodayilla. oru poket, oru prashnam, oru idam. ningu kuttathu ennak? oru poket tharunna koodi.')

desk('jmk001', 'first_customers', 'A', 'മുരളി എല്ലാർക്കും\nകച്ചവടം തുടങ്ങി!', [('W', 'wide', 'സത്യം പറ, മുരളി കേരളം മുഴുവൻ ഒരേ ദിവസം വിറ്റില്ലേ? ഞാൻ എന്റെ കട പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ മനസ്സിലാക്കണം ആരാണ് നിന്റെ ആദ്യ കസ്റ്റമർ എന്ന്.'), ('W', 'close', 'ആദ്യം എല്ലാവർക്കും വിറ്റാൽ പോരെ, പിന്നെ ബാക്കി സ്ഥലത്തേക്ക് നോക്കാം?'), ('K', 'panel:idea', 'മുരളി ചെയ്തത് ഒരു നിഷ്, ഒരു സ്ഥലം, ഒരു പ്രശ്നം മാത്രം നോക്കി തുടരുകയാണ്.'), ('K', 'panel:tick', 'ആദ്യം അവർ എവിടെ സമയം ചെലവിടുന്നു എന്ന് കണ്ടുപിടിച്ചു വിൽക്കുക.'), ('W', 'think:phone', 'എല്ലാവരെയും ഒരേ സമയം വിളിച്ചാൽ കുഴപ്പമില്ലെന്നാണോ കരുതിയത്?'), ('K', 'wide', 'ഒരു ചാനൽ മാത്രം ആദ്യം തിരഞ്ഞെടുത്ത് ടെസ്റ്റ് ചെയ്യുക.'), ('K', 'panel:growth', 'തുടക്കത്തിൽ ഫൗണ്ടർ തന്നെ നേരിട്ട് വിറ്റ് എതിർപ്പുകൾ മനസ്സിലാക്കണം.'), ('W', 'gag:papers', 'അപ്പോൾ പരസ്യം കൊടുത്തതൊക്കെ വെറുതെയാണോ പോയത്?'), ('K', 'react:laugh', 'പരസ്യത്തിന് മുമ്പ് ചെറിയ രീതിയിൽ ഒരു സ്ഥലത്ത് ലോഞ്ച് ചെയ്യുക.'), ('W', 'close', 'ശരി, ഞാൻ ആദ്യം ഒരു കസ്റ്റമറെ മാത്രം കണ്ടെത്താം.')],
 'ചെറിയ രീതിയിൽ ലോഞ്ച് ചെയ്യുക\nഒരു ചാനൽ മാത്രം തിരഞ്ഞെടുക്കുക', topics.CTAS['gtm'][1], example='മുരളി', theme='faq', opener='shop',
 cap_ml='എല്ലാർക്കും ഒരേസമയം വിൽക്കാൻ നോക്കാതെ ആദ്യ കസ്റ്റമറെ കണ്ടെത്തൂ. മുരളി ചെയ്തതുപോലെ ഒരു നിഷിൽ മാത്രം ശ്രദ്ധ കേന്ദ്രീകരിക്കുക. ഫൗണ്ടർ നേരിട്ട് വിറ്റ് തുടങ്ങൂ.',
 cap_en='Focus on your first customer niche before expanding everywhere. Founder-led sales help you learn objections early.',
 cap_mg='നിങ്ങളുടെ ആദ്യ കസ്റ്റമർ ആരാണ്?')

desk('jmk002', 'local_shop_gtm', 'A', 'ഷീലയുടെ കട പൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, ഞാൻ ഇത് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ തന്നെ ലോക്കൽ സെർച്ച് ശരിയാക്കണം.'), ('W', 'close', 'ആളുകൾ വരാൻ എന്ത് ചെയ്യണം?'), ('K', 'panel:search', 'ഷീല ചെയ്തത് ഒരു മെയിൻ ചാനൽ നോക്കുക എന്നതാണ്.'), ('K', 'panel:chat', 'ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ വഴി അവൾ തുടങ്ങി.'), ('W', 'think:phone', 'ഞാൻ എവിടെയാണ് പരസ്യം കൊടുക്കേണ്ടത്?'), ('K', 'panel:tick', 'പരസ്യത്തിന് മുമ്പ് ഒരു മാർക്കറ്റിൽ വിൽക്കുക.'), ('K', 'panel:growth', 'ഫൗണ്ടർ തന്നെ നേരിട്ട് വിറ്റ് ശീലങ്ങൾ പഠിക്കുക.'), ('W', 'gag:shake', 'ഇതൊക്കെ ഒറ്റ ദിവസം കൊണ്ട് ചെയ്യാൻ പറ്റുമോ!'), ('K', 'react:laugh', 'പതുക്കെ ചെയ്താൽ മതി. പ്ലാൻ നോക്കി ചെയ്യുക.'), ('W', 'close', 'ഞാൻ ഉടൻ തന്നെ പ്ലാൻ മാറ്റാം.')],
 'ലോക്കൽ സെർച്ച് ശരിയാക്കുക\nപ്ലാൻ തയ്യാറാക്കുക', topics.CTAS['gtm'][0], example='ഷീല', theme='faq', opener='notice',
 cap_ml='കട തുറന്നാൽ മാത്രം പോരാ, ആളുകൾ അറിയണം. ഷീല ചെയ്തതുപോലെ ഗൂഗിൾ പ്രൊഫൈൽ ഉപയോഗിച്ച് ലോക്കൽ കസ്റ്റമർമാരെ കണ്ടെത്തൂ.',
 cap_en='Local shops need a Google Business Profile to get discovered by nearby buyers.',
 cap_mg='ഗൂഗിൾ പ്രൊഫൈൽ എങ്ങനെ സെറ്റ് ചെയ്യും?')

