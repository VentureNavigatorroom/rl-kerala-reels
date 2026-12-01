# hire batch 02 (1 Dec, 08:17 slot): 8 3D reels. Facts only from topics.FACTS_HIRE. Curriculum: glossary explainers (appointment letter,
# fixed-term), 7 where to find people, 8 probation + onboarding, 9 50% rule, 10 thresholds 10/20, 11 freelancer vs employee, 12 mistakes.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CH, CI = topics.CTA_HIRING, topics.CTA_INTERVIEW

# explainer: What is an appointment letter?
duo('hxd003', 'shop_staff', 'A', 'library', 'മൂന്ന് വർഷം\nജോലി ചെയ്തു.\nഒരു കടലാസ് പോലും ഇല്ല', [
 ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോയിന്റ്മെന്റ് ലെറ്റർ എന്ന് ഓഡിറ്റർ പറഞ്ഞു. അതെന്താ സാധനം?'),
 ('A', 'A', 'അനൂപേ, ജോലിക്ക് എടുക്കുമ്പോൾ കൊടുക്കുന്ന എഴുത്ത്: റോൾ, ശമ്പളം, ജോലി സമയം, പ്രൊബേഷൻ, നോട്ടീസ് പീരിയഡ്.'),
 ('V', 'V', 'ചെറിയ കടയ്ക്കും വേണോ?'),
 ('A', 'A', 'പുതിയ ലേബർ കോഡുകൾ പ്രകാരം എല്ലാ സ്റ്റാഫിനും വേണം. പഴയ സ്റ്റാഫിനും ഇപ്പോൾ എഴുതി കൊടുക്കാം.'),
 ('V', 'wide', 'വാക്കാൽ പറഞ്ഞത് പിന്നെ ആരും ഓർക്കില്ല.'),
 ('A', 'wide', 'എഴുതിയത് രണ്ടുപേരെയും കാക്കും.')],
 'പറഞ്ഞതല്ല,\nഎഴുതിയത്', CH, theme='faq',
 cap_ml='അപ്പോയിന്റ്മെന്റ് ലെറ്റർ എന്നാൽ ജോലിക്ക് എടുക്കുമ്പോൾ കൊടുക്കുന്ന എഴുത്ത്: റോൾ, ശമ്പളം, സമയം, പ്രൊബേഷൻ, നോട്ടീസ്. പുതിയ ലേബർ കോഡുകൾ പ്രകാരം എല്ലാ സ്റ്റാഫിനും ഇത് വേണം. നിങ്ങളുടെ സ്റ്റാഫിന് ലെറ്റർ ഉണ്ടോ?',
 cap_en='An appointment letter is the written letter you give when you hire someone: role, pay, hours, probation and notice. Under the new Labour Codes every employee must get one. Do your staff have one?',
 cap_mg='Appointment letter ennaal jolikku edukkumpol kodukkunna ezhuthu: role, shambalam, samayam, probation, notice. Puthiya Labour Codes prakaaram ella staff-inum ithu venam. Ningalude staff-inu letter undo?')

