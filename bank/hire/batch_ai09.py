# hire: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd071', 'first_employee', 'A', 'office', 'ആദ്യത്തെ സ്റ്റാഫിനെ\nഎങ്ങനെ കണ്ടെത്താം?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കാൻ ലിങ്ക്ഡ്ഇൻ വഴി നോക്കിയാലോ?'), ('V', 'V', 'നേഹ, അതിനേക്കാൾ നല്ലത് നമ്മുടെ പരിചയത്തിലുള്ളവരോട് ചോദിക്കുന്നതാണ്.'), ('A', 'A', 'ക്യാമ്പസ് സെല്ലുകൾ വഴിയും ലോക്കൽ ഗ്രൂപ്പുകൾ വഴിയും നോക്കാം.'), ('V', 'wide', 'നല്ല റെഫറൻസ് കിട്ടിയാൽ വിശ്വാസം കൂടും.')],
 'പരിചയക്കാർ വഴി\nആളെ കണ്ടെത്തൂ', topics.CTAS['hire'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ആദ്യത്തെ ജീവനക്കാരനെ കണ്ടെത്താൻ എളുപ്പവഴികൾ നോക്കാം. പരിചയക്കാർ വഴിയോ ക്യാമ്പസ് സെല്ലുകൾ വഴിയോ ആളെ തിരയുന്നതാണ് തുടക്കത്തിൽ നല്ലത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Learn the best ways to find your first employee. Referrals and campus cells are often more effective than job boards for beginners. What doubts do you have? Comment below and we will make a reel for the best questions.',
 cap_mg='Ningalude adyathe jeevanakkaraney kandethan eluppavazhikal nokkam. Parichayakkarkkar vazhiyo campus cells vazhiyo aale thirayunnathaanu thudakkathil nallath. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('hxd072', 'hiring_mistake', 'A', 'beach', 'ഇന്റർവ്യൂവിൽ എന്ത്\nചോദിക്കണം?', [('A', 'wide', 'നിഖിലേ, എല്ലാവരോടും ഓരോ കാര്യങ്ങൾ ചോദിച്ചാൽ ആളെ എങ്ങനെ തിരിക്കും?'), ('V', 'V', 'ദിവ്യേ, എല്ലാ കാൻഡിഡേറ്റിനോടും ഒരേ ചോദ്യങ്ങൾ തന്നെ ചോദിക്കണം.'), ('A', 'A', 'എന്ത് ചെയ്യും എന്നല്ല അവർ മുൻപ് എന്ത് ചെയ്തു എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'ജോലിയുമായി ബന്ധപ്പെട്ട ചെറിയ ടാസ്ക് കൂടി നൽകാം.')],
 'ഒരേ ചോദ്യങ്ങൾ\nകൃത്യമായ ടാസ്ക്', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ഇന്റർവ്യൂവിൽ എല്ലാവരോടും ഒരേ ചോദ്യങ്ങൾ ചോദിക്കുന്നത് കൃത്യമായ താരതമ്യത്തിന് സഹായിക്കും. അവർ മുൻപ് ചെയ്ത കാര്യങ്ങളിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Ask the same questions to every candidate for a fair comparison. Focus on their past actions rather than hypothetical scenarios. What are your doubts? Comment below.',
 cap_mg='Interviewil ellavarodum ore chodyangal chodikunnathaanu nallath. Avar munpu cheytha karyangal chodikkoo. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('hxd073', 'fixed_term', 'A', 'metro', 'കരാർ ജീവനക്കാർക്ക്\nഗ്രാറ്റുവിറ്റി കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, ആറ് മാസത്തേക്ക് എടുത്ത സ്റ്റാഫിന് ഗ്രാറ്റുവിറ്റി കൊടുക്കണോ?'), ('V', 'V', 'അഞ്ജലീ, പുതിയ ലേബർ കോഡ് പ്രകാരം ഒരു വർഷം കഴിഞ്ഞാൽ അർഹതയുണ്ട്.'), ('A', 'A', 'ശമ്പളത്തിലും മറ്റ് ആനുകൂല്യങ്ങളിലും വിവേചനം കാണിക്കരുത്.'), ('V', 'wide', 'ഫിക്സഡ് ടേം സ്റ്റാഫിനും തുല്യ പരിഗണന നൽകണം.')],
 'ഒരു വർഷം കഴിഞ്ഞാൽ\nഗ്രാറ്റുവിറ്റി നൽകണം', topics.CTAS['hire'][0], theme='new',
 cap_ml='പുതിയ ലേബർ കോഡ് അനുസരിച്ച് കരാർ ജീവനക്കാർക്കും ആനുകൂല്യങ്ങളിൽ തുല്യതയുണ്ട്. ഒരു വർഷം പൂർത്തിയാക്കിയാൽ അവർക്ക് ഗ്രാറ്റുവിറ്റി നൽകണം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Under new Labour Codes, fixed-term employees are entitled to parity in benefits. They get gratuity after completing one year. Send this to a friend starting a business.',
 cap_mg='Puthiya Labour Code anusarichu fixed-term jeevanakkarkkum benefitsil thulyatha undu. Oru varsham kazhinjal gratuity nalkanam. Puthiya business thudanguna koottukaranu ithu ayachu kodukkoo.')

