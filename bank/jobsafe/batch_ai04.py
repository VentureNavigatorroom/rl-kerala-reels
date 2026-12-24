# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd033', 'employer_fix', 'A', 'office', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകാത്തത്\nബിസിനസിന് വലിയ\nപ്രശ്നമാകും', [('A', 'wide', 'രാഹുലേ, എല്ലാ ജീവനക്കാർക്കും നിയമനം നൽകുമ്പോൾ തന്നെ കത്ത് നൽകണം.'), ('V', 'V', 'നേഹ, റോൾ, സമയം, ശമ്പളം എന്നിവ അതിൽ വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'തൊഴിൽ നിയമങ്ങൾ അനുസരിച്ച് ഇത് നിർബന്ധമാണ്.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ സ്ഥാപനത്തിന്റെ വിശ്വാസ്യത ഉയരും.')],
 'കൃത്യമായ രേഖകൾ\nസ്ഥാപനത്തിന്റെ അടിത്തറ', topics.CTAS['jobsafe'][1], theme='crm',
 cap_ml='ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടത് നിയമപരമായ ആവശ്യമാണ്. റോൾ, ശമ്പളം, ജോലി സമയം എന്നിവ വ്യക്തമായി രേഖപ്പെടുത്തണം. സ്ഥാപനത്തിന്റെ സുരക്ഷിതത്വത്തിനായി ഇത് പാലിക്കുക.',
 cap_en='Issuing an appointment letter to every employee is a mandatory legal requirement. Ensure roles, working hours, and salary split are clearly stated. Keep your HR records transparent.',
 cap_mg='ഓരോ സ്റ്റാഫിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കുന്നത് വളരെ പ്രധാനമാണ്. റോളും ശമ്പളവും അതിൽ കൃത്യമായി എഴുതിയിരിക്കണം.')

duo('jsd034', 'job_seeker', 'B', 'library', 'കയ്യിൽ കിട്ടുന്ന ശമ്പളവും\nസിടിസിയും തമ്മിൽ\nവ്യത്യാസമുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ഓഫർ ലെറ്ററിൽ കാണുന്ന തുകയല്ല പലപ്പോഴും കയ്യിൽ കിട്ടുന്നത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അലവൻസുകളും പിഎഫ് കഴിച്ച് ബാക്കിയുള്ളതാണ് തുക.'), ('A', 'A', 'ശമ്പളത്തിന്റെ ഘടന ഒപ്പിടും മുമ്പ് പരിശോധിക്കണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ അറിയുന്നത് ഭാവിയിൽ ഗുണം ചെയ്യും.')],
 'ശമ്പള ഘടന\nനേരത്തെ അറിയുക', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ഓഫർ ലെറ്ററിലെ സിടിസിയും കയ്യിൽ കിട്ടുന്ന തുകയും തമ്മിൽ വ്യത്യാസമുണ്ടാകാം. അലവൻസുകളും പിഎഫ് വിവരങ്ങളും കൃത്യമായി പരിശോധിച്ച ശേഷം മാത്രം തീരുമാനമെടുക്കുക.',
 cap_en='Understand the difference between your total CTC and take-home pay. Check the salary components and deductions carefully before accepting any offer.',
 cap_mg='ഓഫർ ലെറ്ററിൽ പറയുന്ന തുകയാണോ കയ്യിൽ കിട്ടുക എന്ന് നോക്കണം. അലവൻസുകളും പിഎഫ് കഴിച്ച് കിട്ടുന്ന തുക പരിശോധിക്കുക.')

duo('jsd035', 'pf_missing', 'B', 'rooftop', 'പിഎഫ് പിടിച്ചെങ്കിലും\nപാസ്ബുക്കിൽ കാണുന്നില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിക്കാറുണ്ട്.'), ('V', 'V', 'ആര്യേ, എന്നാൽ അത് അക്കൗണ്ടിൽ കൃത്യമായി എത്തിയോ?'), ('A', 'A', 'യുഎഎൻ നമ്പറും പാസ്ബുക്കും ഓൺലൈനായി പരിശോധിക്കണം.'), ('V', 'wide', 'കുഴപ്പമുണ്ടെങ്കിൽ സ്ഥാപനത്തോട് രേഖാമൂലം ചോദിക്കാം.')],
 'പാസ്ബുക്ക് കൃത്യമായി\nപരിശോധിക്കുക', topics.CTAS['jobsafe'][1], theme='new',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചെടുക്കുന്നുണ്ടെങ്കിലും അത് നിങ്ങളുടെ പിഎഫ് പാസ്ബുക്കിൽ എത്തിയെന്ന് ഉറപ്പാക്കുക. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ യങ് നമ്പര്\u200d ഉപയോഗിച്ച് പരിശോധിക്കാം.',
 cap_en='Always verify if the PF deducted from your salary is deposited into your account. Check your passbook regularly using your UAN.',
 cap_mg='ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിക്കുന്നുണ്ടോ എന്ന് നോക്കണം. അത് പാസ്ബുക്കിൽ വന്നില്ലെങ്കിൽ സ്ഥാപനത്തോട് ചോദിക്കാം.')

duo('jsd036', 'fresher_offer', 'B', 'home', 'ജോലിക്ക് ചേരുമ്പോൾ\nഈ 4 സൂചനകൾ\nശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, ജോലിക്ക് പണം ആവശ്യപ്പെടുന്നത് വലിയൊരു സൂചനയാണ്.'), ('V', 'V', 'സ്നേഹേ, സ്ഥാപനത്തിന്റെ വിവരങ്ങൾ എളുപ്പത്തിൽ കണ്ടെത്താനാകണം.'), ('A', 'A', 'ഒറിജിനൽ സർട്ടിഫിക്കറ്റുകൾ രസീത് ഇല്ലാതെ നൽകരുത്.'), ('V', 'wide', 'അടിയന്തരമായി ഒപ്പിടാൻ സമ്മർദ്ദം ചെലുത്തരുത്.')],
 'തെറ്റായ സൂചനകൾ\nതിരിച്ചറിയുക', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='പുതിയ ജോലിക്ക് കയറുമ്പോൾ ചില കാര്യങ്ങളിൽ ജാഗ്രത വേണം. പണം ആവശ്യപ്പെടുകയോ ഒറിജിനൽ സർട്ടിഫിക്കറ്റുകൾ വാങ്ങി വെക്കുകയോ ചെയ്താൽ ശ്രദ്ധിക്കുക.',
 cap_en='Watch out for red flags when joining a new job, such as being asked for money or pressured to sign instantly without verification.',
 cap_mg='പുതിയ ജോലിക്ക് പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട ചില കാര്യങ്ങളുണ്ട്. പണം ആവശ്യപ്പെടുകയോ സർട്ടിഫിക്കറ്റ് പിടിച്ചു വെക്കുകയോ ചെയ്താൽ ജാഗ്രത പാലിക്കുക.')

