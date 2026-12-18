# hire: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd045', 'first_employee', 'A', 'office', 'ആദ്യ സ്റ്റാഫിന്റെ ഫയൽ ആദ്യം\nപേപ്പർ ഒരുക്കണം\nപിന്നെ ജോയിൻ ചെയ്യിക്കണം', [('A', 'wide', 'രാഹുലേ, ഓഫീസിൽ ഒരാൾ എടുക്കണം. പേപ്പർ ഒന്നും ഇല്ല.'), ('V', 'V', 'നേഹ, എന്തിന് വേണം? എന്തുകൊണ്ട്?'), ('A', 'A', 'ലേബർ കോഡ് പ്രകാരം എല്ലാവർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്.'), ('V', 'wide', 'ലേറ്റർക്ക് വേണ്ടി കാത់, ആദ്യം ഫയൽ.')],
 'ഫയൽ ആദ്യം\nപേപ്പർ പിന്നെ', topics.CTAS['hire'][0], theme='crm',
 cap_ml='ഒരാൾക്ക് വേണ്ടി ജോയിൻ ചെയ്താൽ മാത്രം മതിയാവില്ല. ലേബർ കോഡ് പ്രകാരം എല്ലാവർക്കും എഴുത്തിൽ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്. നിങ്ങളുടെ ആദ്യ സ്റ്റാഫിന്റെ ഫയൽ തയ്യാറാണോ?',
 cap_en="Hiring your first staffer? It's not just about the start date. The Labour Codes mandate a written appointment letter for every employee. Is your first employee's file ready?",
 cap_mg='Adya staff join cheyantharil maathram matteyaavill. Labour Code prakaram ellavarukkum ezhuthil appointment letter nirbhamamaanu. Ninge adya staff file ready aanoo?')

duo('hxd046', 'hiring_mistake', 'A', 'home', 'ശമ്പളം കൂടുതൽ കൊടുക്കുന്നു\nഅലവൻസ് 50% കവിഞ്ഞു\nഎപ്പോഴും പ്രോബ്ലം', [('A', 'wide', 'അരുണേ, അലവൻസ് കൂടിയാൽ വേതനം മാറുന്നില്ല എന്ന് കരുതുന്നു.'), ('V', 'V', 'സ്നേഹേ, അത് ഓൾഡ് റൂൾ ആണ്. ഇപ്പോൾ അങ്ങനെ അല്ല.'), ('A', 'A', 'വേതനത്തിന്റെ 50% കവിഞ്ഞുള്ള അലവൻസ് വേതനത്തിൽ കൂട്ടിച്ചേർക്കാം.'), ('V', 'wide', '50% നിയമം മനസ്സിലാക്കി ശമ്പളം നിശ്ചയിക്കൂ.')],
 '50% കവിഞ്ഞാൽ\nവേതനം കൂടും', topics.CTAS['hire'][0], theme='faq',
 cap_ml='അലവൻസ് കൊടുത്താൽ പിഎഫ് പോലുള്ള റീകാനൽ കോസ്റ്റ് കുറയ്ക്കാമെന്ന് പലരും കരുതുന്നു. പക്ഷേ വേതനത്തിന്റെ 50% കവിഞ്ഞാൽ അത് മൊത്തം വേതനത്തിൽ ഉൾപ്പെടുത്തണം. നിങ്ങളുടെ ശമ്പള ഘടന ശരിയാണോ?',
 cap_en='Many think allowances reduce statutory costs. But if allowances exceed 50% of the base wage, they are added back to the wage definition. Is your salary structure compliant?',
 cap_mg='Allowances koduthal PF pokulla rekanaal cost kuraaykamaan ethu polru kuthunnu. Pachhe wage-ike 50% kiviñnaal athu motham wage-il ulippudhathanam. Ninge salary structure shariyaanoo?')

