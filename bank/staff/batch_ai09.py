# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad056', 'first_hire', 'A', 'office', '12 സ്റ്റാഫുണ്ട്,\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ ഇല്ല!\nഇത് നിയമപരമാണോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിയമപ്രകാരം എല്ലാവർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം.'), ('V', 'V', 'നേഹ, അത് വേണമെന്നത് പുതിയ ലേബർ കോഡ് നിയമത്തിലുണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, ലേബർ കോഡ് അനുസരിച്ച് നിയമന ഉത്തരവ് നിർബന്ധമാണ്.'), ('V', 'wide', 'ശരിയായ കരാർ ഇല്ലാതിരുന്നാൽ ഭാവിയിൽ വലിയ പ്രശ്നമാകും.')],
 'നിയമപരമായ രേഖകൾ തയ്യാറാക്കൂ\nവലിയ ബാധ്യതകൾ ഒഴിവാക്കൂ', topics.CTAS['staff'][0], theme='crm',
 cap_ml='കമ്പനിയിൽ സ്റ്റാഫിന് നിയമന ഉത്തരവ് നൽകിയിട്ടുണ്ടോ? ലേബർ കോഡ് നിയമങ്ങൾ അനുസരിച്ച് ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഈ രേഖകൾ ശരിയാണോ?',
 cap_en='Do your staff members have appointment letters? Under the Labour Codes, written agreements are mandatory for all employees. Are your HR documents up to date?',
 cap_mg='Staff-nu appointment letter കൊടുത്തിട്ടുണ്ടോ? Labor code അനുസരിച്ച് ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് പാലിക്കുന്നുണ്ടോ?')

