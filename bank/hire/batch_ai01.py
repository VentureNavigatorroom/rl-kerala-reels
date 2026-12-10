# hire: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd027', 'hiring_mistake', 'B', 'office', 'ഇന്റർവ്യൂവിന് എല്ലാവരോടും\nവ്യത്യസ്ത ചോദ്യങ്ങളോ?', [('A', 'wide', 'രാഹുലേ, നാല് പേരെ ഇന്റർവ്യൂ ചെയ്തു. ആരെ തിരഞ്ഞെടുക്കണമെന്ന് ഒരു പിടിത്തവുമില്ല.'), ('V', 'V', 'നേഹ, എല്ലാവരോടും ഒരേ ചോദ്യങ്ങൾ തന്നെയാണോ ചോദിച്ചത്?'), ('A', 'A', 'ഇല്ല, ഓരോരുത്തരോടും തോന്നിയ കാര്യങ്ങൾ ചോദിച്ചു.'), ('V', 'wide', 'എല്ലാ കാൻഡിഡേറ്റിനും ഒരേ ചോദ്യങ്ങളും ഒരു ചെറിയ ടാസ്കും നൽകണം.')],
 'ഇന്റർവ്യൂ പ്രോസസ്സ്\nവ്യവസ്ഥാപിതമാക്കൂ', topics.CTAS['hire'][1], theme='crm',
 cap_ml='ഹയറിങ് കൃത്യമായ സിസ്റ്റം ഇല്ലാതെ ചെയ്യുമ്പോൾ നല്ല ഉദ്യോഗാർത്ഥികളെ കണ്ടെത്താൻ ബുദ്ധിമുട്ടാകും. എല്ലാവർക്കും ഒരേ ചോദ്യങ്ങളും ടാസ്കും നൽകുന്നത് കൃത്യമായ താരതമ്യത്തിന് സഹായിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിലേക്ക് ആളുകളെ എടുക്കാൻ ഒരുങ്ങുകയാണോ?',
 cap_en='Hiring without a set structure makes it hard to evaluate candidates fairly. Asking the same questions and giving a short practical task helps you compare candidates objectively. Setting up a team soon?',
 cap_mg='Hiring krithyamaya system illathe cheyyumpol nalla udyogarthikale kandethan budhimuttakum. Ellavarkkum ore chodyangalum taskum nalkunnath krithyamaya tharathamyathinnu sahayikkum. Ningalude sthapanathilekk aalukale edukkan orungukayano?')

duo('hxd028', 'first_employee', 'B', 'home', 'ബാക്ക്ഗ്രൗണ്ട് ചെക്കിന്\nസമ്മതം വേണമെന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ സ്റ്റാഫിന്റെ പഴയ കമ്പനിയിൽ വിവരങ്ങൾ അന്വേഷിക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'സ്നേഹേ, അയാളുടെ എഴുതി തയ്യാറാക്കിയ സമ്മതം വാങ്ങിയോ?'), ('A', 'A', 'ഇല്ല, അത്തരം അന്വേഷണങ്ങൾക്ക് സമ്മതം നിർബന്ധമാണോ?'), ('V', 'wide', 'ഉദ്യോഗാർത്ഥിയുടെ എഴുതി നൽകിയ അനുമതിയോടെ മാത്രമേ ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് ചെയ്യാവൂ.')],
 'എഴുതി വാങ്ങിയ അനുമതി\nഅത്യാവശ്യമാണ്', topics.CTAS['hire'][0], theme='faq',
 cap_ml='സ്റ്റാഫിനെ നിയമിക്കുന്നതിന് മുൻപ് ബാക്ക്ഗ്രൗണ്ട് വെരിഫിക്കേഷൻ നടത്തുമ്പോൾ ലിഖിത അനുമതി വാങ്ങിയിരിക്കണം. ഇത് നിയമപരമായ സുരക്ഷിതത്വം നൽകും. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കുറിക്കൂ.',
 cap_en='Before running a background check on a candidate, ensure you get their written consent. Following proper HR rules protects your business. Planning to hire your first team member?',
 cap_mg='Staffine niyamikunnathinnu munp background verification nadathumpol likhitha anumathi vangiyirikkanam. Ithu niyamaparraya surakshithathvam nalkum. Ningalude samshayangal thazhe kurikkoo?')