duo('hxd047', 'shop_staff', 'B', 'beach', '10 പേർ കഴിഞ്ഞു\n11ാമത്തെയാൾ വന്നു\nപിഎഫ്, എസ്.ഐ.സി. വേണം', [('A', 'wide', 'നിഖിലേ, 10 പേർ ഉണ്ടായിരുന്നു. ഇപ്പോൾ 11ാമൻ കൂടി.'), ('V', 'V', 'ദിവ്യേ, എന്തൊക്കെ ചെയ്യണം? എന്താണ് പുതിയത്?'), ('A', 'A', '10 പേർ കഴിഞ്ഞാൽ എസ്.ഐ.സിയും പി.ഓ.എസ്.എച്ച് കമ്മിറ്റിയും നിർബന്ധമാണ്.'), ('V', 'wide', '10 പേരുടെ കണക്ക് പതിവായി കാണിക്കൂ.')],
 '10 പേർ കഴിഞ്ഞാൽ\nട്രേൻഡ് മാറും', topics.CTAS['hire'][0], theme='new',
 cap_ml='സ്റ്റാഫ് 10 പേർ കവിഞ്ഞാൽ നിങ്ങളുടെ ബിസിനസിന് നിയമപരമായ ചുമടുകൾ കൂടും. എസ്.ഐ.സിയും പി.ഓ.എസ്.എച്ച് കമ്മിറ്റിയും നിർബന്ധമാണ്. നിങ്ങളുടെ സ്റ്റാഫ് കണക്ക് 10-ൽ കൂടിയിട്ടുണ്ടോ?',
 cap_en='Once your staff count crosses 10, legal obligations increase for your business. ESIC and POSH committee become mandatory. Has your staff count crossed 10?',
 cap_mg='Staff 10 pe karinjaal ninge business-ikku niyamaparamaajumadukal koodum. ESIC and POSh committee birbhamamaanu. Ninge staff count 10-il kudiyyittundoo?')

duo('hxd048', 'tech_hire', 'B', 'classroom', 'അനുഭവം 5 വർഷം\nഎന്ത് ചെയ്തു എന്ന് ചോദിച്ചു\nഉത്തരം ഇല്ല', [('A', 'wide', 'ആദർശേ, റിസ്യൂമിൽ 5 വർഷം എക്സ്പീരിയൻസ് എന്ന് എഴുതിയിരിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, എന്ത് ചെയ്തു എന്ന് ചോദിച്ചാൽ മതിയാവില്ലേ?'), ('A', 'A', 'അവർ എന്ത് ചെയ്തു എന്ന് ചോദിക്കുക, എന്ത് ചെയ്യും എന്ന് അല്ല.'), ('V', 'wide', 'പ്രായോഗികമായ ചോദ്യങ്ങൾ മതി.')],
 'എന്ത് ചെയ്തു\nഎന്ന് മാത്രം ചോദിക്കൂ', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ഇന്റർവ്യൂവിൽ ഭാവിയിൽ എന്ത് ചെയ്യും എന്ന് ചോദിക്കുന്നത് അനുഭവം മനസ്സിലാക്കാൻ സഹായിക്കില്ല. അവർ മുമ്പ് എന്ത് ചെയ്തു എന്ന് ചോദിച്ചാൽ തന്നെ കഴിവ് മനസ്സിലാക്കാം. നിങ്ങളുടെ ഇന്റർവ്യൂ ചോദ്യങ്ങൾ എങ്ങനെയാണ്?',
 cap_en="Asking about future plans in an interview doesn't help verify past experience. Asking what they actually did reveals their real competence. How do you structure your interview questions?",
 cap_mg='Interview-il bhavithil enthen cheyum ennum chodikunathu anubhavam manasillakkan sahayikkilla. Avan muppu enthen cheythu ennum chodikkaal thannem kazhiv manasillakkam. Ninge interview questions engane?')

duo('hxd049', 'fixed_term', 'B', 'rooftop', '6 മാസം കോൺട്രാക്റ്റ്\nശമ്പളം കുറച്ചു കൊടുത്തു\nഇത് ഓ.കേ ആണോ?', [('A', 'wide', 'ശ്യാമേ, മത്സര സീസണിന് മാത്രം എടുത്തു. ശമ്പളം കുറച്ചു.'), ('V', 'V', 'ആര്യേ, അത് ശരിയാണോ? നിയമം അനുവദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഫിക്സഡ് ടേം ജോലിക്കും സമത്വം വേണം. ഗ്രാറ്റുവിറ്റിയും 1 വർഷത്തിന് ശേഷം.'), ('V', 'wide', 'കോൺട്രാക്റ്റെന്നാൽ കുറച്ചുകൊടുക്കാൻ കഴിയില്ല.')],
 'കോൺട്രാക്റ്റ് ജോലി\nശമ്പളം ഒരേപോലെ', topics.CTAS['hire'][0], theme='new',
 cap_ml='ഫിക്സഡ് ടേം ജോലി എടുക്കുമ്പോൾ ശമ്പളം കുറച്ചുകൊടുക്കാം എന്ന് പലരും കരുതുന്നു. നിയമപ്രകാരം സമത്വം വേണം. ഒരു വർഷം തികഞ്ഞാൽ ഗ്രാറ്റുവിറ്റി പോലും ലഭിക്കും. നിങ്ങളുടെ കോൺട്രാക്റ്റ് സമയ ശമ്പളം ശരിയാണോ?',
 cap_en='Many think fixed-term hires can be paid less. The law requires parity in pay and benefits. Gratuity is also due after one year. Is your contract salary compliant?',
 cap_mg='Fixed-term job edukkumbhil salary kuraaykodukaam ennum polru kuthunnu. Niyamaparam samatvam venam. One year tikinjaal gratuity pollum labhikkum. Ninge contract salary shariyaanoo?')

