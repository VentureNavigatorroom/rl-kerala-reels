# hire batch 03 (3 Dec): 6 3D reels. Facts only from topics.FACTS_HIRE. Curriculum: glossary explainers (Labour Codes, probation,
# EPF / ESIC), then second reels from new situations: 1 role (pay band in the post), 6 no discrimination (equal pay), 3 appointment letter (part-time).
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CH, CI = topics.CTA_HIRING, topics.CTA_INTERVIEW

# explainer: What are the Labour Codes?
duo('hxd011', 'shop_staff', 'A', 'office', 'ലേബർ കോഡ് വന്നു.\nനാല് സ്റ്റാഫുള്ള\nഎനിക്കെന്ത്?', [
 ('V', 'V', 'ഷെറിനേ, പത്രത്തിൽ ലേബർ കോഡുകൾ എന്ന് കണ്ടു. നാല് സ്റ്റാഫുള്ള എനിക്ക് അതിലെന്താ?'),
 ('A', 'A', 'ദീപകേ, 2025 നവംബർ 21 മുതൽ നിലവിൽ വന്ന നാല് പുതിയ ദേശീയ തൊഴിൽ നിയമങ്ങളാണ് ലേബർ കോഡുകൾ.'),
 ('V', 'V', 'ചെറിയ കടയ്ക്ക് ഓർക്കേണ്ടത്?'),
 ('A', 'A', 'മൂന്ന്: ഓരോ സ്റ്റാഫിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ഒരേ ജോലിക്ക് ഒരേ ശമ്പളം, അലവൻസ് പകുതി കടന്നാൽ വേജസിൽ കൂട്ടും.'),
 ('V', 'wide', 'നിയമം പുതിയത്, എന്റെ ശീലം പഴയത്.'),
 ('A', 'wide', 'ദീപകേ, ശീലം മാറ്റാൻ ഇതാ സമയം.')],
 'നിയമം പുതിയത്,\nശീലവും മാറട്ടെ', CH, names=('ഷെറിൻ', 'ദീപക്'), theme='faq',
 cap_ml='ലേബർ കോഡുകൾ എന്നാൽ 2025 നവംബർ 21 മുതൽ നിലവിൽ വന്ന നാല് പുതിയ ദേശീയ തൊഴിൽ നിയമങ്ങൾ. ചെറിയ ബിസിനസും ഓർക്കേണ്ടത്: ഓരോ സ്റ്റാഫിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ഒരേ ജോലിക്ക് ഒരേ ശമ്പളം, അലവൻസ് പകുതി കടന്നാൽ വേജസിൽ കൂട്ടും. നിങ്ങൾ ഇതിൽ ഏതൊക്കെ ചെയ്തു?',
 cap_en='The Labour Codes are the four new national labour laws in force from 21 November 2025. Even a small business should remember three things: an appointment letter for every employee, equal pay for the same work, and allowances above half of pay are added back to wages. Which of these have you done?',
 cap_mg='Labour Codes ennaal 2025 November 21 muthal nilavil vanna naalu puthiya deshiya thozhil niyamangal. Cheriya business-um orkkendathu: oro staff-inum appointment letter, ore jolikku ore shambalam, allowance pakuthi kadannaal wages-il koottum. Ningal ithil ethokke cheythu?')

