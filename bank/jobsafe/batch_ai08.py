# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd050', 'employer_fix', 'A', 'office', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ ഇല്ലെങ്കിൽ\nകമ്പനിക്ക് പണികിട്ടും', [('A', 'wide', 'രാഹുലേ, എല്ലാ സ്റ്റാഫിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുന്നുണ്ടോ?'), ('V', 'V', 'നേഹ, ഇതുവരെ ആർക്കും നൽകിയിട്ടില്ല, എന്താണ് പ്രശ്നം?'), ('A', 'A', 'തൊഴിൽ നിയമപ്രകാരം ജോലി, ശമ്പളം, സമയം വ്യക്തമാക്കണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ സ്ഥാപനത്തിന്റെ സുരക്ഷിതത്വമാണ്.')],
 'വ്യക്തമായ രേഖകൾ\nസ്ഥാപനത്തിന് കരുത്ത്', topics.CTAS['jobsafe'][1], theme='crm',
 cap_ml='എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടത് നിയമപരമായി എത്രത്തോളം പ്രധാനമാണെന്ന് നോക്കൂ. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് പാലിക്കുന്നുണ്ടോ? സഹപ്രവർത്തകർക്ക് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='See why appointment letters are mandatory for every employee. Does your workplace follow this rule? Share this with your team members.',
 cap_mg='Ellaa jeevakaarkkum appointment letter nalkendathu niyamaparamaayi ethratholam pradhanamanennu nookku. Ningalude stapanathil ithu palikkunundo? Sahapravarthakarkkum ee vivaram pankuvekku.')

duo('jsd051', 'job_seeker', 'B', 'library', 'ജോലിക്ക് കയറുമ്പോൾ അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ ചോദിക്കണം', [('A', 'wide', 'അനൂപേ, ഓഫർ ലെറ്റർ കിട്ടി, ജോലിയിൽ പ്രവേശിക്കാൻ പോകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ശമ്പളവും ജോലി സമയവും അതിൽ വ്യക്തമാണോ?'), ('A', 'A', 'റോൾ, പ്രൊബേഷൻ, നോട്ടിസ് പിരിയഡ് എന്നിവ എഴുതി നൽകണം.'), ('V', 'wide', 'കൃത്യമായ വ്യവസ്ഥകൾ അറിയുന്നത് ഭാവിയിൽ ഗുണം ചെയ്യും.')],
 'വ്യവസ്ഥകൾ അറിയുക\nതൊഴിൽ സുരക്ഷിതമാക്കുക', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='പുതിയ ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ഏതൊക്കെ കാര്യങ്ങൾ പരിശോധിക്കണം? ഇത്തരം നിയമങ്ങൾ ജോലിക്കാർ അറിഞ്ഞിരിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='What details should you check in an appointment letter when joining a new job? See why knowing these rules helps. Send this to your friends.',
 cap_mg='Puthiya joliyil praveshikkumbol appointment letter-il ethokke karyangal parisohikkanam? Ithnuyama niyamangal jolikaar arinjirikkendathu eheneyennu nookku. Ee vivaram kootukaarkkum ayachukodukku.')

duo('jsd052', 'fresher_offer', 'A', 'rooftop', 'അലവൻസ് കൂട്ടിയാൽ പിഎഫ് കുറയുമോ?', [('A', 'wide', 'ശ്യാമേ, ശമ്പളത്തിലെ അലവൻസ് തുക അമ്പത് ശതമാനത്തിൽ കൂടുതലായാൽ?'), ('V', 'V', 'ആര്യേ, കൂടുതൽ തുക കയ്യിൽ കിട്ടുമല്ലോ, അതുകൊണ്ട് കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'അമ്പത് ശതമാനത്തിന് മുകളിലുള്ള തുക വേതനത്തോടൊപ്പം ചേർക്കും.'), ('V', 'wide', 'നിയമപരമായ കണക്കുകൾ കൃത്യമായി പാലിക്കുക.')],
 'ശമ്പള ഘടന\nകൃത്യമായി പാലിക്കുക', topics.CTAS['jobsafe'][1], theme='new',
 cap_ml='ശമ്പളത്തിലെ അലവൻസുകളും വേതന നിയമങ്ങളും എങ്ങനെയാണ് കണക്കാക്കുന്നത്? ഇത് സ്ഥാപനങ്ങളെയും ജീവനക്കാരെയും എങ്ങനെ ബാധിക്കുന്നു? സുഹൃത്തുക്കൾക്കായി ഇത് പങ്കുവെക്കൂ.',
 cap_en='How are allowances and wage rules calculated? See how this affects both workplaces and employees. Share this with your friends.',
 cap_mg='SambaLathile allowance-കളും vetahana niyamangalum eheneyaanu kanakkakkunnathu? Ithu stapanangaleyum jeevanakaaraleyum eheneye badikkunnathu? Suhruthukkalukkayi ithu pankuvekku.')

duo('jsd053', 'pf_missing', 'A', 'hospital', 'പിഎഫ് പാസ്ബുക്കിൽ പണം വന്നില്ലേ?', [('A', 'wide', 'ജോസഫേ, ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചു, പക്ഷേ പാസ്ബുക്കിൽ കാണാനില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എപ്പോൾ പരിശോധിക്കാൻ സാധിക്കും?'), ('A', 'A', 'യുഎഎൻ നമ്പറും ഉമാംഗ് ആപ്പും ഉപയോഗിച്ച് സ്റ്റാഫിന് നോക്കാം.'), ('V', 'wide', 'തടസ്സങ്ങൾ ഉണ്ടായാൽ പോർട്ടലിൽ പരാതി നൽകാം.')],
 'പാസ്ബുക്ക് പരിശോധന\nഉറപ്പാക്കുക', topics.CTAS['jobsafe'][1], theme='crm',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് പിടിച്ച പിഎഫ് തുക പാസ്ബുക്കിൽ എവിടെയാണെന്ന് നോക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ വിവരം ജോലി ചെയ്യുന്ന എല്ലാവർക്കും അയച്ചുകൊടുക്കൂ.',
 cap_en='Do you know how to check if your deducted PF amount reflects in the passbook? Send this useful information to working professionals.',
 cap_mg='SambaLathil ninnu pidicha PF thuka passbook-il evideyanennu nokkundathu eheneyennu ariyamo? Ee vivaram joli cheyyunna ellavarkkum ayachukodukku.')
