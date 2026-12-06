# gst: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd124', 'trader', 'A', 'office', '20 ലക്ഷം കടന്നു. GST ഇല്ലാതെ 6 മാസം.', [('A', 'wide', 'രാഹുലേ, ടേൺഓവർ 20 ലക്ഷം കടന്നു. ഇപ്പോഴും GST രജിസ്ട്രേഷൻ ഇല്ല.'), ('V', 'V', 'നേഹ, സേവനം ആണല്ലേ? 20 ലക്ഷം വരെ സുരക്ഷിതമാണല്ലോ എന്ന് കരുതി.'), ('A', 'A', 'സേവനത്തിന് ലിമിറ്റ് 20 ലക്ഷമാണ്. കടന്നാൽ തुरജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'ലിമിറ്റ് കടന്ന ഉടൻ നോട്ടീസ് വരും.')],
 '20 ലക്ഷം = സേവന ലിമിറ്റ്\nകടന്നാൽ രജിസ്ട്രേഷൻ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='സേവന ബിസിനസുകാരന് GST ലിമിറ്റ് 20 ലക്ഷം രൂപയാണ്. ഈ തുക കടന്നാൽ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. അറിയാതെ കടന്നാൽ പിഴയും ഈടാക്കും. നിങ്ങളുടെ ടേൺഓവർ എത്രയാണ്?',
 cap_en='For service businesses, the GST limit is 20 lakh rupees. Once crossed, registration is mandatory. If you cross it unknowingly, penalties apply. What is your turnover?',
 cap_mg='Service business ku GST limit 20 lakh rupees. Ie thuka kadantha registration nirbhandhman. Ariyathe kadantha penalty edakkum. Ninge turnover ethran?')

