# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyt068', 'salary_split', 'A', 'library', '3 കാര്യം: ശമ്പള ഘടന ശരിയാക്കാൻ', [('A', 'wide', 'അനൂപേ, ബേസിക് ശമ്പളവും അലവൻസുകളും കൃത്യമായി വേർതിരിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അലവൻസ് തുക അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'അമ്പത് ശതമാനത്തിൽ കൂടിയ തുക വീണ്ടും വേതനത്തോടൊപ്പം കൂട്ടും.'), ('V', 'wide', 'ശമ്പളം നിശ്ചയിക്കുമ്പോൾ ലേബർ കോഡ് നിയമങ്ങൾ നോക്കുക.')],
 'ശമ്പള ഘടന മാറ്റുമ്പോൾ\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പള ഘടനയിൽ അലവൻസുകൾ കണക്കാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='How allowances affect salary structures under the current labour codes.',
 cap_mg='Salary structure set cheyyumbol allowances engane kanakkanam ennu nokku.')

toon('pyx13', 'salary_split', 'B', {'A': 'ലിജോ', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'അലവൻസ് അമ്പതിൽ\nകൂടുതലായാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'അമ്മൂമ്മേ, ശമ്പളത്തിലെ അലവൻസ് അമ്പതിൽ കൂടുതലായാൽ എന്ത് സംഭവിക്കും?'), ('B', 'അനഘേ, അമ്പത് ശതമാനത്തിന് മുകളിലുള്ള അലവൻസുകൾ വേതനത്തോടൊപ്പം വീണ്ടും കൂട്ടും.'), ('A', 'അത് നിയമം ആണോ?'), ('B', 'അതെ, ലേബർ കോഡുകൾ പ്രകാരം അത് കർശനമാണ്.')],
 {'title': 'ശമ്പള ഘടന', 'rows': [('അലവൻസ്', 'അമ്പത് ശതമാനം'), ('നടപടി', 'വേതനത്തോടൊപ്പം കൂട്ടും'), ('നിയമം', 'ലേബർ കോഡ്')], 'total': ('ശ്രദ്ധിക്കുക', 'നിയമപരമായി')},
 ['അമ്പത് ശതമാനത്തിന് മുകളിലുള്ള അലവൻസുകൾ വേതനത്തോടൊപ്പം കൂട്ടും.', 'ലേബർ കോഡുകൾ കൃത്യമായി പാലിക്കുക.'],
 'ശമ്പളം നൽകും മുൻപ് നിയമങ്ങൾ\nപരിശോധിക്കുക. സ്ഥാപനത്തിന്റെ\nഭാവി സുരക്ഷിതമാക്കുക.', topics.CTAS['pay'][1], mentor='B', series='ലിജോയുടെ ബേക്കറി', ep=13, next='അടുത്ത നിയമം', scene='shop', theme='faq',
 cap_ml='ലിജോയുടെ ബേക്കറി, എപ്പിസോഡ് 13: ശമ്പളത്തിലെ അലവൻസ് അമ്പതിൽ കൂടുതലായാൽ എന്ത് സംഭവിക്കും എന്ന് അമ്മൂമ്മ വിശദീകരിക്കുന്നു. ഇത് എല്ലാ ഉടമകളും അറിഞ്ഞിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതെ കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Lijoyude Bakery, episode 13: Ammumma explains what happens when allowances exceed fifty percent. Every owner must know this. Comment your questions below, and we will make a reel for the best ones. Follow so you do not miss the next episode.',
 cap_mg='Lijoyude Bakery, episode 13: Allowance fifty percent koodiyalulla niyamam. Follow cheyyuka.')

