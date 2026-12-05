# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pyd024', 'ten_staff', 'A', 'office', '10 പേരിൽ കൂടുതൽ ഉള്ളവർക്ക്\nESIC വേണമെന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, സ്ഥാപനത്തിൽ 10 ആളുകൾ ആയല്ലോ, ESIC നിയമം ബാധകമാണോ?'), ('V', 'V', 'നേഹ, ശമ്പള പരിധി അനുസരിച്ച് ESIC പരിരക്ഷ നൽകേണ്ടി വരും.'), ('A', 'A', 'പ്രതിമാസം 21000 വരെയുള്ള ജീവനക്കാർക്ക് ഇത് ബാധകമാണ്.'), ('V', 'wide', 'ജീവനക്കാരുടെ സുരക്ഷയ്ക്ക് കൃത്യമായി അടയ്ക്കുക.')],
 'ESIC നിയമം\nകൃത്യമായി പാലിക്കൂ', topics.CTAS['pay'][0], theme='faq',
 cap_ml='സ്ഥാപനത്തിൽ പത്തിൽ കൂടുതൽ ജീവനക്കാരുണ്ടെങ്കിൽ ESIC പരിഗണിക്കേണ്ടതുണ്ട്. പ്രതിമാസം 21000 വരെ വേതനമുള്ളവർക്കാണ് ഇത് ബാധകമാകുന്നത്. സ്ഥാപനത്തിന്റെ പേറോൾ നിയമങ്ങൾ കൃത്യമായി പാലിക്കുന്നുണ്ടോ?',
 cap_en='If you have 10 or more employees, ESIC rules may apply based on wage limits. Employees earning up to 21000 per month are covered. Are your payroll compliances up to date?',
 cap_mg='Sthapanathil pathil kooduthal jeevanakkarundengil ESIC pariganikkendathund. Prathimaasam 21000 vare vethanamullavarkkanu ith baadhakamaagunath. Ningalute payroll compliances krithyamaano?')

duo('pyd025', 'twenty_staff', 'A', 'home', '20 ജീവനക്കാരായി\nEPF എപ്പോൾ വരും?', [('A', 'wide', 'അരുണേ, സ്ഥാപനത്തിൽ ജീവനക്കാർ 20 ആയി. EPF എടുക്കേണ്ട സമയമായോ?'), ('V', 'V', 'സ്നേഹേ, 25000 വരെ ശമ്പളമുള്ളവർക്ക് EPF ബാധകമാണ്.'), ('A', 'A', '2026 സെപ്റ്റംബർ 17 മുതലാണ് ഈ പുതിയ പരിധി വന്നത്.'), ('V', 'wide', 'കൃത്യമായി രജിസ്റ്റർ ചെയ്ത് നിയമങ്ങൾ പാലിക്കുക.')],
 'EPF നിയമങ്ങൾ\nശരിയായി മനസ്സിലാക്കൂ', topics.CTAS['pay'][1], theme='crm',
 cap_ml='സ്ഥാപനത്തിൽ ജീവനക്കാരുടെ എണ്ണം ഇരുപത് ആകുമ്പോൾ EPF പരിഗണിക്കേണ്ടതുണ്ട്. ശമ്പള പരിധി 25000 ആയി പുതുക്കിയിട്ടുണ്ട്. നിങ്ങളുടെ കമ്പനിയിലെ EPF കാര്യങ്ങൾ ശരിയാണോ?',
 cap_en='When employee headcount reaches 20, EPF rules come into play. The salary wage ceiling has been updated to 25000. Is your business fully compliant with EPF rules?',
 cap_mg='Sthapanathil jeevanakkarete ennam irupathu aagumbol EPF pariganikkendathund. Shambala paridhi 25000 aayi puthukkiyittund. Ningalude business EPF compliant aano?')

