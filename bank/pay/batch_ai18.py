# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd093', 'ten_staff', 'B', 'library', 'പത്ത് സ്റ്റാഫായാൽ ഇഎസ്ഐ വേണം.', [('A', 'wide', 'അനൂപേ, സ്ഥാപനത്തിൽ പത്ത് ജീവനക്കാരായി കഴിഞ്ഞാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇഎസ്ഐ രജിസ്ട്രേഷൻ നിർബന്ധമാണോ?'), ('A', 'A', 'പത്ത് പേരിൽ കൂടുതൽ സ്റ്റാഫുകൾ ഉള്ള സ്ഥാപനങ്ങൾക്ക് ഇത് ബാധകമാണ്.'), ('V', 'wide', 'കൃത്യസമയത്ത് തുക അടയ്ക്കാൻ ശ്രദ്ധിക്കുക.')],
 'നിയമങ്ങൾ അറിയുക\nപിഴ ഒഴിവാക്കാം', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്ത് ജീവനക്കാരിൽ കൂടുതലുള്ള സ്ഥാപനങ്ങളിലെ ഇഎസ്ഐ നിയമങ്ങൾ എന്തൊക്കെയാണ്? ഈ വീഡിയോ കണ്ടു നോക്കൂ.',
 cap_en='Know the rules for ESIC registration when your staff count reaches ten employees.',
 cap_mg='Pathu staff ayal ESIC venam. Ee rules manassilakkuka.')

duo('pyd094', 'twenty_staff', 'B', 'rooftop', 'ഇരുപത് സ്റ്റാഫായാൽ പിഎഫ് നിയമം.', [('A', 'wide', 'ശ്യാമേ, വളരുന്ന ബിസിനസ്സുകളിൽ ജീവനക്കാരുടെ എണ്ണം ഇരുപതായാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, പ്രൊവിഡന്റ് ഫണ്ട് എപ്പോൾ മുതൽ ബാധകമാകും?'), ('A', 'A', 'ഇരുപതോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ളിടത്ത് പിഎഫ് നിർബന്ധമാണ്.'), ('V', 'wide', 'ശമ്പള പരിധി കൂടി ശ്രദ്ധിച്ചു വേണം കണക്കുകൾ ചെയ്യാൻ.')],
 'കൃത്യമായ കണക്കുകൾ\nശരിയായ വളർച്ച', topics.CTAS['pay'][1], theme='new',
 cap_ml='ഇരുപത് ജീവനക്കാരായാൽ പിഎഫ് നിയമങ്ങൾ എങ്ങനെ ബാധകമാകുന്നു എന്ന് മനസ്സിലാക്കാം.',
 cap_en='Understand how provident fund rules apply when your team reaches twenty staff members.',
 cap_mg='Irupathu staff ayal PF niyamangal engane badhakamakunnu ennariyuka.')

duo('pyd095', 'salary_split', 'B', 'hospital', 'ശമ്പള ഘടന എങ്ങനെ ശരിയാക്കാം?', [('A', 'wide', 'ജോസഫേ, അടിസ്ഥാന ശമ്പളവും അലവൻസുകളും എങ്ങനെ നിശ്ചയിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, പലരും വരുത്തുന്ന ഒരു പ്രധാന തെറ്റ് എന്താണ്?'), ('A', 'A', 'അലവൻസുകൾ ഒരു പരിധിയിൽ കൂടിയാൽ അത് വേതനത്തോടൊപ്പം കൂട്ടേണ്ടി വരും.'), ('V', 'wide', 'ശമ്പളം നൽകും മുൻപ് ഈ കണക്കുകൾ പരിശോധിക്കുക.')],
 'ശരിയായ ഘടന\nസുരക്ഷിത ശമ്പളം', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ജീവനക്കാരുടെ ശമ്പളം ക്രമീകരിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='How to structure employee salaries correctly with basic pay and allowances.',
 cap_mg='Salary structure engane sariyakkam? Ee karyangal sradhikkuka.')