# explainer: What is probation?
duo('hxd012', 'first_employee', 'B', 'library', '"പ്രൊബേഷൻ ആണ്,\nഎപ്പോ വേണേലും\nപറഞ്ഞുവിടാം"', [
 ('V', 'V', 'അനഘേ, പ്രൊബേഷൻ ആണ്, എപ്പോൾ വേണേലും പറഞ്ഞുവിടാം എന്ന് പുതിയ ആളോട് പറഞ്ഞു. അതല്ലേ പ്രൊബേഷൻ?'),
 ('A', 'A', 'ഗോകുലേ, പ്രൊബേഷൻ എന്നാൽ ജോലിയുടെ ആദ്യ ട്രയൽ മാസങ്ങൾ. പേടിപ്പിക്കാനല്ല, രണ്ടുപേർക്കും പരസ്പരം നോക്കാനുള്ള സമയം.'),
 ('V', 'V', 'അപ്പോൾ ഞാൻ എന്ത് പറയണം?'),
 ('A', 'A', 'എത്ര മാസം, എന്തൊക്കെ നോക്കും, ആര് റിവ്യൂ ചെയ്യും: അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എഴുതി ആദ്യ ദിവസം പറയണം.'),
 ('V', 'wide', 'ചോദ്യപേപ്പർ ആദ്യമേ കൊടുത്താൽ ആളും നന്നായി ശ്രമിക്കും.'),
 ('A', 'wide', 'ഗോകുലേ, പ്രൊബേഷൻ ഭീഷണിയല്ല, ടെസ്റ്റാണ്.')],
 'ഭീഷണിയല്ല,\nടെസ്റ്റാണ്', CH, names=('അനഘ', 'ഗോകുൽ'), theme='faq',
 cap_ml='പ്രൊബേഷൻ എന്നാൽ ജോലിയുടെ ആദ്യ ട്രയൽ മാസങ്ങൾ: ആളെയും ജോലിയെയും രണ്ടുപേർക്കും നോക്കാനുള്ള സമയം. എത്ര മാസം, എന്ത് നോക്കും, ആര് റിവ്യൂ ചെയ്യും എന്ന് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എഴുതി ആദ്യ ദിവസം പറയൂ. നിങ്ങളുടെ പ്രൊബേഷൻ എത്ര മാസം?',
 cap_en='Probation is the first trial months of a job: time for both sides to check the fit. Write how long it is, what you will look at and who reviews it in the appointment letter, and say it on day one. How long is your probation?',
 cap_mg='Probation ennaal joliyude aadya trial maasangal: aaleyum joliyeyum randuperkkum nokkaanulla samayam. Ethra maasam, enthu nokkum, aaru review cheyyum ennu appointment letter-il ezhuthi aadya divasam parayu. Ningalude probation ethra maasam?')

# explainer: What are EPF and ESIC?
duo('hxd013', 'shop_staff', 'A', 'rooftop', 'പിഎഫ് എന്നാൽ\nശമ്പളം\nവെട്ടലാണോ?', [
 ('V', 'V', 'ആരതീ, ഇപിഎഫ്, ഇഎസ്ഐസി എന്നൊക്കെ അക്കൗണ്ടന്റ് പറയുന്നു. സ്റ്റാഫിന്റെ ശമ്പളം വെട്ടാനുള്ള വഴിയാണോ?'),
 ('A', 'A', 'അർജുനേ, ഇപിഎഫ് എന്നാൽ ജോലിക്കാരുടെ പ്രൊവിഡന്റ് ഫണ്ട് സമ്പാദ്യം. ഇഎസ്ഐസി എന്നാൽ എംപ്ലോയീസ് സ്റ്റേറ്റ് ഇൻഷുറൻസ്, ആരോഗ്യ ഇൻഷുറൻസ്.'),
 ('V', 'V', 'എനിക്ക് എപ്പോൾ മുതൽ?'),
 ('A', 'A', 'സ്റ്റാഫ് പത്ത് ആയാൽ ഇഎസ്ഐസി, ഇരുപത് ആയാൽ ഇപിഎഫ്. എണ്ണം അടുക്കുമ്പോൾ തന്നെ ശമ്പളക്കണക്കിൽ കൂട്ടണം.'),
 ('V', 'wide', 'അപ്പോൾ വെട്ടലല്ല, സ്റ്റാഫിനുള്ള സുരക്ഷ.'),
 ('A', 'wide', 'അർജുനേ, എണ്ണം നോക്കി ഒരുങ്ങൂ.')],
 'വെട്ടലല്ല,\nസുരക്ഷ', CH, names=('ആരതി', 'അർജുൻ'), theme='faq',
 cap_ml='ഇപിഎഫ് എന്നാൽ ജോലിക്കാരുടെ പ്രൊവിഡന്റ് ഫണ്ട്; ഇഎസ്ഐസി എന്നാൽ എംപ്ലോയീസ് സ്റ്റേറ്റ് ഇൻഷുറൻസ്, ജീവനക്കാരുടെ ആരോഗ്യ ഇൻഷുറൻസ്. പത്ത് സ്റ്റാഫ് ആയാൽ ഇഎസ്ഐസി, ഇരുപത് ആയാൽ ഇപിഎഫ്. നിങ്ങളുടെ ടീം ഏത് എണ്ണത്തിനടുത്താണ്?',
 cap_en="EPF is the employees' provident fund; ESIC is Employees' State Insurance, health insurance for staff. ESIC applies at 10 employees and EPF at 20. Which number is your team close to?",
 cap_mg='EPF ennaal jolikkaarude Provident Fund; ESIC ennaal Employees State Insurance, jeevanakkaarude aarogya insurance. Pathu staff aayaal ESIC, irupathu aayaal EPF. Ningalude team ethu ennathinaduthaanu?')