duo('pyd026', 'salary_split', 'B', 'metro', 'ശമ്പളത്തിൽ അലവൻസ്\n50 ശതമാനത്തിൽ കൂടിയാൽ?', [('A', 'wide', 'കിരണേ, ശമ്പളത്തിൽ ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടിയാൽ എന്താണ് കുഴപ്പം?'), ('V', 'V', 'അഞ്ജലീ, അലവൻസ് 50 ശതമാനത്തിൽ കൂടിയാൽ തിരികെ ചേർക്കും.'), ('A', 'A', 'പുതിയ ലേബർ കോഡ് അനുസരിച്ച് വേതനത്തിൽ കൂട്ടപ്പെടും.'), ('V', 'wide', 'ശമ്പള ഘടന നിയമപരമായി ക്രമീകരിക്കുക.')],
 'ശമ്പള ഘടന\nകൃത്യമായി തിരിക്കൂ', topics.CTAS['pay'][1], theme='new',
 cap_ml='പുതിയ ലേബർ കോഡ് അനുസരിച്ച് ശമ്പളത്തിലെ അലവൻസ് അമ്പത് ശതമാനത്തിൽ കൂതലായാൽ വേതനത്തിലേക്ക് തിരിച്ച കൂട്ടപ്പെടും. ഇതോടെ പി എഫ് ശരിയായി കണക്കാക്കേണ്ടി വരും. നിങ്ങളുടെ ശമ്പള ഘടന മാറ്റേണ്ടതുണ്ടോ?',
 cap_en='Under the Labour Codes, allowances exceeding 50 percent of total pay are added back to wages. This directly impacts wage calculations for compliances. Have you restructured your salary slips?',
 cap_mg='Pudhiya Labour Code anusarichu allowance 50 percentil koodiyaal vethanathilekku thirike koottapatum. Ithu PF gananaye baadhikkum. Ningalude salary structure maattendathundo?')

duo('pyd027', 'new_hires_incentive', 'A', 'rooftop', 'പുതിയ ആളുകളെ എടുത്താൽ\nPM-VBRY പദ്ധതി അറിയാമോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ ആളുകളെ എടുക്കുമ്പോൾ കമ്പനിക്ക് എന്തെങ്കിലും ആനുകൂല്യമുണ്ടോ?'), ('V', 'V', 'ആര്യേ, EPFO രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് PM-VBRY പദ്ധതി ലഭിക്കാം.'), ('A', 'A', 'ഒരു ജീവനക്കാരന് പ്രതിമാസം 3000 വരെ രണ്ടു വർഷത്തേക്ക്.'), ('V', 'wide', 'ചുരുങ്ങിയത് 6 മാസം തുടർച്ചയായി ജോലി ചെയ്യണം.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nആനുകൂല്യം നേടൂ', topics.CTAS['pay'][1], theme='new',
 cap_ml='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ PM-VBRY പദ്ധതി വഴി തൊഴിൽദാതാക്കൾക്ക് സഹായം ലഭിക്കാൻ അവസരമുണ്ട്. ചുരുങ്ങിയത് ആറു മാസം തുടർച്ചയായി ജോലി ചെയ്യണം എന്ന നിബന്ധനയുണ്ട്. ഇതിന്റെ വ്യവസ്ഥകൾ പരിശോധിച്ച് നോക്കൂ?',
 cap_en='Employers hiring new staff can check eligibility under the PM-VBRY scheme for up to two years per employee. Retention for at least 6 months is required. Are you making use of government schemes?',
 cap_mg='Pudhiya jeevanakkaare edukkuumbol PM-VBRY padhathi vazhi sahaayam labhikkaan avasaramaano. Minimum 6 maasam thodarchaayi joli cheyyanam. Ningal eescheme baadhakamaano enn nokkiyo?')