duo('hxd074', 'shop_staff', 'B', 'rooftop', 'ജോലിക്ക് എടുക്കും മുൻപ്\nറെഫറൻസ് നോക്കണോ?', [('A', 'wide', 'ശ്യാമേ, പഴയ ഓഫീസിൽ വിളിച്ച് അന്വേഷിക്കുന്നത് ശരിയാണോ?'), ('V', 'V', 'ആര്യേ, അന്വേഷിക്കാം പക്ഷെ അവരുടെ സമ്മതം രേഖാമൂലം വാങ്ങണം.'), ('A', 'A', 'ബാക്ക്ഗ്രൗണ്ട് ചെക്കിന് ജീവനക്കാരന്റെ അനുവാദം നിർബന്ധമാണ്.'), ('V', 'wide', 'അനുവാദമില്ലാതെ രഹസ്യമായി വിളിക്കുന്നത് ഒഴിവാക്കാം.')],
 'സമ്മതം വാങ്ങി\nഅന്വേഷിക്കാം', topics.CTAS['hire'][1], theme='crm',
 cap_ml='ജീവനക്കാരെ നിയമിക്കുമ്പോൾ മുൻപ് ജോലി ചെയ്ത സ്ഥലങ്ങളിൽ അന്വേഷിക്കുന്നത് നല്ലതാണ്. എന്നാൽ അവരുടെ അനുവാദം വാങ്ങാൻ മറക്കരുത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Checking references is important during hiring, but you must get written consent from the candidate first. What are your doubts? Comment below.',
 cap_mg='Jeevanakkare niyammikkumpol munpu joli cheytha sthalangalil anweshikkunnath nallathaanu. Ennal avarude anumatham vangan marakkathae. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('hxd075', 'tech_hire', 'A', 'classroom', 'സ്ത്രീകൾക്ക് മാത്രമായി\nപരസ്യം നൽകാമോ?', [('A', 'wide', 'ആദർശേ, നമ്മുടെ ഓഫീസിൽ പെണ്ണുങ്ങൾ മാത്രം മതി എന്ന് വെക്കാമോ?'), ('V', 'V', 'നിമ്മീ, ശമ്പളത്തിലോ നിയമനത്തിലോ ലിംഗവിവേചനം പാടില്ല.'), ('A', 'A', 'ഒരേ ജോലിക്കാർക്ക് ഒരേ ശമ്പളം തന്നെ നൽകണം.'), ('V', 'wide', 'ലിംഗഭേദമില്ലാതെ കഴിവുള്ളവരെ കണ്ടെത്താം.')],
 'ശമ്പളത്തിലും നിയമനത്തിലും\nവിവേചനം പാടില്ല', topics.CTAS['hire'][0], theme='faq',
 cap_ml='നിയമന കാര്യങ്ങളിൽ ലിംഗവിവേചനം പാടില്ലെന്ന് വേതന നിയമം വ്യക്തമാക്കുന്നു. ഒരേ ജോലിക്കു ഒരേ വേതനം ഉറപ്പാക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='The Code on Wages prohibits gender discrimination in recruitment and wages. Ensure equal pay for equal work. What are your doubts? Comment below.',
 cap_mg='Niyamana karyangalil gender discrimination paadilla. Ore joli cheyyunnavarkku ore shambalam urappakkanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('hxt076', 'fixed_term', 'B', 'library', '3 കാര്യം:\nസ്റ്റാഫിനെ നിയമിക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, പുതിയ ആളെ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുക എന്നതാണ് ആദ്യത്തെ കാര്യം.'), ('A', 'A', 'അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടാൻ പാടില്ല.'), ('V', 'wide', 'പത്ത് ജീവനക്കാരായാൽ POSH കമ്മിറ്റിയും വേണം.')],
 'നിയമങ്ങൾ പാലിച്ച്\nടീമിനെ വളർത്താം', topics.CTAS['hire'][1], theme='tip',
 cap_ml='ജീവനക്കാരെ നിയമിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ശമ്പള ഘടന, പത്ത് പേരായാലുള്ള ഇന്റേണൽ കമ്മിറ്റി എന്നിവ മറക്കരുത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Three key things to remember when hiring: issue an appointment letter, follow the 50% allowance rule, and set up a POSH committee if you have 10+ staff. What are your doubts? Comment below.',
 cap_mg='Jeevanakkare niyammikkumpol shradhikenda moonnu karyangal. Appointment letter, salary structure, internal committee enniva marakkathae. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('hxd077', 'shop_staff', 'A', 'home', 'കടയിലെ സ്റ്റാഫിന്\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ?', [('A', 'wide', 'അരുണേ, കടയിൽ നിൽക്കുന്നവർക്ക് എന്തിനാ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ജീവനക്കാർക്കും നിയമന ഉത്തരവ് നിർബന്ധമാണ്.'), ('A', 'A', 'ജോലി, സമയം, ശമ്പളം എന്നിവ അതിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ പിന്നീട് പരാതികൾ ഉണ്ടാവില്ല.')],
 'എല്ലാ സ്റ്റാഫിനും\nനിയമന ഉത്തരവ് നൽകണം', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കടയിലോ ഓഫീസിലോ ജോലി ചെയ്യുന്ന എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടത് അത്യാവശ്യമാണ്. ഗൾഫിലുള്ള നിങ്ങളുടെ സഹോദരന് ഈ വിവരം അയച്ചു കൊടുക്കൂ. അദ്ദേഹത്തിന് ഇത് ഉപകാരപ്പെടും.',
 cap_en='It is mandatory to issue an appointment letter to every employee, whether in a shop or office. Send this to your brother in the Gulf who might need this info.',
 cap_mg='Kadayilo officilo joli cheyyuna ella jeevanakkarkkum appointment letter nalkanam. Gulf-ilulla ningalude sahodaranu ithu ayachu kodukkoo.')
