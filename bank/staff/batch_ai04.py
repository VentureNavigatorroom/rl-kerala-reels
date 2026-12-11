# staff: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad036', 'tech_team', 'B', 'gym', '50% നിയമം. ശമ്പളം', [('A', 'wide', 'ജസ്റ്റിനേ, അലോവൻസ് കൂടുതലാക്കി. ശമ്പളം കുറയ്ക്കുമെന്ന് കരുതി.'), ('V', 'V', 'റിയാ, എങ്ങനെ? നിയമം പറയുന്നത് എന്ത്?'), ('A', 'A', 'അടിസ്ഥാന ശമ്പളത്തിന്റെ 50% കഴിഞ്ഞ അലോവൻസ് വേറൊരു കണക്കിന് കൂടി കൂട്ടും.'), ('V', 'wide', 'ശമ്പള ഘടന ശ്രദ്ധിക്കണം. നിയമം വ്യക്തം.')],
 'ശമ്പള ഘടന\nശ്രദ്ധിക്കേണ്ടത്', topics.CTAS['staff'][0], theme='new',
 cap_ml='അലോവൻസ് അടിസ്ഥാന ശമ്പളത്തിന്റെ 50% കഴിഞ്ഞാൽ, അത് മറ്റു ചില കണക്കുകൾക്കായി കൂടി കണക്കാക്കും. ശമ്പള ഘടന ചുരുക്കത്തിൽ എഴുതുമ്പോൾ ഇത് ശ്രദ്ധിക്കണം. നിങ്ങളുടെ ശമ്പള ഘടന കൃത്യമാണോ?',
 cap_en='If allowances exceed 50% of basic pay, they are added back for certain wage calculations. Check your pay structure carefully when drafting. Is your pay structure correct?',
 cap_mg='Allowance basic pay-ku 50% kazhinna, ath mathu chil kanakkukal kayayi koodi kanakkakkum. Pay structure cheruthumbol ith shradhikkunum. Neeye pay structure krythamaano?')

duo('sad037', 'training_bond', 'B', 'home', 'ട്രെയിനിംഗ്. പോയാൽ പണം', [('A', 'wide', 'അരുണേ, ട്രെയിനഡ് സ്റ്റാഫർ പോയാൽ വലിയ തുക അടക്കണം എന്ന് എഴുതി.'), ('V', 'V', 'സ്നേഹേ, കോടതി അത് സ്വീകരിക്കുമോ?'), ('A', 'A', "സെക്ഷൻ 74 പ്രകാരം 'യുക്തിസഹമായ കോംപെൻസേഷൻ' മാത്രം തരും. യഥാർത്ഥ ചിലവ് മാത്രം."), ('V', 'wide', 'വലിയ തുക എഴുതിയോടേ ഫലം ഇല്ല.')],
 'യുക്തിസഹമായ\nകോംപെൻസേഷൻ മാത്രം', topics.CTAS['staff'][0], theme='faq',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ടിൽ വലിയ തുക എഴുതിയാൽ കോടതി അത് ഒഴിവാക്കും. സെക്ഷൻ 74 പ്രകാരം യഥാർത്ഥ ചിലവ് മാത്രം കോംപെൻസേഷൻ. നിങ്ങളുടെ ബോണ്ട് ക്ലോസ് യുക്തിസഹമാണോ?',
 cap_en='If you write a huge sum in a training bond, courts will reject it. Under Section 74, only actual costs are compensated. Is your bond clause reasonable?',
 cap_mg='Training bond-il valiy thuk ezhuthiyal court ath ozhivakkum. Section 74 prakaram yathartham chilav mattum compensation. Neeye bond clause yuktisahamaano?')

duo('sat038', 'first_hire', 'B', 'classroom', '3 കാര്യം: അപ്പോയിന്റ്മെന്റ് ലെറ്റർ', [('A', 'wide', 'ആദർശേ, അപ്പോയിന്റ്മെന്റ് ലെറ്റർ എഴുതുമ്പോൾ 3 കാര്യം നിർബന്ധം.'), ('V', 'V', 'നിമ്മീ, ഏതൊക്കെ? പറയൂ.'), ('A', 'A', '1. ജോലിയുടെ പേര്, റിപ്പോർട്ട് ചെയ്യുന്നവർ. 2. ശമ്പള ഘടന, 50% നിയമം. 3. IP ക്ലോസ്, നോൺ-സോളിസിറ്റേഷൻ.'), ('V', 'wide', 'ഇവ 3 കാര്യം ഇല്ലാതെ ലെറ്റർ അപൂർണ്ണം.')],
 '3 കാര്യം\nലെറ്ററിൽ നിർബന്ധം', topics.CTAS['staff'][1], theme='tip',
 cap_ml='അപ്പോയിന്റ്മെന്റ് ലെറ്റർ എഴുതുമ്പോൾ ഇവ 3 കാര്യം നിർബന്ധം: ജോലിയുടെ ഘടന, ശമ്പള ഘടന (50% നിയമം), IP ക്ലോസ്. നിങ്ങളുടെ ലെറ്ററിൽ ഇവ ഉണ്ടോ?',
 cap_en='When writing an appointment letter, these 3 are mandatory: job role, pay structure (50% rule), IP clause. Are these in your letter?',
 cap_mg='Appointment letter ezhuthumbol iv 3 karyam nirbhandham: job role, pay structure (50% rule), IP clause. Neeye letter-il iv undo?')