duo('sad057', 'consultant_intern', 'A', 'library', 'ഫ്രീലാൻസർക്ക് നൽകേണ്ടത്\nഅപ്പോയിന്റ്മെന്റ് ലെറ്ററാണോ?', [('A', 'wide', 'അനൂപേ, ഫ്രീലാൻസർമാർക്കും ജീവനക്കാരെ പോലെ തന്നെ ലെറ്റർ നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, കൺസൾട്ടന്റുകൾക്കും ഫ്രീലാൻസർമാർക്കും പ്രത്യേക കരാറാണ് വേണ്ടത്.'), ('A', 'A', 'അതിൽ ജോലിയുടെ പരിധിയും പ്രതിഫലവും വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'വ്യത്യസ്തമായ സേവനങ്ങൾക്കായി കൃത്യമായ കരാറുകൾ ഉപയോഗിക്കുക.')],
 'ഫ്രീലാൻസർമാർക്ക് വേണം\nപ്രത്യേക കൺസൾട്ടന്റ് കരാർ', topics.CTAS['staff'][1], theme='faq',
 cap_ml='ഫ്രീലാൻസർമാർക്കും സ്ഥിരം ജീവനക്കാർക്കും ഒരേ കരാറാണോ നൽകുന്നത്? കൺസൾട്ടന്റുകൾക്ക് പ്രത്യേക കരാർ ആവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Do freelancers need an appointment letter or a separate agreement? Consultants require distinct terms covering scope and payment. How do you handle external contracts?',
 cap_mg='Freelancer-nu appointment letter ആണോ നൽകേണ്ടത്? Consultant-മാർക്ക് separate agreement ആണ് വേണ്ടത്. ഇതേക്കുറിച്ച് എന്താണ് അഭിപ്രായം?')

duo('sad058', 'staff_left', 'B', 'rooftop', 'സ്റ്റാഫ് ജോലി വിട്ടു;\nലാപ്ടോപ്പും ഡാറ്റയും തിരികെ തന്നോ?', [('A', 'wide', 'ശ്യാമേ, സ്ഥാപനം വിട്ടുപോകുന്ന ജീവനക്കാരൻ ലാപ്ടോപ്പും അക്കൗണ്ടുകളും തിരികെ നൽകണം.'), ('V', 'V', 'ആര്യേ, അത് കരാറിൽ കൃത്യമായി എഴുതിയിട്ടുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'ഡാറ്റയും ആക്സസും സമയത്ത് തിരികെ വാങ്ങിയില്ലെങ്കിൽ അപകടമാണ്.'), ('V', 'wide', 'കരാറിൽ എക്സിറ്റ് വ്യവസ്ഥകൾ വ്യക്തമായി ഉൾപ്പെടുത്തുക.')],
 'എക്സിറ്റ് ഘട്ടത്തിൽ വേണം\nഡാറ്റയും അക്കൗണ്ടുകളും തിരികെ', topics.CTAS['staff'][0], theme='new',
 cap_ml='ജീവനക്കാരൻ ജോലി വിട്ടുപോകുമ്പോൾ കമ്പനിയുടെ ലാപ്ടോപ്പും ഡാറ്റയും തിരികെ വാങ്ങാൻ മറക്കാറുണ്ടോ? കൃത്യമായ എക്സിറ്റ് പോളിസി വളരെ പ്രധാനമാണ്.',
 cap_en='When an employee leaves, company laptops and accounts must be returned immediately. Does your staff agreement cover exit rules clearly?',
 cap_mg='Staff work വിട്ടുപോകുമ്പോൾ laptop-ഉം data-യും തിരികെ കിട്ടിയോ? Exit rules agreement-ൽ വെക്കുന്നത് എങ്ങനെയുണ്ട്?')

duo('sat061', 'consultant_intern', 'B', 'home', '3 കാര്യം:\nസ്റ്റാഫ് കരാറിൽ ഒഴിവാക്കാനാവാത്തത്', [('A', 'wide', 'അരുണേ, റോൾ, സമയം, ശമ്പളം എന്നിവ കരാറിൽ വ്യക്തമായി എഴുതണം.'), ('V', 'V', 'സ്നേഹേ, രണ്ടുഭാഗത്തുനിന്നുമുള്ള നോട്ടീസ് കാലയളവ് കൃത്യമായിരിക്കണം.'), ('A', 'A', 'രഹസ്യസ്വഭാവമുള്ള വിവരങ്ങൾ പുറത്തുപോകാതിരിക്കാൻ വ്യവസ്ഥ വേണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും സ്റ്റാഫ് കരാറിൽ നിർബന്ധമാണ്.')],
 'കരാർ വ്യക്തമായാൽ\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['staff'][1], theme='tip',
 cap_ml='ഒരു നല്ല സ്റ്റാഫ് കരാറിൽ ഏതൊക്കെ കാര്യങ്ങളാണ് ഉണ്ടാകേണ്ടത്? റോൾ, നോട്ടീസ് പീരിയഡ്, രഹസ്യസ്വഭാവം എന്നിവ ഒഴിവാക്കാനാവാത്തതാണ്.',
 cap_en='What are the essential elements of a strong staff agreement? Role definition, notice period, and confidentiality clauses are must-haves.',
 cap_mg='Staff agreement-ൽ നിർബന്ധമായും ഉണ്ടാകേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ വലിയ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')

duo('sad062', 'staff_left', 'B', 'office', 'സ്റ്റാഫ് എതിരാളിയുടെ കൂടെ പോയി;\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, പോയ സ്റ്റാഫ് കമ്പനിയുടെ വിവരങ്ങൾ എതിരാളിക്ക് നൽകുമോ?'), ('V', 'V', 'നേഹ, നോൺ-കോംപീറ്റ് വ്യവസ്ഥകൾ പലപ്പോഴും നിയമപരമായി നിലനിൽക്കില്ല.'), ('A', 'A', 'പകരം രഹസ്യസ്വഭാവവും ഐ.പിയും വഴി ബിസിനസ് സംരക്ഷിക്കുക.'), ('V', 'wide', 'ശരിയായ നിയമോപദേശം തേടി കരാറുകൾ തയ്യാറാക്കുക.')],
 'പോയ സ്റ്റാഫിനെതിരെ അല്ല\nകരാറിലൂടെയാണ് ബിസിനസ്\nകാക്കേണ്ടത്', topics.CTAS['staff'][0], theme='crm',
 cap_ml='പഴയ സ്റ്റാഫ് എതിരാളിക്ക് ഒപ്പം പോയാൽ എന്ത് ചെയ്യും? പോസ്റ്റ് എംപ്ലോയ്മെന്റ് നോൺ-കോംപീറ്റ് വ്യവസ്ഥകൾക്ക് പകരം മറ്റു മാർഗ്ഗങ്ങൾ ഉപയോഗിക്കുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When an ex-employee joins a rival, post-employment non-competes are often void. Protect your business through confidentiality instead. Send this to a friend starting a business.',
 cap_mg='Staff എതിരാളിയുടെ കൂടെ പോയാൽ എന്ത് ചെയ്യും? Non-compete clauses-നെ കുറിച്ച് അറിയാൻ ഇത് സഹായിക്കും. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