duo('hxd029', 'hiring_mistake', 'A', 'rooftop', 'ഭാവിയിൽ എന്ത് ചെയ്യും\nഎന്ന് ചോദിച്ചാൽ പോരേ?', [('A', 'wide', 'ശ്യാമേ, ഇന്റർവ്യൂവിൽ അവർ ഇനി എന്ത് ചെയ്യും എന്നാണ് ഞാൻ ചോദിച്ചത്.'), ('V', 'V', 'ആര്യേ, അവർ മുൻപ് എന്താണ് ചെയ്തത് എന്ന് ചോദിച്ചില്ലേ?'), ('A', 'A', 'ഇല്ല, ഭാവിയിലെ കാര്യങ്ങളല്ലേ പ്രധാനം?'), ('V', 'wide', 'അവർ മുൻപ് എന്ത് ചെയ്തു എന്ന് ചോദിക്കുന്നതാണ് അവരുടെ കഴിവ് അറിയാൻ നല്ലത്.')],
 'കട തുടങ്ങുന്ന കൂട്ടുകാരന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['hire'][1], theme='crm',
 cap_ml='ഇന്റർവ്യൂവിൽ ഉദ്യോഗാർത്ഥികൾ ഭാവിയിൽ എന്ത് ചെയ്യും എന്നതിനേക്കാൾ മുൻപ് ചെയ്ത കാര്യങ്ങളെക്കുറിച്ച് ചോദിക്കുന്നതാണ് അവരുടെ യഥാർത്ഥ കഴിവ് വ്യക്തമാക്കുക. പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് ഷെയർ ചെയ്യൂ. ഈ വിവരങ്ങൾ ആവശ്യമുള്ള നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='In interviews, asking what candidates did in the past gives a clearer picture of their abilities than hypothetical questions. Share this tip with someone starting out. Send this to a friend starting a shop.',
 cap_mg='Interviewvil udyogarthikal bhaviyil enth cheyyum ennathinekkal munp cheytha karyangalekkurich chodikkunnathannu avarude yathartha kazhiv vyakthamakkuk. Ee vivarangal aavashyamulla ningalude koottukaranu ayachu kodukkoo.')

duo('hxd030', 'shop_staff', 'B', 'metro', 'പുതിയ ലേബർ കോഡ്:\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണോ?', [('A', 'wide', 'കിരണേ, കടയിലേക്ക് പുതിയ സ്റ്റാഫിനെ എടുത്തു. ഓഫർ ലെറ്റർ അയച്ചാൽ പോരേ?'), ('V', 'V', 'അഞ്ജലീ, പുതിയ ലേബർ കോഡ് അനുസരിച്ച് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകിയിട്ടുണ്ടോ?'), ('A', 'A', 'ഓഫർ ലെറ്ററും അപ്പോയിന്റ്മെന്റ് ലെറ്ററും ഒന്നല്ലേ?'), ('V', 'wide', 'എല്ലാ ജീവനക്കാർക്കും കൃത്യമായ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണമെന്ന് ലേബർ കോഡ് പറയുന്നു.')],
 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nനിർബന്ധമായി നൽകൂ', topics.CTAS['hire'][0], theme='new',
 cap_ml='പുതിയ ലേബർ കോഡ് അനുസരിച്ച് എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകൽ നിർബന്ധമാണ്. ജോലിയുടെ നിയമങ്ങൾ വ്യക്തമാക്കുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കും. ഹയറിങ് സംബന്ധിച്ച നിയമങ്ങൾ അറിയേണ്ടതുണ്ടോ?',
 cap_en='Under the new Labour Codes, issuing an appointment letter to every employee is mandatory. Written terms prevent future disputes. Have questions about compliant hiring?',
 cap_mg='Puthiya Labour Code anusarich ella jeevanakkarkkum appointment letter nalkal nirbandhamannu. Joliyude niyamangal vyakthamakkunnath tharkkangalaru ozhivakkum. Hiring sambandhicha niyamangal ariyendathundo?')