duo('pyd097', 'ten_staff', 'B', 'gym', 'ഇഎസ്ഐ തുക അടയ്ക്കേണ്ടത് എപ്പോൾ?', [('A', 'wide', 'ജസ്റ്റിനേ, മാസാവസാനം ഇഎസ്ഐ കണക്കാക്കിയാൽ പണം എപ്പോഴാണ് അടയ്ക്കേണ്ടത്?'), ('V', 'V', 'റിയാ, തീയതി തെറ്റിയാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'മാസം കഴിഞ്ഞു വരുന്ന നിശ്ചിത ദിവസത്തിനകം തുക അടച്ചു തീർക്കണം.'), ('V', 'wide', 'സമയബന്ധിതമായി അടയ്ക്കുന്നത് പിഴ ഒഴിവാക്കാൻ സഹായിക്കും.')],
 'സമയബന്ധിതമായി അടയ്ക്കുക\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ഇഎസ്ഐ തുക കൃത്യസമയത്ത് അടയ്ക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ?',
 cap_en='When should you deposit the ESIC contribution amount every month?',
 cap_mg='ESIC thuka adakkendathu eppol? ee karyam sradhikkuka.')

duo('pyd098', 'twenty_staff', 'A', 'home', 'വേതന രജിസ്റ്റർ സൂക്ഷിക്കേണ്ടത്\nഎങ്ങനെയെന്ന്.', [('A', 'wide', 'അരുണേ, സ്ഥാപനത്തിൽ ജീവനക്കാരുടെ വിവരങ്ങൾ എങ്ങനെ രേഖപ്പെടുത്തണം?'), ('V', 'V', 'സ്നേഹേ, വേതന രജിസ്ട്രാറിൽ എന്തൊക്കെ വിവരങ്ങൾ ഉണ്ടായിരിക്കണം?'), ('A', 'A', 'ഓരോ തൊഴിലാളിയുടെയും ജോലി വിവരങ്ങളും ശമ്പളവും വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'പരിശോധന വരുമ്പോൾ ഈ രേഖകൾ വളരെ പ്രധാനമാണ്.')],
 'കൃത്യമായ രജിസ്റ്റർ\nനിയമപരമായ സുരക്ഷ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ജീവനക്കാരുടെ വേതന രജിസ്റ്റർ എങ്ങനെ പരിപാലിക്കണം എന്നതിനെക്കുറിച്ചുള്ള വിവരങ്ങൾ.',
 cap_en='How to maintain employee wage registers properly for your business.',
 cap_mg='Wage register sookshikkendathu engane? Ee vivarangal ariyu.')

toon('pyx16', 'salary_split', 'B', {'A': 'ലിജോ', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'ശമ്പളത്തിൽ അലവൻസ്\nകൂടുതൽ കൊടുത്താൽ\nESI ലാഭിക്കാമോ?', [('C', 'അമ്മൂമ്മേ, ശമ്പളത്തിന്റെ പകുതിയിലധികം അലവൻസ് ആയി കൊടുത്താൽ ESI തുക കുറയ്ക്കാൻ പറ്റുമോ?'), ('B', 'അതൊന്നും ഇനി നടപ്പില്ല അനു, അലവൻസ് പകുതിയിൽ കൂടിയാൽ അത് ശമ്പളത്തിന്റെ കൂടെ കൂട്ടും.'), ('A', 'അപ്പോൾ പഴയ ലേബർ കോഡുകൾ മാറിയോ അമ്മൂമ്മേ?'), ('B', 'അതെ, 2025 നവംബർ മുതൽ പുതിയ ലേബർ കോഡുകൾ പ്രകാരം ശമ്പള ഘടനയിൽ മാറ്റം വന്നു.')],
 {'title': 'ശമ്പള ഘടന (Labour Code)', 'rows': [('അലവൻസ് പരിധി', 'ആകെ ശമ്പളത്തിന്റെ 50%'), ('പരിധി കഴിഞ്ഞാൽ', 'ശമ്പളത്തിന്റെ ഭാഗമായി കൂട്ടും'), ('ബാധകം', 'ESI, EPF കണക്കാക്കാൻ')], 'total': ('പുതിയ നിയമം', '2025 നവംബർ 21 മുതൽ')},
 ['ശമ്പളത്തിന്റെ 50 ശതമാനത്തിൽ കൂടുതൽ അലവൻസ് നൽകിയാൽ അത് വേതനമായി കണക്കാക്കും.', 'പുതിയ ലേബർ കോഡുകൾ പ്രകാരം ശമ്പള ഘടന കൃത്യമായിരിക്കണം.'],
 'അലവൻസ് കൂട്ടി ശമ്പളം\nകുറയ്ക്കാൻ നോക്കേണ്ട. പുതിയ\nലേബർ കോഡുകൾ ശ്രദ്ധിക്കുക.', topics.CTAS['pay'][1], mentor='B', series='ലിജോയുടെ ബേക്കറി', ep=16, next='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ കിട്ടുന്ന ആനുകൂല്യം.', scene='shop', theme='new',
 cap_ml='ലിജോയുടെ ബേക്കറി, എപ്പിസോഡ് 16: പുതിയ ലേബർ കോഡുകൾ വന്നതോടെ ശമ്പളം നിശ്ചയിക്കുന്ന രീതിയിൽ മാറ്റം വന്നിട്ടുണ്ട്. അലവൻസുകൾ വഴി ESI തുക കുറയ്ക്കാൻ ഇനി സാധിക്കില്ല. നിങ്ങളുടെ സ്ഥാപനത്തിലെ ശമ്പള രീതി എങ്ങനെയാണ്? അടുത്ത എപ്പിസോഡിനായി ഫോളോ ചെയ്യൂ!',
 cap_en="Lijo's Bakery, episode 16: With the new Labour Codes, the way salaries are structured has changed. You can no longer reduce ESI contributions through allowances. How is the salary structure in your establishment? Follow for the next episode!",
 cap_mg='Lijoyude Bakery, episode 16: Puthiya Labour Codes vannathode salary nishchayikkunna reethiyil mattam vannittundu. Allowances vazhi ESI thuka kuraykkan ini sadhikkilla. Ningalude sthapanathile salary reethi enganeya? Adutha episodinayi follow cheyyu!')