duo('gd125', 'new_company', 'A', 'library', 'GST അപേക്ഷ 3 ദിവസം. എങ്ങനെ?', [('A', 'wide', 'അനൂപേ, GST രജിസ്ട്രേഷൻ ആര്പിച്ച് 30 ദിവസമെന്ന് കരുതി. എന്താ 3 ദിവസം?'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തോ മാറ്റം വന്നോ? മുമ്പ് എത്ര ദിവസം എടുക്കും?'), ('A', 'A', '2025 നവംബർ മുതൽ ലോ-റിസ്ക് അപേക്ഷകൾക്ക് 3 വർക്കിംഗ് ദിവസത്തിൽ അപ്രൂവൽ.'), ('V', 'wide', 'ലോ-റിസ്ക് ആണെങ്കിൽ വേഗം വരും.')],
 'ലോ-റിസ്ക് = 3 ദിവസം\nഅപ്രൂവൽ സാധ്യത', topics.CTAS['gst'][0], theme='new',
 cap_ml='GST രജിസ്ട്രേഷൻ അപ്രൂവൽ കൂടുതൽ വേഗത്തിലായി. 2025 നവംബർ മുതൽ ലോ-റിസ്ക് അപേക്ഷകൾക്ക് 3 വർക്കിംഗ് ദിവസത്തിൽ അപ്രൂവൽ ലഭിക്കും. മറ്റ് കേസുകൾക്ക് 7 ദിവസം വരെ എടുക്കും. നിങ്ങളുടെ അപേക്ഷ ശരിയാണോ?',
 cap_en='GST registration approval is faster now. From Nov 2025, low-risk applications get approval in 3 working days. Others may take up to 7 days. Is your application ready?',
 cap_mg='GST registration approval kooduthal vegathilaayi. 2025 November muthal low-risk applications ku 3 working daysil approval labikkum. Morth keesukku 7 days varudekkum. Ninge application shariayano?')

duo('gd127', 'nri_business', 'A', 'rooftop', 'ദുബായിൽ ബിസിനസ്. കേരളത്തിൽ GST?', [('A', 'wide', 'ശ്യാമേ, ദുബായിൽ നിന്ന് കേരളത്തിലേക്ക് സേവനം നൽകുന്നു. GST വേണോ?'), ('V', 'V', 'ആര്യേ, ഇന്റർ-സ്റ്റേറ്റ് സേവനം അല്ലേ? ലിമിറ്റ് 20 ലക്ഷം വരെ സുരക്ഷിതമാണല്ലോ?'), ('A', 'A', 'ഇന്റർ-സ്റ്റേറ്റ് സേവനങ്ങൾക്ക് 20 ലക്ഷം വരെ GST ഇല്ല. അതിനുപേരും ആവശ്യമില്ല.'), ('V', 'wide', '20 ലക്ഷം വരെ സുരക്ഷിതം. കടന്നാൽ മാത്രം രജിസ്ട്രേഷൻ.')],
 'ഇന്റർ-സ്റ്റേറ്റ് സേവനം\n20 ലക്ഷം വരെ സുരക്ഷിതം', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ദുബായിൽ നിന്ന് കേരളത്തിലേക്ക് സേവനം നൽകുമ്പോൾ, 20 ലക്ഷം രൂപ വരെ GST അടയ്ക്കേണ്ടതില്ല. ഇത് ഇന്റർ-സ്റ്റേറ്റ് സേവനമാണ്. 20 ലക്ഷം കടന്നാൽ മാത്രം രജിസ്ട്രേഷൻ ആവശ്യം. നിങ്ങളുടെ ടേൺഓവർ എത്രയാണ്?',
 cap_en="When providing services from Dubai to Kerala, you don't need to pay GST up to 20 lakh rupees. This is an inter-state service. Registration is needed only if you cross 20 lakh. What is your turnover?",
 cap_mg='Dubai nilum Kerala-ilke service nalakkumbol, 20 lakh rupees varude GST adakkendathil. Ith inter-state service man. 20 lakh kadantha matham registration avashyam. Ninge turnover ethran?')

duo('gd128', 'online_seller', 'A', 'gym', 'GST ഇല്ലാതെ വിൽപ്പന. പിഴ എത്ര?', [('A', 'wide', 'ജസ്റ്റിനേ, GST രജിസ്ട്രേഷൻ ഇല്ലാതെ 6 മാസം വിൽപ്പന നടത്തി. എന്ത് ചെയ്യും?'), ('V', 'V', 'റിയാ, എന്താ, പിഴ വരും? എത്ര വരും?'), ('A', 'A', 'ടാക്സ് + 18% ഇന്ററസ്റ്റ് + 10,000 രൂപ അല്ലെങ്കിൽ 10% പിഴ, ഏത് കൂടുതലാണോ.'), ('V', 'wide', 'വൈകി അടച്ചാൽ ഇന്ററസ്റ്റ് കൂടും.')],
 'വൈകി അടയ്ക്കരുത്\nഇന്ററസ്റ്റ് കൂടും', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷൻ ഇല്ലാതെ വിൽപ്പന നടത്തിയാൽ, ടാക്സും 18% ഇന്ററസ്റ്റും പിഴയും അടയ്ക്കണം. പിഴ 10,000 രൂപ അല്ലെങ്കിൽ ടാക്സിന്റെ 10%, ഏത് കൂടുതലാണോ. വൈകി അടച്ചാൽ ഇന്ററസ്റ്റ് കൂടും. നിങ്ങൾക്ക് GST അടച്ചിട്ടുണ്ടോ?',
 cap_en='If you sell without GST registration, you must pay tax, 18% interest, and a penalty. The penalty is 10,000 rupees or 10% of tax, whichever is higher. Late payment increases interest. Have you paid your GST?',
 cap_mg='GST registration illathe vilppana nadakkhicha, tax, 18% interest, penalty adakkanam. Penalty 10,000 rupees allekil tax-inthu 10%, ethu kooduthalaano. Vaiki adakkha interest koodum. Ninge GST adakkithundoo?')

duo('gt129', 'trader', 'A', 'beach', '3 കാര്യം: GST റിട്ടേൺ വൈകിയാൽ', [('A', 'wide', 'നിഖിലേ, GST റിട്ടേൺ വൈകി. എന്ത് ചെയ്യും?'), ('V', 'V', 'ദിവ്യേ, എന്താ, പിഴ വരും? എത്ര?'), ('A', 'A', 'ദിവസത്തിന് 50 രൂപ. നിൽ റിട്ടേണിന് 20 രൂപ. പരമാവധി 2,000 രൂപ.'), ('V', 'wide', 'നിൽ റിട്ടേൺ ഉടൻ ഫയൽ ചെയ്യൂ.')],
 '50 രൂപ/ദിവസം\nനിൽ റിട്ടേൺ 20 രൂപ', topics.CTAS['gst'][0], theme='tip',
 cap_ml='GST റിട്ടേൺ വൈകിയാൽ ദിവസത്തിന് 50 രൂപ പിഴ. നിൽ റിട്ടേണിന് 20 രൂപ. പരമാവധി 2,000 രൂപ. നിൽ റിട്ടേൺ ഉടൻ ഫയൽ ചെയ്യുക. നിങ്ങളുടെ റിട്ടേൺ ടൈമിലാണോ?',
 cap_en='If GST return is late, penalty is 50 rupees per day. Nil return is 20 rupees. Max 2,000 rupees. File nil returns immediately. Is your return on time?',
 cap_mg='GST return vaikichiya daily 50 rupees penalty. Nil return 20 rupees. Max 2,000 rupees. Nil return udan file cheyyuka. Ninge return timeilaano?')

toon('gx14', 'trader', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'തട്ടുകടയിലെ മസാല കോയമ്പത്തൂരിലേക്ക്.\nGST വേണോ?', [('A', 'അപ്പൂപ്പേ, നമ്മുടെ മസാല കോയമ്പത്തൂരിലേക്ക് അയച്ചാൽ GST എടുക്കണോ?'), ('B', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ വരുമാന പരിധി നോക്കാതെ GST വേണം.'), ('A', 'അപ്പോൾ സർവീസുകൾക്കോ?'), ('B', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്കുള്ള സർവീസുകൾക്ക് ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്.')],
 {'title': 'സംസ്ഥാനാന്തര വിൽപ്പന', 'rows': [('സാധനങ്ങൾ', 'തുടക്കത്തിൽ തന്നെ വേണം'), ('സർവീസുകൾ', 'ഇരുപത് ലക്ഷം വരെ ഇളവ്'), ('വരുമാനം', 'പരിധി ബാധകമല്ല')], 'total': ('മറ്റ് സംസ്ഥാനം', 'GST നിർബന്ധം')},
 ['മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ GST വേണം.', 'സർവീസുകൾക്ക് ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്.'],
 'സംസ്ഥാനം മാറുമ്പോൾ,\nശ്രദ്ധയോടെ ചെയ്യുക.', topics.CTAS['gst'][1], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=14, next='അടുത്ത സീസൺ', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 14:\nമറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് കച്ചവടം ചെയ്യുമ്പോൾ GST നിയമങ്ങൾ എന്തൊക്കെയാണ്?\nവ്യക്തതയ്ക്കായി LIMIT എന്ന് കമന്റ് ചെയ്യൂ.\nതുടർന്ന് അറിയാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Amal's Online Shop, episode 14:\nKnow the GST rules for inter-state supply of goods and services.\nComment LIMIT for details.\nFollow for more episodes.",
 cap_mg="Amal's Online Shop, episode 14:\nInter-state sales and GST rules clearly explained.\nLIMIT ennu comment cheyyoo.\nFollow cheyyoo.")