# explainer: What is fixed-term employment?
duo('hxd004', 'fixed_term', 'B', 'rooftop', 'കോൺട്രാക്ട്\nസ്റ്റാഫിന്\nപകുതി ശമ്പളം?', [
 ('A', 'wide', 'ശ്യാമേ, ഓണം സീസണിൽ മൂന്ന് മാസത്തേക്ക് ആളെ വേണം. ഫിക്സഡ് ടേം എന്ന് കേട്ടു. അതെന്താ?'),
 ('V', 'V', 'ആര്യേ, ഒരു നിശ്ചിത കാലത്തേക്ക് മാത്രമുള്ള ജോലി. തുടങ്ങുന്ന തീയതിയും തീരുന്ന തീയതിയും ലെറ്ററിൽ.'),
 ('A', 'A', 'അപ്പോൾ ശമ്പളം കുറച്ച് കൊടുക്കാമല്ലോ.'),
 ('V', 'V', 'ഇല്ല. അതേ ജോലിക്ക് സ്ഥിരം സ്റ്റാഫിന്റെ അതേ ശമ്പളവും ആനുകൂല്യങ്ങളും. ഒരു വർഷം തികഞ്ഞാൽ ഗ്രാറ്റുവിറ്റിയും.'),
 ('A', 'wide', 'കാലം കുറവ്, അവകാശം കുറവല്ല.'),
 ('V', 'wide', 'കൃത്യം.')],
 'കാലം കുറവ്,\nഅവകാശം അതേ', CH, theme='faq',
 cap_ml='ഫിക്സഡ് ടേം ജോലി എന്നാൽ ഒരു നിശ്ചിത കാലത്തേക്ക് മാത്രമുള്ള ജോലി. ലേബർ കോഡുകൾ പ്രകാരം സ്ഥിരം സ്റ്റാഫിന്റെ അതേ ശമ്പളവും ആനുകൂല്യങ്ങളും വേണം; ഒരു വർഷം കഴിഞ്ഞാൽ ഗ്രാറ്റുവിറ്റിയും. സീസണിൽ നിങ്ങൾ ആളെ എടുക്കാറുണ്ടോ?',
 cap_en='Fixed-term employment is a job for a set period. Under the Labour Codes it needs the same pay and benefits as permanent staff, and gratuity after one year. Do you hire for a season?',
 cap_mg='Fixed term joli ennaal oru nishchitha kaalathekku maathramulla joli. Labour Codes prakaaram sthiram staff-inte athe shambalavum aanukoolyangalum venam; oru varsham kazhinjaal gratuity-yum. Seasonil ningal aale edukkaarundo?')

# 7 where to find people
duo('hxd005', 'first_employee', 'A', 'classroom', 'ഫേസ്ബുക്കിൽ\nഒരു പോസ്റ്റ്.\nരണ്ടാഴ്ച, ഒരു കോൾ', [
 ('V', 'V', 'നിമ്മീ, അക്കൗണ്ടന്റിനെ വേണമെന്ന് ഒരു പോസ്റ്റ് ഇട്ടു. ആരും വിളിച്ചില്ല.'),
 ('A', 'A', 'ആദർശേ, ഒരിടത്ത് മാത്രം ഇട്ടാൽ പോരാ. സ്റ്റാഫിനോടും പരിചയക്കാരോടും റഫറൻസ് ചോദിക്ക്.'),
 ('V', 'V', 'പിന്നെ?'),
 ('A', 'A', 'ജോബ് പോർട്ടലുകൾ, ലിങ്ക്ഡ്ഇൻ, കോളേജിലെ പ്ലേസ്മെന്റ് സെൽ, നാട്ടിലെ ഗ്രൂപ്പുകൾ. റോളിന് ചേർന്ന ഇടം നോക്കണം.'),
 ('V', 'wide', 'പോസ്റ്റിൽ റോൾ വ്യക്തമായി എഴുതാം.'),
 ('A', 'wide', 'ആള് അവിടെ ഉള്ളിടത്ത് ചോദിക്ക്.')],
 'ആള് ഉള്ളിടത്ത്\nചോദിക്കൂ', CH, theme='faq',
 cap_ml='ഒരു പോസ്റ്റ് മാത്രം ഇട്ട് കാത്തിരിക്കരുത്. റഫറൻസ്, ജോബ് പോർട്ടലുകൾ, ലിങ്ക്ഡ്ഇൻ, കോളേജ് പ്ലേസ്മെന്റ് സെൽ, നാട്ടിലെ ഗ്രൂപ്പുകൾ: റോളിന് ചേർന്ന ഇടം നോക്കൂ. നിങ്ങളുടെ നല്ല സ്റ്റാഫിനെ എവിടെ നിന്ന് കിട്ടി?',
 cap_en="Don't post once and wait. Referrals, job portals, LinkedIn, college placement cells and local groups: pick the places that fit the role. Where did you find your best hire?",
 cap_mg='Oru post maathram ittu kaathirikkaruthu. Reference, job portals, LinkedIn, college placement cell, naattile groups: role-inu chernna idam nokku. Ningalude nalla staff-ine evide ninnu kitti?')