duo('hxd031', 'fixed_term', 'B', 'beach', 'ഫിക്സഡ് ടേം സ്റ്റാഫിന്\nഗ്രാറ്റുവിറ്റി കിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, ഒരു വർഷത്തെ കരാറിൽ ജോലി ചെയ്തയാൾ ഗ്രാറ്റുവിറ്റി ചോദിക്കുന്നു.'), ('V', 'V', 'ദിവ്യേ, ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് ഒരു വർഷം പൂർത്തിയായാൽ ഗ്രാറ്റുവിറ്റി അർഹതയുണ്ട്.'), ('A', 'A', 'സ്ഥിരം ജീവനക്കാർക്ക് മാത്രമല്ലേ അത് നൽകേണ്ടത്?'), ('V', 'wide', 'ലേബർ കോഡ് പ്രകാരം ഫിക്സഡ് ടേം സ്റ്റാഫിനും ഒരു വർഷത്തിന് ശേഷം ഗ്രാറ്റുവിറ്റി നൽകണം.')],
 'കരാർ ജീവനക്കാരുടെ\nഅവകാശങ്ങൾ അറിയൂ', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ലേബർ കോഡ് അനുസരിച്ച് ഫിക്സഡ് ടേം ജീവനക്കാർ ഒരു വർഷം പൂർത്തിയാക്കിയാൽ ഗ്രാറ്റുവിറ്റിക്ക് അർഹതയുണ്ട്. സ്ഥിരം ജീവനക്കാർക്കുള്ള അതേ ആനുകൂല്യങ്ങളും ശമ്പള തുല്യതയും ലഭിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Under the Labour Codes, fixed-term employees are eligible for gratuity after completing one year of service. They also get parity in pay and benefits. Want to know more about fixed-term rules?',
 cap_mg='Labour Code anusarich fixed term jeevanakkar oru varsham poorthiyakkiyal gratuitykku arhathayundu. Sthiram jeevanakkarkkulla athe aanukoolyangalum shambhala thulyathayum labhikkum. Kooduthal vivarangalkk comment cheyyoo.')

duo('hxd032', 'tech_hire', 'A', 'library', 'അലവൻസ് കൂടിയാൽ\nവേതനം മാറുമോ?', [('A', 'wide', 'അനൂപേ, ടെക് സ്റ്റാഫിന്റെ അലവൻസ് കൂട്ടി കൊടുക്കാമെന്ന് വിചാരിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആകെ വേതനത്തിന്റെ പകുതിയിൽ കൂടുതൽ അലവൻസ് ഉണ്ടോ?'), ('A', 'A', 'ഉണ്ട്, അതിനെന്താണ് പ്രശ്നം?'), ('V', 'wide', 'അമ്പത് ശതമാനത്തിൽ കൂടുതൽ വരുന്ന അലവൻസുകൾ വേതനമായി തന്നെ കൂട്ടണം.')],
 'വേതന ഘടന\nകൃത്യമാക്കൂ', topics.CTAS['hire'][0], theme='new',
 cap_ml='വേതന നിയമം അനുസരിച്ച് ആകെ ശമ്പളത്തിന്റെ 50 ശതമാനത്തിൽ കൂടുതൽ വരുന്ന അലവൻസുകൾ വേതനത്തിന്റെ (wages) ഭാഗമായി കൂട്ടിച്ചേർക്കും. ഇത് കൃത്യമായി കണക്കാക്കി ശമ്പള ഘടന ഉണ്ടാക്കണം. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Under the Code on Wages, allowances exceeding 50% of total pay are added back to wages. Structuring salaries correctly avoids compliance issues. Need help with payroll rules?',
 cap_mg='Vethana niyamam anusarich aake shambhalathinte 50 shathamanathil kooduthal varunna allowancukal vethanathinte bhagamayi kootticcherkkum. Ithu krithyamayi kanakkakki shambhala ghatana undakkanam. Samshayangalkk comment cheyyoo.')

duo('hxt033', 'first_employee', 'B', 'gym', '3 കാര്യം:\nആദ്യ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ആദ്യമായി ആളുകളെ എടുക്കുകയാണ്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'റിയാ, ചുമതലകളും ജോലി സമയവും ശമ്പളവും വ്യക്തമാക്കുന്ന വിവരങ്ങൾ എഴുതണം.'), ('A', 'A', 'ലിങ്ക്ഡ്ഇൻ വഴിയോ ലോക്കൽ ഗ്രൂപ്പുകൾ വഴിയോ ആളുകളെ കണ്ടെത്താം.'), ('V', 'wide', 'എല്ലാവർക്കും ഒരേ ചോദ്യങ്ങൾ ചോദിച്ച് ജോലി നൽകുന്ന അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുക.')],
 'വ്യവസ്ഥാപിതമായി\nഹയറിങ് നടത്തൂ', topics.CTAS['hire'][1], theme='tip',
 cap_ml='ആദ്യ ജീവനക്കാരെ എടുക്കുമ്പോൾ റോൾ വ്യക്തമാക്കുക, ശരിയായ പ്ലാറ്റ്ഫോമുകളിലൂടെ അപേക്ഷകൾ കണ്ടെത്തുക, കൃത്യമായ ഇന്റർവ്യൂവും അപ്പോയിന്റ്മെന്റ് ലെറ്ററും ഉറപ്പാക്കുക. ഹയറിങ് സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='When hiring your first employee, define the role clearly, source candidates widely, and ensure a structured interview process with an appointment letter. Ready to build your team?',
 cap_mg='Aadhya jeevanakkare edukkumpol role vyakthamakkuka, shariyaya platformukaliloode apekshakal kandethuka, krithyamaya interviewvum appointment letterum urappakkuka. Hiring samshayangalkk comment cheyyoo.')