# 1 role first: the pay band belongs in the post
duo('hxd014', 'hiring_mistake', 'B', 'classroom', 'മൂന്ന് റൗണ്ട് കഴിഞ്ഞ്\n"ഇത്ര ശമ്പളം\nപോരാ"', [
 ('V', 'V', 'ഫാത്തിമേ, മൂന്ന് റൗണ്ട് ഇന്റർവ്യൂ കഴിഞ്ഞ് ഓഫർ കാണിച്ചപ്പോൾ ആൾ പറഞ്ഞു: ഇത്ര പോരാ.'),
 ('A', 'A', 'ആദിലേ, ജോബ് പോസ്റ്റിൽ ശമ്പള റേഞ്ച് എഴുതിയിരുന്നോ?'),
 ('V', 'V', 'ഇല്ല. ആദ്യം പറഞ്ഞാൽ ആരും വരില്ല എന്ന് പേടിച്ചു.'),
 ('A', 'A', 'റോൾ എഴുതുമ്പോൾ ജോലി, കഴിവ്, സമയം, സ്ഥലം, ആർക്ക് റിപ്പോർട്ട്, ശമ്പള റേഞ്ച് എല്ലാം വേണം. ചേരാത്തവർ ആദ്യമേ മാറും.'),
 ('V', 'wide', 'മൂന്ന് റൗണ്ടിന്റെ സമയം വെറുതെ പോയി.'),
 ('A', 'wide', 'ആദിലേ, റേഞ്ച് പറയൂ, സമയം ലാഭിക്കൂ.')],
 'റേഞ്ച് പറയൂ,\nസമയം ലാഭിക്കൂ', CI, names=('ഫാത്തിമ', 'ആദിൽ'), theme='faq',
 cap_ml='ജോബ് പോസ്റ്റിൽ ജോലി, കഴിവ്, സമയം, സ്ഥലം, റിപ്പോർട്ടിംഗ്, ശമ്പള റേഞ്ച് എല്ലാം എഴുതൂ. റേഞ്ച് മറച്ചാൽ അവസാന റൗണ്ടിലാകും തർക്കം. നിങ്ങളുടെ ജോബ് പോസ്റ്റിൽ ശമ്പള റേഞ്ച് ഉണ്ടോ?',
 cap_en='Write the tasks, skills, hours, place, reporting line and pay band in the job post. Hide the band and the mismatch shows up in the final round. Does your job post show a pay band?',
 cap_mg='Job post-il joli, kazhivu, samayam, sthalam, reporting, shambala range ellaam ezhuthu. Range marachaal avasaana round-ilaakum tharkkam. Ningalude job post-il shambala range undo?')

