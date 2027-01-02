# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('pyd113', 'ten_staff', 'A', 'library', 'പത്ത് സ്റ്റാഫായാൽ\nഇഎസ്ഐ നിർബന്ധമോ?\nഅറിയാതെ പോകരുത്', [('A', 'wide', 'അനൂപേ, കടയിൽ പത്താമത്തെ ആളെയും എടുത്തു, കണക്ക് തെറ്റി.'), ('V', 'V', 'ഗ്രീഷ്മേ, പത്ത് പേരായാൽ ഇഎസ്ഐ വേണമെന്നത് ഓർക്കുമോ?'), ('A', 'A', 'പത്ത് അല്ലെങ്കിൽ അതിൽ കൂടുതൽ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങളിൽ ESIC നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സ്ഥാപന നിയമങ്ങൾ\nകൃത്യമാക്കൂ', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്ത് ജീവനക്കാരായാൽ ESIC ബാധകമാകുന്നതെങ്ങനെ എന്ന് അറിയാമോ? ഇപ്പോൾ തന്നെ വിളിക്കൂ.',
 cap_en='ESIC becomes mandatory once you cross ten employees in your establishment.',
 cap_mg='10 staff aayal ESIC edukkanam ennu ariyamoo? Call cheyyoo.')

duo('pyd114', 'twenty_staff', 'A', 'rooftop', 'ഇരുപത് സ്റ്റാഫായാൽ\nപിഎഫ് പരിധി\nമാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, ഇരുപത് സ്റ്റാഫായപ്പോൾ പിഎഫ് കണക്കുകൾ വീണ്ടും തെറ്റി.'), ('V', 'V', 'ആര്യേ, പുതിയ ശമ്പള പരിധി നോക്കിയാണോ പിഎഫ് അടയ്ക്കുന്നത്?'), ('A', 'A', 'ഇരുപതിൽ കൂടുതൽ ജീവനക്കാർ ഉള്ളിടത്ത് EPF നിയമങ്ങൾ കർശനമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'പിഎഫ് നിയമങ്ങൾ\nപാലിക്കൂ', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ഇരുപത് ജീവനക്കാരായാൽ EPF നിയമങ്ങളിൽ വരുന്ന മാറ്റങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Understand EPF requirements when your staff count reaches twenty.',
 cap_mg='20 staff aayal EPF rules engane maarunnu? Call cheyyoo.')

duo('pyd115', 'salary_split', 'B', 'hospital', 'ശമ്പള ഘടനയിൽ\nഅലവൻസ് കൂടിയാൽ\nപണി കിട്ടും', [('A', 'wide', 'ജോസഫേ, ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടി ശമ്പളം നൽകി നോക്കി.'), ('V', 'V', 'ലക്ഷ്മീ, അലവൻസ് അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'അമ്പത് ശതമാനത്തിൽ കൂടുതലുള്ള അലവൻസുകൾ വേതനത്തോടൊപ്പം വീണ്ടും കൂട്ടും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ശമ്പള ഘടന\nശരിയാക്കൂ', topics.CTAS['pay'][1], theme='new',
 cap_ml='ശമ്പളത്തിൽ അലവൻസ് തുക കൂടുമ്പോൾ വരുന്ന നിയമവ്യവസ്ഥകൾ എന്തൊക്കെയാണ്?',
 cap_en='Allowances exceeding fifty percent of pay are added back to wages.',
 cap_mg='Salary structure-il allowances koodiyaal ulla rules enthaanu? Call cheyyoo.')

duo('pyd117', 'first_hire', 'A', 'gym', 'നിയമന കത്ത്\nഇല്ലാതെ ജോലിക്ക്\nആളുകളെ എടുക്കരുത്', [('A', 'wide', 'ജസ്റ്റിനേ, ആളെ ജോലിക്ക് എടുത്തു, പക്ഷേ നിയമന കത്ത് നൽകാൻ മറന്നു.'), ('V', 'V', 'റിയാ, നിയമന കത്ത് നൽകാതിരുന്നാൽ പ്രശ്നമാകുമോ?'), ('A', 'A', 'ഓരോ ജീവനക്കാരനും കൃത്യമായ നിയമന കത്ത് നൽകേണ്ടത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'നിയമന കത്ത്\nനൽകാൻ മറക്കരുത്', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ജീവനക്കാർക്ക് നിയമന കത്ത് നൽകാതിരുന്നാൽ ഉണ്ടാകുന്ന ബുദ്ധിമുട്ടുകൾ എന്തൊക്കെയാണ്?',
 cap_en='Appointment letters are mandatory for every employee you hire.',
 cap_mg='Appointment letter kodukkaathe aalukale edukkunno? Call cheyyoo.')