toon('hxx09', 'first_employee', 'B', {'A': 'നിഖിൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആര്യ'}, 'ആര്യ ഇനി ടീം ലീഡ്.\nചുമതല മാറിയാൽ ലെറ്റർ\nമാറ്റണോ?', [('A', 'അപ്പൂപ്പാ, ആര്യയെ ഞാൻ ടീം ലീഡ് ആക്കി. പക്ഷേ പഴയ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ തന്നെയാണ് ഉള്ളത്.'), ('B', 'ചുമതലയും ബോസും മാറുമ്പോൾ പുതിയ ലേബർ കോഡ് അനുസരിച്ച് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലും മാറ്റം വേണം.'), ('A', 'അപ്പോ ഓരോ പ്രൊമോഷനും പുതിയ ലെറ്റർ നൽകണമല്ലേ?'), ('B', 'അതെ, റോൾ, ഉത്തരവാദിത്തം, റിപ്പോർട്ടിങ് എന്നിവ വ്യക്തമായി പുതിയ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എഴുതി നൽകണം.')],
 {'title': 'റോൾ മാറ്റവും ലെറ്ററും', 'rows': [('പ്രൊമോഷൻ', 'പുതിയ ലെറ്റർ നൽകുക'), ('റിപ്പോർട്ടിങ്', 'വ്യക്തമാക്കുക'), ('നിയമം', 'ലേബർ കോഡ് പാലിക്കുക')], 'total': ('ചുമതല മാറ്റം', 'രേഖാമൂലം വേണം')},
 ['ഉത്തരവാദിത്തവും റിപ്പോർട്ടിങ് ലൈനും മാറുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ പുതുക്കി നൽകണം.', 'ലേബർ കോഡ് പ്രകാരം ജോലിയിൽ വരുന്ന മാറ്റങ്ങൾ എഴുതി നൽകേണ്ടതുണ്ട്.'],
 'ചുമതല മാറിയാൽ ലെറ്ററും മാറ്റണം.\nവ്യക്തത ബിസിനസിന്റെ വിജയമാണ്.', topics.CTAS['hire'][0], mentor='B', series='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്', ep=9, next='പത്ത് ജീവനക്കാരായാൽ എന്ത് സംഭവിക്കും?', scene='office', theme='crm',
 cap_ml='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്, എപ്പിസോഡ് 9: സ്ഥാപനത്തിൽ ജീവനക്കാരുടെ ചുമതലകളോ റോലോ മാറുമ്പോൾ പഴയ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ പോരാ. ലേബർ കോഡ് പ്രകാരം പുതിയ ഉത്തരവാദിത്തങ്ങളും റിപ്പോർട്ടിങ് ലൈനും വ്യക്തമാക്കുന്ന എഴുത്ത് നൽകേണ്ടതുണ്ട്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത്തരം മാറ്റങ്ങൾ രേഖപ്പെടുത്താറുണ്ടോ? തുടർന്നുള്ള എപ്പിസോഡുകൾ കാണാൻ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en="Nikhil's First Staff, episode 9: When employee roles and reporting lines change, a new appointment letter is required under Labour Codes. Documenting internal promotions and new responsibilities avoids future disputes. Do you update contracts upon promotion? Follow for the next episode.",
 cap_mg='Nikhilinte Aadhya Staff, episode 9: Promotion allengil role maarumbol puthiya appointment letter nalkanam. Labour code prakaaram ithu niyamaparamaaya aavashyam aanu. Ningal role maarumbol letter maattaarundo? Adutha episode kaanaan page follow cheyyu.')