duo('hxd050', 'hiring_mistake', 'B', 'metro', 'ഓഫർ സ്വീകരിച്ചു\nദിവസം വന്നില്ല\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'കിരണേ, ഓഫർ സ്വീകരിച്ചു. ജോയിനിംഗ് ദിവസം ആൾ വന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഓഫർ പിൻവലിക്കാം? എന്ത് ചെയ്യണം?'), ('A', 'A', 'നിയമപരമായി എന്തെങ്കിലും ചെയ്യാൻ കഴിയില്ല. മതിയായ ഡോക്യുമെന്റ് ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'ഓഫർ ലെറ്ററിന്റെ സ്കോപ്പ് ക്ലിയർ ആക്കുക.')],
 'ഓഫർ ലെറ്റർ\nസ്കോപ്പ് ക്ലിയർ ആക്കൂ', topics.CTAS['hire'][1], theme='crm',
 cap_ml='ഓഫർ സ്വീകരിച്ച സ്റ്റാഫ് മാസ്റ്റർ ആയിയാൽ നിയമപരമായി എന്തെങ്കിലും ചെയ്യാൻ കഴിയില്ല. എന്നാൽ ഓഫർ ലെറ്ററിൽ ചുരുങ്ങിയത് മാനദണ്ഡങ്ങൾ വ്യക്തമാക്കിയിട്ടുണ്ടെങ്കിൽ അത് സഹായിക്കും. നിങ്ങളുടെ ഓഫർ ലെറ്ററിൽ മാനദണ്ഡങ്ങൾ ഉണ്ടോ?',
 cap_en="If an accepted offer drops, you can't legally force them. But a clear offer letter with terms helps protect you. Does your offer letter include clear terms?",
 cap_mg='Offer accepted staff master aayilaal niyamaparam enthenkilum cheyyaan kazhiyil. Ennaal offer letter-il churungiyathu manadandam vyakthamaakittyittundhenkil athu sahayikkum. Ninge offer letter-il manadandam undoo?')

duo('hxt051', 'first_employee', 'A', 'gym', '3 കാര്യം\nസ്റ്റാഫ് ഫയലിൽ\nആദ്യം ചേർക്കുക', [('A', 'wide', 'ജസ്റ്റിനേ, സ്റ്റാഫ് ഫയൽ തയ്യാറാക്കുമ്പോൾ 3 കാര്യം മറക്കരുത്.'), ('V', 'V', 'റിയാ, ഏതൊക്കെ? പറയൂ.'), ('A', 'A', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, പ്രോബേഷൻ നോട്ടീസ്, ഓൺബോർഡിംഗ് ഡോക്യുമെന്റ്.'), ('V', 'wide', 'ഫയൽ ക്ലീൻ ആയാൽ ഇഷ്യൂ കുറയും.')],
 'ഫയൽ ക്ലീൻ\nഇഷ്യൂ കുറയും', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ഏതെങ്കിലും തരത്തിലുള്ള പ്രശ്നങ്ങൾ ഉണ്ടായാൽ അന്ന് ഓർമ്മിക്കുന്നത് ഫയലുകളാണ്. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, പ്രോബേഷൻ നോട്ടീസ്, ഓൺബോർഡിംഗ് ഡോക്യുമെന്റ് എന്നിവ ഫയലിൽ ഉണ്ടെങ്കിൽ എളുപ്പമാകും. നിങ്ങളുടെ സ്റ്റാഫ് ഫയലിൽ ഇത് ഉണ്ടോ?',
 cap_en='When issues arise, your file is your best friend. Keeping the appointment letter, probation notice, and onboarding doc ready makes things easier. Are these in your staff file?',
 cap_mg='Ethenthal prashnangal undaayil annu ormnikkunathu files. Appointment letter, probation notice, onboarding doc file-il undhenkil eluppamaakum. Ninge staff file-il ithu undoo?')