# 6 no discrimination: same pay for the same work
duo('hxd015', 'shop_staff', 'A', 'gym', 'ഒരേ കൗണ്ടർ,\nഒരേ ജോലി.\nശമ്പളം രണ്ട്', [
 ('V', 'V', 'ഷബ്നേ, ബില്ലിംഗിലെ വനിതാ സ്റ്റാഫിന് കുറച്ച് കൊടുത്താൽ മതി എന്ന് അച്ഛൻ. നാട്ടിലെ രീതി അതാണത്രേ.'),
 ('A', 'A', 'ജോബീ, കോഡ് ഓൺ വേജസ് അത് വിലക്കുന്നുണ്ട്.'),
 ('V', 'V', 'കോഡ് ഓൺ വേജസ്? അതെന്താ?'),
 ('A', 'A', 'ശമ്പളത്തെ കുറിച്ചുള്ള ലേബർ കോഡ്. ഒരേ ജോലിക്ക് ലിംഗം നോക്കി ശമ്പളം മാറ്റരുത്; ആളെ എടുക്കുമ്പോഴും ലിംഗം നോക്കരുത്.'),
 ('V', 'wide', 'അപ്പോൾ ജോലി നോക്കി ശമ്പളം, ആളെ നോക്കിയല്ല.'),
 ('A', 'wide', 'ജോബീ, അതാണ് ന്യായവും നിയമവും.')],
 'ജോലി നോക്കി\nശമ്പളം', CH, names=('ഷബ്ന', 'ജോബി'), theme='faq',
 cap_ml='കോഡ് ഓൺ വേജസ് (ശമ്പളത്തെ കുറിച്ചുള്ള ലേബർ കോഡ്) പ്രകാരം ഒരേ ജോലിക്ക് ലിംഗം നോക്കി ശമ്പളത്തിൽ വ്യത്യാസം പാടില്ല; റിക്രൂട്ട്മെന്റിലും ലിംഗവിവേചനം പാടില്ല. "നാട്ടിലെ രീതി" നിയമമല്ല. നിങ്ങളുടെ ടീമിൽ ഒരേ ജോലിക്ക് ഒരേ ശമ്പളമാണോ?',
 cap_en='Under the Code on Wages (the Labour Code on pay), you cannot pay differently by gender for the same work, or discriminate by gender when recruiting. "Local custom" is not the law. Is it same pay for same work in your team?',
 cap_mg='Code on Wages (shambalathe kurichulla Labour Code) prakaaram ore jolikku lingam nokki shambalathil vyathyaasam paadilla; recruitment-ilum lingavivechanam paadilla. "Naattile reethi" niyamamalla. Ningalude team-il ore jolikku ore shambalamaano?')

# 3 appointment letter: part-time staff too
duo('hxd016', 'shop_staff', 'B', 'home', '"പാർട്ട് ടൈം\nഅല്ലേ, ലെറ്റർ\nഒന്നും വേണ്ട"', [
 ('V', 'V', 'ആൻസീ, ബേക്കറിയിൽ വൈകിട്ട് നാല് മണിക്കൂർ വരുന്ന പയ്യന് ലെറ്റർ വേണ്ടല്ലോ. പാർട്ട് ടൈം അല്ലേ.'),
 ('A', 'A', 'ലിജോ, ലേബർ കോഡ് പ്രകാരം ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം. മണിക്കൂർ കുറഞ്ഞാലും ജീവനക്കാരൻ തന്നെ.'),
 ('V', 'V', 'ഇത്ര ചെറിയ ജോലിക്ക് എന്ത് എഴുതാൻ?'),
 ('A', 'A', 'ഏത് ദിവസം, ഏത് സമയം, എന്ത് ജോലി, ശമ്പളം, നോട്ടീസ്. ഒരു പേജ് മതി.'),
 ('V', 'wide', 'പിന്നെ "അന്ന് അങ്ങനെ പറഞ്ഞില്ലേ" എന്ന തർക്കവും ഇല്ല.'),
 ('A', 'wide', 'ലിജോ, സമയം കുറവ്, ലെറ്റർ ഉറപ്പ്.')],
 'സമയം കുറവ്,\nലെറ്റർ ഉറപ്പ്', CH, names=('ആൻസി', 'ലിജോ'), theme='faq',
 cap_ml='പാർട്ട് ടൈം സ്റ്റാഫിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കൂ: ദിവസങ്ങൾ, സമയം, ജോലി, ശമ്പളം, നോട്ടീസ്. ലേബർ കോഡുകൾ പ്രകാരം ഓരോ ജീവനക്കാരനും ലെറ്റർ വേണം. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ പാർട്ട് ടൈം സ്റ്റാഫിന് ലെറ്റർ ഉണ്ടോ?',
 cap_en='Give part-time staff an appointment letter too: days, hours, tasks, pay and notice. Under the Labour Codes every employee needs one. General information, not legal advice. Do your part-timers have a letter?',
 cap_mg='Part time staff-inum appointment letter kodukku: divasangal, samayam, joli, shambalam, notice. Labour Codes prakaaram oro jeevanakkaaranum letter venam. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude part time staff-inu letter undo?')