# 8 probation and onboarding
duo('hxd006', 'first_employee', 'B', 'metro', 'ആദ്യ ദിവസം\nകസേര കാണിച്ചു.\nഅത്ര തന്നെ', [
 ('A', 'wide', 'കിരണേ, പുതിയ ആൾ മൂന്നാം ആഴ്ച രാജി വെച്ചു. എന്ത് ചെയ്യണം എന്ന് അറിയില്ലായിരുന്നു എന്ന്.'),
 ('V', 'V', 'അഞ്ജലീ, ആദ്യ ദിവസം എന്ത് കൊടുത്തു?'),
 ('A', 'A', 'ഒരു കസേരയും പാസ്‌വേഡും.'),
 ('V', 'V', 'ആദ്യ ആഴ്ചയുടെ പ്ലാൻ എഴുതണം: ആരെ കാണണം, എന്ത് പഠിക്കണം, ആര് സഹായിക്കും. പ്രൊബേഷനിൽ എന്ത് നോക്കും എന്നും പറയണം.'),
 ('A', 'wide', 'പ്രൊബേഷൻ കഴിയും മുമ്പ് ഒന്ന് ഇരുന്ന് സംസാരിക്കാം.'),
 ('V', 'wide', 'അതാ ശരി.')],
 'ആദ്യ ആഴ്ച\nപ്ലാൻ ചെയ്യൂ', CH, theme='faq',
 cap_ml='പുതിയ സ്റ്റാഫിന് ആദ്യ ആഴ്ചയുടെ പ്ലാൻ എഴുതി കൊടുക്കൂ: ആരെ കാണണം, എന്ത് പഠിക്കണം, ആര് സഹായിക്കും. പ്രൊബേഷനിൽ എന്ത് നോക്കും എന്ന് ആദ്യമേ പറയൂ. നിങ്ങളുടെ ഓൺബോർഡിംഗ് എത്ര ദിവസം?',
 cap_en='Give a new hire a written first-week plan: who to meet, what to learn, who will help. Say upfront what you will look at during probation. How long is your onboarding?',
 cap_mg='Puthiya staff-inu aadya aazhchayude plan ezhuthi kodukku: aare kaananam, enthu padikkanam, aaru sahaayikkum. Probation-il enthu nokkum ennu aadyame parayu. Ningalude onboarding ethra divasam?')

# 9 salary structure, 50% rule (link pay)
duo('hxd007', 'tech_hire', 'A', 'gym', 'ബേസിക് കുറച്ച്\nഅലവൻസ് കൂട്ടി.\nബുദ്ധി ആയെന്ന്', [
 ('V', 'V', 'റിയേ, ഓഫർ ലെറ്ററിൽ ബേസിക് ചെറുതാക്കി, ബാക്കി എല്ലാം അലവൻസ്. പിഎഫ് കുറയുമല്ലോ.'),
 ('A', 'A', 'ജസ്റ്റിനേ, ലേബർ കോഡ് വന്നപ്പോൾ അത് മാറി. അലവൻസുകൾ ആകെ ശമ്പളത്തിന്റെ പകുതി കടന്നാൽ, കൂടിയ ഭാഗം വേജസിൽ തിരികെ കൂട്ടും.'),
 ('V', 'V', 'അപ്പോൾ പിഎഫും ഗ്രാറ്റുവിറ്റിയും അതനുസരിച്ച്?'),
 ('A', 'A', 'അതെ. ഓഫർ കൊടുക്കും മുമ്പ് സ്ട്രക്ചർ ഒന്ന് പേറോൾ നോക്കുന്നവരെ കാണിക്ക്.'),
 ('V', 'wide', 'പിന്നെ മാറ്റുന്നതിനേക്കാൾ എളുപ്പം ആദ്യം ശരിയാക്കുന്നത്.'),
 ('A', 'wide', 'അതെ.')],
 'പകുതി നിയമം\nഓർക്കൂ', CI, theme='faq',
 cap_ml='ലേബർ കോഡുകൾ പ്രകാരം അലവൻസുകൾ ആകെ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടിയാൽ, കൂടിയ ഭാഗം വേജസിൽ തിരികെ കൂട്ടും. പിഎഫ് (പ്രൊവിഡന്റ് ഫണ്ട്), ഗ്രാറ്റുവിറ്റി കണക്കും മാറും. ഓഫർ കൊടുക്കും മുമ്പ് സ്ട്രക്ചർ നോക്കൂ. നിങ്ങളുടെ ബേസിക് എത്ര ശതമാനം?',
 cap_en='Under the Labour Codes, if allowances go above half of total pay, the excess is added back to wages, which changes PF (Provident Fund) and gratuity. Check the salary structure before the offer. What share is your basic?',
 cap_mg='Labour Codes prakaaram allowances aake shambalathinte pakuthiyil koodiyaal, koodiya bhaagam wages-il thirike koottum. PF (Provident Fund), gratuity kanakkum maarum. Offer kodukkum mumbu structure nokku. Ningalude basic ethra shathamaanam?')