duo('pyd028', 'first_hire', 'B', 'library', 'ദിവസക്കൂലി 176 വരെ\nജീവനക്കാരന്റെ ESIC വിഹിതമോ?', [('A', 'wide', 'അനൂപേ, ശരാശരി ദിവസക്കൂലി 176 ഉള്ള ആളുടെ ESIC വിഹിതം പിടിക്കണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, കുറഞ്ഞ വേതനമുള്ളവർ ജീവനക്കാരന്റെ വിഹിതം നൽകേണ്ടതില്ല.'), ('A', 'A', 'എന്നാൽ ഉടമയുടെ 3.25 ശതമാനം വിഹിതം അടയ്ക്കണം.'), ('V', 'wide', 'ജീവനക്കാരെ കൃത്യമായി സംരക്ഷിക്കുക.')],
 'ജീവനക്കാരന്റെ വിഹിതം\nകൃത്യമായി അറിയുക', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ശരാശരി ദിവസക്കൂലി 176 തുക വരെയുള്ള ജീവനക്കാർ അവരുടെ ESIC വിഹിതം നൽകേണ്ടതില്ല. എന്നാൽ തൊഴിൽദാതാവിന്റെ വിഹിതം കൃത്യമായി നൽകേണ്ടതുണ്ട്. നിങ്ങളുടെ സ്ഥാപനത്തിലെ ESIC കണക്കുകൾ കൃത്യമാണോ?',
 cap_en='Employees with an average daily wage up to 176 pay no employee share for ESIC. However, the employer must still pay its 3.25 percent contribution. Do you calculate employee deductions accurately?',
 cap_mg='Sharaashari divasakooli 176 vareyulla jeevanakkar ESIC share nalkendathilla. Ennaal employer share nalkanam. Ningalude ESIC kanakkukal krithyamaano?')

duo('pyd029', 'ten_staff', 'B', 'classroom', 'ESIC തുക എന്ന്\nഅടയ്ക്കണം?', [('A', 'wide', 'ആദർശേ, ഓരോ മാസത്തെയും ESIC വിഹിതം എപ്പോഴാണ് അടയ്ക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, മാസം കഴിഞ്ഞ് 15 ദിവസത്തിനുള്ളിൽ അടയ്ക്കണം.'), ('A', 'A', 'ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച് എന്നിങ്ങനെയാണ് കാലയളവ്.'), ('V', 'wide', 'കൃത്യസമയത്ത് അടച്ച് പിഴ ഒഴിവാക്കുക.')],
 'സമയബന്ധിതമായി\nവിഹിതം അടയ്ക്കൂ', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ഓരോ കലണ്ടർ മാസവും കഴിഞ്ഞ് 15 ദിവസത്തിനുള്ളിൽ ESIC വിഹിതം അടയ്ക്കേണ്ടതുണ്ട്. ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച് എന്നിങ്ങനെയാണ് അടവു കാലയളവുകൾ. അടവുകൾ കൃത്യസമയത്ത് നടത്താറുണ്ടോ?',
 cap_en='ESIC contributions must be deposited within 15 days of the end of each calendar month. The contribution periods run from Apr-Sep and Oct-Mar. Are your statutory deposits made on time?',
 cap_mg='Ooro maasavum kazhinj 15 divasathinullil ESIC vihitham adaykkanam. April-September, October-March enngineyaanu kaalayalavukal. Ningalude adayukal krithya samayath nadathaarundo?')

duo('pyt030', 'salary_split', 'B', 'gym', '3 കാര്യം:\nപേറോൾ തുടങ്ങുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, പേറോൾ ക്രമീകരിക്കുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'റിയാ, ലേബർ കോഡ് അനുസരിച്ച് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('A', 'A', 'ജീവനക്കാരുടെ എണ്ണത്തിനനുസരിച്ച് ESIC, EPF നോക്കണം.'), ('V', 'wide', 'ശമ്പള ഘടന കൃത്യമായി രേഖപ്പെടുത്തണം.')],
 'പേറോൾ നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കൂ', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ബിസിനസ്സിൽ ആളുകളെ നിയമിക്കുമ്പോൾ പേറോൾ കൃത്യമാക്കേണ്ടതുണ്ട്. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകലും പുതിയ ലേബർ കോഡുകൾ പാലിക്കലും പ്രധാനമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിലെ പേറോൾ കാര്യക്ഷമമാണോ?',
 cap_en='Setting up payroll requires key steps like mandatory appointment letters and calculating EPF and ESIC properly. Aligning with the Labour Codes avoids non-compliance. Have you streamlined your company payroll?',
 cap_mg='Business-il aalukale niyamikkuumbol payroll krithyamaakanam. Appointment letter nalkalum Labour Codes paalikkalum pradhaanamaanu. Ningalude payroll kariyakshemamaano?')
