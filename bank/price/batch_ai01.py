# price: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd025', 'service_pricing', 'A', 'office', 'ഡിസൈനിംഗ് വർക്കിന്\nമണിക്കൂറിന് നിരക്ക് വച്ചാൽ?', [('A', 'wide', 'രാഹുലേ, ഒരു ലോഗോ ചെയ്യാൻ രണ്ടു മണിക്കൂറേ എടുത്തുള്ളൂ, അതിനാൽ കുറച്ചു നിരക്കേ വാങ്ങിയുള്ളൂ.'), ('V', 'V', 'നേഹ, വേഗത്തിൽ ചെയ്തതുകൊണ്ട് വരുമാനം കുറഞ്ഞോ?'), ('A', 'A', 'കസ്റ്റമറിന് കിട്ടുന്ന റിസൾട്ടിന്റെ മൂല്യം നോക്കി നിരക്ക് വാങ്ങണം.'), ('V', 'wide', 'സമയമല്ല, ചെയ്യുന്ന ജോലിയുടെ മൂല്യമാണ് അളക്കേണ്ടത്.')],
 'സമയം നോക്കരുത്\nമൂല്യം നോക്കൂ', topics.CTAS['price'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസുകളിൽ സമയത്തിന് മാത്രം നിരക്ക് ഇടുന്നത് വരുമാനം കുറയ്ക്കും. ചെയ്യുന്ന ജോലിയുടെ മൂല്യവും ക്ലയന്റിന് കിട്ടുന്ന ഫലവും നോക്കി നിരക്ക് നിശ്ചയിക്കുക. കൂടുതൽ അറിയാൻ PRICING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Charging only for hours in a service business can limit your earnings. Price based on the value and results delivered to the client. Comment PRICING to know more.',
 cap_mg='Service businessil samayathinu maathram nirakku idunnathu varumaanam kuraykkum. Joleyude moolyam nokki nirakku nishchayikkoo. Kooduthal ariyaan PRICING enn kamenth cheyyoo.')

duo('pzd026', 'new_product_price', 'B', 'home', 'പാക്കറ്റ് സാധനത്തിൽ\nഎന്ത് നിരക്ക് എഴുതണം?', [('A', 'wide', 'അരുണേ, പുതിയ സ്നാക്സ് പാക്കറ്റിൽ നിരക്ക് മാറ്റിയെഴുതാൻ സാധിക്കുമോ?'), ('V', 'V', 'സ്നേഹേ, പാക്കറ്റിൽ എത്ര വരെ കൂട്ടി എഴുതാം?'), ('A', 'A', 'MRP എഴുതിയാൽ അതിനേക്കാൾ കൂടുതൽ വാങ്ങാൻ പാടില്ലെന്ന് നിയമമുണ്ട്.'), ('V', 'wide', 'എല്ലാ നികുതിയും ഉൾപ്പെടെയുള്ള MRP വേണം ലേബലിൽ കാണിക്കാൻ.')],
 'MRP ലേബലിൽ\nനിയമം പാലിക്കണം', topics.CTAS['price'][1], theme='faq',
 cap_ml='പാക്ക് ചെയ്ത ഉൽപ്പന്നങ്ങളിൽ MRP കാണിക്കുന്നത് ലീഗൽ മെട്രോളജി നിയമപ്രകാരമാണ്. നികുതികൾ ഉൾപ്പെടെയുള്ള MRP മാത്രമേ പ്രിന്റ് ചെയ്യാവൂ. കൂടുതൽ അറിയാൻ MARGIN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Showing MRP on packaged goods follows Legal Metrology rules. Always print MRP inclusive of all taxes. Comment MARGIN to learn more.',
 cap_mg='Pack cheytha ulppannangalil MRP kaanikkunnathu niyamaprakaaramaanu. Nikuthikal ulppadethiya MRP maathram print cheyyoo. Kooduthal ariyaan MARGIN enn kamenth cheyyoo.')