# 10 thresholds 10 / 20 (link pay, team)
duo('hxd008', 'shop_staff', 'B', 'home', 'പത്താമത്തെ\nസ്റ്റാഫ്\nജോയിൻ ചെയ്തു', [
 ('A', 'wide', 'അരുണേ, ഇന്ന് പത്താമത്തെ ആൾ ജോയിൻ ചെയ്തു. പാർട്ടി വേണ്ടേ?'),
 ('V', 'V', 'സ്നേഹേ, പാർട്ടിക്ക് മുമ്പ് ഒരു ചെക്ക്. പത്ത് ആയാൽ ഇഎസ്ഐസി, അതായത് ജീവനക്കാരുടെ ആരോഗ്യ ഇൻഷുറൻസ്, ബാധകമാകും.'),
 ('A', 'A', 'വേറെ?'),
 ('V', 'V', 'പോഷ് പ്രകാരം ഇന്റേണൽ കമ്മിറ്റി വേണം: ജോലിസ്ഥലത്തെ പീഡന പരാതി കേൾക്കാൻ. ഇരുപത് ആയാൽ ഇപിഎഫ്, അതായത് പിഎഫ്.'),
 ('A', 'wide', 'എണ്ണം കൂടുമ്പോൾ ചുമതലയും കൂടും.'),
 ('V', 'wide', 'എണ്ണം നോക്കി ഒരുങ്ങൂ.')],
 'പത്തും ഇരുപതും\nഓർക്കൂ', CH, theme='faq',
 cap_ml='പത്ത് സ്റ്റാഫ് ആകുമ്പോൾ ഇഎസ്ഐസി (ജീവനക്കാരുടെ ആരോഗ്യ ഇൻഷുറൻസ്), പോഷ് ഇന്റേണൽ കമ്മിറ്റി (ജോലിസ്ഥലത്തെ പീഡന പരാതികൾ കേൾക്കാൻ). ഇരുപത് ആകുമ്പോൾ ഇപിഎഫ് (പ്രൊവിഡന്റ് ഫണ്ട്). നിങ്ങളുടെ ടീമിൽ ഇപ്പോൾ എത്ര പേർ?',
 cap_en="At 10 employees: ESIC (employees' health insurance) and a POSH Internal Committee (to hear workplace harassment complaints). At 20: EPF (provident fund). How many are in your team now?",
 cap_mg='Pathu staff aakumpol ESIC (jeevanakkaarude aarogya insurance), POSH Internal Committee (joli sthalathe peedana paraathikal kelkkaan). Irupathu aakumpol EPF (Provident Fund). Ningalude team-il ippol ethra per?')

