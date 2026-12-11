# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd033', 'service_pricing', 'A', 'office', 'ഡിസൈൻ നിരക്ക് എങ്ങനെ നിശ്ചയിക്കും?', [('A', 'wide', 'രാഹുലേ, ഡിസൈൻ വർക്കിന് നിരക്ക് എങ്ങനെ ഇടും?'), ('V', 'V', 'നേഹ, മണിക്കൂർ നോക്കിയോ അതോ വർക്ക് നോക്കിയോ?'), ('A', 'A', 'റിസൾട്ടിന്റെ വില നോക്കി വേണം നിരക്ക്.'), ('V', 'wide', 'மதிப்பு അറിഞ്ഞ് നിരക്ക് ഇടുക.')],
 'വില നോക്കൂ\nനിരക്ക് ഉയർത്താം', topics.CTAS['price'][1], theme='faq',
 cap_ml='സേവനങ്ങൾക്ക് നിരക്ക് വെക്കുമ്പോൾ കസ്റ്റമർക്ക് കിട്ടുന്ന മൂല്യം കൂടി നോക്കണം. മണിക്കൂർ മാത്രമല്ല ഇതിൽ പ്രധാനം. നിങ്ങളുടെ സേവനത്തിന് എങ്ങനെയാണ് നിരക്ക് ഇടുന്നത്?',
 cap_en='When pricing services, look at the value delivered to the customer, not just hours. How do you price your services?',
 cap_mg='Sevanangalkku nirakk vekkumbol customer-ku kittunna mulyam koodi nokkanam. Manikkur mathramalla ithil pradhanam. Ningalude sevanathinu enganeyanu nirakk idunnathu?')

duo('pzd034', 'new_product_price', 'A', 'office', 'പുതിയ ഉൽപ്പന്നത്തിന് വിലയിട്ടോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ഉൽപ്പന്നം വിപണിയിൽ ഇറക്കി.'), ('V', 'V', 'നേഹ, ഇതിന്റെ വില എങ്ങനെ കൂട്ടണം?'), ('A', 'A', 'കോസ്റ്റ് കൂടെ മാർജിൻ ചേർക്കണം.'), ('V', 'wide', 'കണക്ക് കൃത്യമായാൽ കച്ചവടം സുരക്ഷിതം.')],
 'മാർജിൻ നോക്കൂ\nവിജയം നേടാം', topics.CTAS['price'][0], theme='new',
 cap_ml='പുതിയ ഉൽപ്പന്നങ്ങൾ ഇറക്കുമ്പോൾ കോസ്റ്റും പ്രോഫിറ്റ് മാർജിനും കൃത്യമായി കണക്കാക്കണം. നിങ്ങളുടെ പുതിയ ഉൽപ്പന്നത്തിന്റെ നിരക്ക് എങ്ങനെയാണ് നിശ്ചയിച്ചത്?',
 cap_en='When launching new products, calculate cost and profit margin accurately. How did you fix the price for your new item?',
 cap_mg='Puthiya ulppannangal irakkumbol cost-um profit margin-um krithyamayi kanakkanam. Ningalude puthiya ulppanathinte nirakk enganeyanu nishchiyichathu?')

duo('pzd036', 'price_raise', 'A', 'rooftop', 'ഉൽപ്പന്ന വില കൂട്ടാൻ പേടിയാണോ?', [('A', 'wide', 'ശ്യാമേ, സാധനങ്ങളുടെ വില കൂട്ടേണ്ടി വരുന്നു.'), ('V', 'V', 'ആര്യേ, കസ്റ്റമർ പിണങ്ങിപ്പോകുമോ?'), ('A', 'A', 'കാരണം പറഞ്ഞ് മുൻകൂട്ടി അറിയിക്കുക.'), ('V', 'wide', 'ന്യായമായ കാരണങ്ങൾ അംഗീകരിക്കപ്പെടും.')],
 'വിവരം നൽകൂ\nവില കൂട്ടാം', topics.CTAS['price'][0], theme='faq',
 cap_ml='വില കൂട്ടേണ്ടി വരുമ്പോൾ കസ്റ്റമർമാരെ മുൻകൂട്ടി കാര്യം അറിയിക്കണം. കൃത്യമായ കാരണം പറയുക എന്നത് പ്രധാനമാണ്. നിങ്ങൾ അവസാനമായി നിരക്ക് കൂട്ടിയത് എപ്പോഴാണ്?',
 cap_en='When raising prices, inform customers in advance with a clear reason. When was the last time you updated your rates?',
 cap_mg='Vila kootendi varumbol customer-mare munkootti karyam ariyikkanam. Krithyamaya karanam parayuka ennathu pradhanamanu. Ningal avasanamayi nirakk kootiyathu eppozhanu?')

duo('pzt037', 'service_pricing', 'B', 'library', '3 കാര്യം: സേവന നിരക്ക് നിശ്ചയിക്കാൻ', [('A', 'wide', 'അനൂപേ, സേവനങ്ങൾക്ക് നിരക്ക് വെക്കാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്ങനെയാണ് ഇത് കൃത്യമാക്കുക?'), ('A', 'A', 'ചെലവും സമയവും മൂല്യവും നോക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ പ്രധാനം.')],
 'മൂന്ന് കാര്യം\nശ്രദ്ധിക്കുക', topics.CTAS['price'][1], theme='tip',
 cap_ml='സേവനങ്ങൾ നൽകി വിജയിക്കാൻ ചെലവ്, സമയം, കസ്റ്റമർക്ക് കിട്ടുന്ന മൂല്യം എന്നിവ നോക്കി നിരക്ക് ഇടുക. ഈ മൂന്ന് കാര്യങ്ങൾ നിങ്ങളുടെ ബിസിനസിൽ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='To price services well, check cost, time, and value delivered. Do you consider these three factors in your business?',
 cap_mg='Sevanangal nalki vijayikkan chilav, samayam, customer-ku kittunna mulyam enna, nokki nirakk iduka. Ee moonu karyangal ningalude business-il shraddhickarundo?')