duo('pzd027', 'discount_trap', 'B', 'beach', '30% കൂട്ടി\n30% കുറച്ചാൽ ലാഭമോ?', [('A', 'wide', 'നിഖിലേ, നിരക്ക് മുപ്പത് ശതമാനം കൂട്ടിയിട്ട് അതേ ഡിസ്കൗണ്ട് കൊടുത്തു.'), ('V', 'V', 'ദിവ്യേ, അപ്പോൾ പഴയ നിരക്കിൽ തന്നെ എത്തിയോ?'), ('A', 'A', 'ആദ്യം കൂട്ടി പിന്നെ കുറച്ചാൽ യഥാർത്ഥ സംഖ്യ താഴെയാകും.'), ('V', 'wide', 'ഡിസ്കൗണ്ട് നൽകും മുമ്പ് യഥാർത്ഥ ലാഭം കൃത്യമായി ബോധ്യപ്പെടണം.')],
 'കണക്ക് തെറ്റരുത്\nനഷ്ടത്തിൽ വീഴരുത്', topics.CTAS['price'][0], theme='new',
 cap_ml='ശതമാനം കൂട്ടി അതേ ശതമാനം ഡിസ്കൗണ്ട് നൽകിയാൽ പഴയ തുകയിൽ എത്തില്ല. കണക്കുകൾ കൃത്യമായി പരിശോധിച്ച് മാത്രം ഡിസ്കൗണ്ട് നൽകുക. കൂടുതൽ അറിയാൻ PRICING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Increasing a percentage and discounting the same percentage will not bring you back to the original figure. Check your math before offering discounts. Comment PRICING to learn more.',
 cap_mg='Shathamaanam kootthi athe shathamaanam discount nalkiyaal pazhaya thukayil etthilla. Kanakukal parishodhichu maathram discount nalkoo. Kooduthal ariyaan PRICING enn kamenth cheyyoo.')

duo('pzd028', 'price_raise', 'A', 'rooftop', 'പുതിയ നിരക്ക്\nപെട്ടെന്ന് കൂട്ടിയാൽ കസ്റ്റമർ പോകുമോ?', [('A', 'wide', 'ശ്യാമേ, സാധനങ്ങളുടെ ചെലവ് കൂടി, നാളെ മുതൽ നിരക്ക് കൂട്ടുകയാണ്.'), ('V', 'V', 'ആര്യേ, പറയുന്ന ദിവസം തന്നെ കൂട്ടിയാൽ അവർ കവർന്നെടുക്കുമോ?'), ('A', 'A', 'ഒരു മാസം മുമ്പ് കൃത്യമായ കാരണം പറഞ്ഞ് അറിയിപ്പ് നൽകണം.'), ('V', 'wide', 'മുൻകൂട്ടി പറഞ്ഞാൽ കസ്റ്റമർ വിശ്വസിക്കും.')],
 'കട നടത്തുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['price'][1], theme='crm',
 cap_ml='നിരക്ക് വർദ്ധിപ്പിക്കുമ്പോൾ കസ്റ്റമർമാർക്ക് മുൻകൂട്ടി അറിയിപ്പും വ്യക്തമായ കാരണവും നൽകണം. ഇത് വിശ്വാസ്യത നിലനിർത്താൻ സഹായിക്കും. കട നടത്തുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='When raising prices, give your customers advance notice and a valid reason. This helps maintain trust. Send this to a friend running a shop.',
 cap_mg='Nirakku vardhippikkumpol customerkalkku munkootthi ariyippum kaaranavum nalkanam. Ithu vishvaasyatha nilanarthaan sahaayikkum. Kada nadathunna koottukaaranu ithu ayachu kodukkoo.')

duo('pzd029', 'home_seller_price', 'B', 'classroom', 'വീട്ടു ബിസിനസിൽ\nലാഭം കാണുന്നില്ലേ?', [('A', 'wide', 'ആദർശേ, വീട്ടിൽ ഉണ്ടാക്കുന്ന കേക്ക് വിറ്റിട്ടും കൈയിൽ ഒന്നും ബാക്കിയില്ല.'), ('V', 'V', 'നിമ്മീ, കറന്റ് ബില്ലും പാക്കിംഗും കണക്കിൽ എടുത്തോ?'), ('A', 'A', 'സ്വന്തം അധ്വാനവും മറ്റ് ചെലവുകളും ചേർത്ത വേണം നിരക്ക് നിശ്ചയിക്കാൻ.'), ('V', 'wide', 'എല്ലാ ചെറിയ ചെലവും കൂട്ടിയാലേ യഥാർത്ഥ ലാഭം അറിയൂ.')],
 'എല്ലാ ചെലവും\nകൃത്യമായി കൂട്ടൂ', topics.CTAS['price'][0], theme='faq',
 cap_ml='ഹോം ബിസിനസ് ചെയ്യുമ്പോൾ സ്വന്തം സമയവും പാക്കിംഗും വൈദ്യുതിയുമെല്ലാം ചെലവിൽ കൂട്ടണം. എല്ലാ ചെലവുകളും കണക്കാക്കിയാൽ മാത്രമേ കൃത്യമായ ലാഭം ലഭിക്കൂ. കൂടുതൽ അറിയാൻ PRICING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When running a home business, include your own time, packing, and utilities in your costs. Counting every expense reveals your true profit. Comment PRICING to learn more.',
 cap_mg='Home business cheyyumpol svantham samayavum packingum meetharum chelavil koottanam. Ellam kanakkayakkyaale laabham ariyooh. Kooduthal ariyaan PRICING enn kamenth cheyyoo.')