# 11 freelancer vs employee (link staff, sweat)
duo('hxd009', 'tech_hire', 'A', 'beach', 'ഫ്രീലാൻസർ\nഎന്ന് പേര്.\nഫുൾടൈം ജോലി', [
 ('V', 'V', 'ദിവ്യേ, ഡിസൈനറെ ഫ്രീലാൻസർ എന്ന് വെച്ചു. പക്ഷേ ദിവസവും ഓഫീസിൽ, നമ്മുടെ സമയത്ത്, നമ്മൾ പറയുന്ന ജോലി.'),
 ('A', 'A', 'നിഖിലേ, പേരല്ല, ജോലി എങ്ങനെ എന്നാണ് നോക്കുക. അങ്ങനെയെങ്കിൽ അത് ജോലിക്കാരൻ പോലെയാണ്.'),
 ('V', 'V', 'അപ്പോൾ ഫ്രീലാൻസർ എപ്പോൾ?'),
 ('A', 'A', 'ഒരു പ്രത്യേക പണി, സ്വന്തം സമയം, സ്വന്തം ടൂളുകൾ, ബിൽ അയച്ച് പണം. രണ്ടായാലും എഴുതിയ കരാർ വേണം.'),
 ('V', 'wide', 'സ്ഥിരം ജോലിയെങ്കിൽ സ്ഥിരം സ്റ്റാഫ് ആക്കാം.'),
 ('A', 'wide', 'പേരിലല്ല, പണിയിലാണ് കാര്യം.')],
 'പേരിലല്ല,\nപണിയിലാണ് കാര്യം', CH, theme='faq',
 cap_ml='ഫ്രീലാൻസർ എന്ന് പേരിട്ടാലും ദിവസവും നിങ്ങളുടെ സമയത്ത്, നിങ്ങൾ പറയുന്ന ജോലിയെങ്കിൽ അത് ജോലിക്കാരൻ പോലെയാണ്. ഫ്രീലാൻസർക്ക് ഒരു പ്രത്യേക പണി, സ്വന്തം സമയം. രണ്ടായാലും എഴുതിയ കരാർ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ടീമിൽ ഫ്രീലാൻസർമാരുണ്ടോ?',
 cap_en='Calling someone a freelancer does not settle it: daily work on your hours and your instructions looks like employment. A freelancer does a defined job on their own time. Either way, sign a written contract. General information, not legal advice. Do you work with freelancers?',
 cap_mg='Freelancer ennu perittaalum divasavum ningalude samayathu, ningal parayunna joliyenkil athu jolikkaaran pole aanu. Freelancer-kku oru prathyeka pani, swantham samayam. Randaayaalum ezhuthiya karaar. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude team-il freelancers undo?')

# 12 mistakes
duo('hxd010', 'hiring_mistake', 'B', 'hospital', 'തിരക്കായിരുന്നു.\nആദ്യം വന്ന\nആളെ എടുത്തു', [
 ('A', 'wide', 'ജോസഫേ, ക്ലിനിക്കിൽ തിരക്ക് കാരണം ആദ്യം വന്ന ആളെ എടുത്തു. രണ്ട് മാസത്തിൽ പോയി.'),
 ('V', 'V', 'ലക്ഷ്മീ, റോൾ എഴുതിയിരുന്നോ? ഒന്നിൽ കൂടുതൽ പേരെ കണ്ടോ?'),
 ('A', 'A', 'ഇല്ല. റഫറൻസും ചോദിച്ചില്ല, ലെറ്ററും കൊടുത്തില്ല.'),
 ('V', 'V', 'അതാ നാല് തെറ്റുകൾ. തിരക്കിൽ എടുത്ത ആൾ പോയാൽ പിന്നെയും തുടക്കം മുതൽ തിരയണം.'),
 ('A', 'wide', 'വേഗത്തിൽ എടുത്തത് പതുക്കെ നഷ്ടമായി.'),
 ('V', 'wide', 'പതുക്കെ എടുക്കൂ, നന്നായി എടുക്കൂ.')],
 'പതുക്കെ എടുക്കൂ,\nനന്നായി എടുക്കൂ', CI, theme='faq',
 cap_ml='ആളെ എടുക്കുമ്പോൾ സാധാരണ തെറ്റുകൾ: റോൾ എഴുതാതിരിക്കുക, ഒരാളെ മാത്രം കാണുക, റഫറൻസ് ചോദിക്കാതിരിക്കുക, അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കാതിരിക്കുക. തിരക്കിൽ എടുത്ത ആൾ പോയാൽ വീണ്ടും തുടക്കം. ഇതിൽ ഏത് തെറ്റ് നിങ്ങൾ ചെയ്തിട്ടുണ്ട്?',
 cap_en='Common hiring mistakes: no written role, meeting only one candidate, no references, no appointment letter. A rushed hire who leaves sends you back to the start. Which one have you made?',
 cap_mg='Aale edukkumpol saadhaarana thettukal: role ezhuthaathirikkuka, oraale maathram kaanuka, reference chodikkaathirikkuka, appointment letter kodukkaathirikkuka. Thirakkil eduthha aal poyaal veendum thudakkam. Ithil ethu thettu ningal cheythittundu?')