duo('pzd030', 'service_pricing', 'A', 'metro', '50% മാർക്കപ്പ്\nഎന്നാൽ 50% മാർജിനാണോ?', [('A', 'wide', 'കിരണേ, അമ്പത് ശതമാനം മാർക്കപ്പ് ഇട്ടപ്പോൾ വലിയ ലാഭമാണെന്ന് കരുതി.'), ('V', 'V', 'അഞ്ജലീ, അത് അമ്പത് ശതമാനം മാർജിൻ അല്ലേ?'), ('A', 'A', 'അമ്പത് ശതമാനം മാർക്കപ്പ് വന്നാൽ മാർജിൻ മുപ്പത്തിമൂന്ന് ശതമാനമാണ്.'), ('V', 'wide', 'മാർജിനും മാർക്കപ്പും തിരിച്ചറിഞ്ഞില്ലെങ്കിൽ കണക്ക് തെറ്റും.')],
 'മാർജിനും മാർക്കപ്പും\nവ്യത്യസ്തമാണ്', topics.CTAS['price'][1], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും ഒന്നല്ല. അമ്പത് ശതമാനം മാർക്കപ്പ് എന്നാൽ ഏകദേശം മുപ്പത്തിമൂന്ന് ശതമാനം മാർജിൻ മാത്രമാണ്. കൂടുതൽ അറിയാൻ MARGIN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Margin and markup are not the same. A 50% markup equals roughly a 33% margin. Comment MARGIN to learn more.',
 cap_mg='Marginum markupum onnalla. Ambathu shathamaanam markup ennaal 33 shathamaanam margin maathramaannu. Kooduthal ariyaan MARGIN enn kamenth cheyyoo.')

duo('pzt031', 'home_seller_price', 'A', 'library', '3 കാര്യം:\nനിരക്ക് നിശ്ചയിക്കും മുമ്പ്', [('A', 'wide', 'അനൂപേ, സാധനം ഉണ്ടാക്കുന്ന ചെലവ് മാത്രം നോക്കി നിരക്ക് ഇടരുത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('A', 'A', 'പാക്കിംഗ്, പെയ്മെന്റ് ഗേറ്റ്\u200cവേ, റിട്ടേൺ ചെലവ് എന്നിവയും കൂട്ടണം.'), ('V', 'wide', 'എല്ലാ ചെലവും ചേർത്ത ശേഷമേ മാർജിൻ കൂട്ടാവൂ.')],
 'മൂന്ന് ചെലവുകൾ\nഓർമ്മയിൽ വേണം', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഉൽപ്പന്നങ്ങൾക്ക് നിരക്ക് നിശ്ചയിക്കുമ്പോൾ പാക്കിംഗ്, പെയ്മെന്റ് ഗേറ്റ്\u200cവേ, റിട്ടേൺ ചെലവ് എന്നിവ മറക്കരുത്. ഇവയെല്ലാം ചേർത്ത ശേഷമേ ലാഭവിഹിതം കൂട്ടാവൂ. കൂടുതൽ അറിയാൻ PRICING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="When setting product prices, don't forget packing, payment gateway fees, and returns. Add your margin only after accounting for all costs. Comment PRICING to learn more.",
 cap_mg='Ulppannangalkku nirakku nishchayikkumpol packing, payment gateway, return chelavukal marakkaruthu. Ellam chertha sheshame laabham koottaavoo. Kooduthal ariyaan PRICING enn kamenth cheyyoo.')
