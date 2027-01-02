# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd066', 'employer_fix', 'A', 'office', 'ബേസിക് ശമ്പളം\nകുറച്ചു കാണിച്ചാൽ\nപിഎഫ് കുറയുമോ?', [('A', 'wide', 'രാഹുലേ, സർക്കാർ നിയമപ്രകാരം അലവൻസ് അമ്പതു ശതമാനത്തിൽ കൂടിയാൽ അത് വേജസിൽ കൂട്ടും.'), ('V', 'V', 'നേഹ, അപ്പൊ ബേസിക് ശമ്പളം കുറച്ചു കാണിക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇല്ല, അലവൻസ് പരിധിക്ക് മുകളിലായാൽ ആ തുക വീണ്ടും വേജസിൽ ചേർക്കണം.'), ('V', 'wide', 'ശമ്പള ഘടന ശരിയായി നൽകാൻ ലേബർ കോഡ് നിയമങ്ങൾ പാലിക്കണം.')],
 'ശമ്പള ഘടന\nശരിയായി ചെയ്യുക', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ബേസിക് ശമ്പളവും അലവൻസുകളും ശരിയായി ക്രമീകരിക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? ലേബർ കോഡ് നിയമങ്ങൾ അനുസരിച്ച് വേജസ് കണക്കാക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഇതുപോലെ കൂടുതൽ വിവരങ്ങൾക്ക് ഈ വീഡിയോ കാണുക.',
 cap_en='Do you know how to structure employee salaries correctly according to the rules? Let us check how allowances affect wage calculations under the labor codes. Watch this video for more compliance insights.',
 cap_mg='Salary structure ശരിയായി കൊടുക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. Labor code rules അനുസരിച്ച് allowances എങ്ങനെ കണക്കാക്കണം എന്ന് അറിയാൻ ഈ വീഡിയോ കാണുക.')

duo('jst068', 'fresher_offer', 'B', 'metro', '3 കാര്യം:\nഓഫർ ലെറ്ററിൽ\nനോക്കേണ്ടത്', [('A', 'wide', 'കിരണേ, പുതിയ ജോലിക്ക് കയറുമ്പോൾ ഓഫർ ലെറ്റർ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'അഞ്ജലീ, അതിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായും ഉള്ളത്?'), ('A', 'A', 'റോൾ, ശമ്പള വിവരങ്ങൾ, പ്രൊബേഷൻ കാലയളവ് എന്നിവ നോക്കണം.'), ('V', 'wide', 'നോട്ടീസ് പിരീഡും ബോണ്ട് വ്യവസ്ഥകളും വ്യക്തമായി വായിക്കുക.')],
 'വ്യവസ്ഥകൾ\nമനസ്സിലാക്കുക', topics.CTAS['jobsafe'][0], theme='tip',
 cap_ml='പുതിയ ജോലിക്ക് കയറുന്നതിന് മുൻപ് ഓഫർ ലെറ്ററിൽ ഏതൊക്കെ കാര്യങ്ങളാണ് പരിശോധിക്കേണ്ടത്? ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the three things you must check in an offer letter before joining a new job? Let us look at the key details like role, pay, and notice period. Send this to someone who needs to see it.',
 cap_mg='പുതിയ job-ൽ കയറുന്നതിന് മുൻപ് offer letter-ൽ നോക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? Role, salary, notice period എന്നിവ ശ്രദ്ധിക്കുക. ഇത് ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('jsd070', 'job_seeker', 'B', 'hospital', 'ഒറിജിനൽ\nസർട്ടിഫിക്കറ്റുകൾ\nനൽകുമ്പോൾ', [('A', 'wide', 'ജോസഫേ, സ്ഥാപനത്തിൽ ജോലിക്കായി സർട്ടിഫിക്കറ്റുകൾ നൽകി.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ അതിന് യാതൊന്നും രേഖയായി തന്നില്ലല്ലോ.'), ('A', 'A', 'ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങുമ്പോൾ രസീത് ചോദിക്കണം.'), ('V', 'wide', 'ഇത് ഭാവിയിലെ പ്രശനങ്ങളിൽ നിന്ന് സുരക്ഷ നൽകും.')],
 'രസീത്\nവാങ്ങുക', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='സ്ഥാപനങ്ങളിൽ ഒറിജിനൽ സർട്ടിഫിക്കറ്റുകൾ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? രസീത് ചോദിച്ചു വാങ്ങേണ്ടതിന്റെ പ്രാധാന്യം എന്താണെന്ന് നോക്കാം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Did you know what to keep in mind when submitting original certificates to an employer? Always ask for a written receipt to ensure safety. Share this information with others.',
 cap_mg='Company-യിൽ original certificates കൊടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? Written receipt വാങ്ങേണ്ടതിന്റെ ആവശ്യം എന്താണെന്ന് നോക്കാം. ഇത് ജോലികൾ നോക്കുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.')

toon('jsx08', 'employer_fix', 'B', {'A': 'ആരതി', 'B': 'അമ്മൂമ്മ'}, 'രാജി വെച്ച സ്റ്റാഫിന്\nശമ്പളം എപ്പോൾ\nനൽകണം?', [('A', 'അമ്മൂമ്മേ, നമ്മുടെ സ്ഥാപനത്തിൽ നിന്ന് രാജി വെച്ചുപോകുന്ന ജീവനക്കാരന് അവസാന ശമ്പളം എപ്പോഴാണ് നൽകേണ്ടത്?'), ('B', 'മോഹനേ, തൊഴിൽ നിയമപ്രകാരം രാജി വെച്ച് രണ്ട് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ കുടിശ്ശികയുള്ള ശമ്പളം നൽകണം.'), ('A', 'അടുത്ത മാസം നൽകിയാൽ പോരെ?'), ('B', 'അരുത്, രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം തീർപ്പാക്കുന്നത് ജീവനക്കാരുള്ള സ്ഥാപനങ്ങൾക്ക് പ്രധാനമാണ്.')],
 {'title': 'ശമ്പള തീർപ്പാക്കൽ', 'rows': [('രാജി സമയം', 'രണ്ട് പ്രവൃത്തി ദിവസം'), ('ശമ്പളം', 'ഉടൻ നൽകുക'), ('നിയമം', 'വേജ് കോഡ്')], 'total': ('സമയം', 'രണ്ട് ദിവസത്തിനകം')},
 ['രാജി വെക്കുന്ന ജീവനക്കാർക്ക് രണ്ട് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ ശമ്പളം നൽകണം.', 'കൃത്യസമയത്ത് തീർപ്പാക്കുന്നത് വഴി തർക്കങ്ങൾ ഒഴിവാക്കാം.'],
 'കൃത്യസമയത്ത് ശമ്പളം നൽകി\nസ്ഥാപനത്തിന്റെ വിശ്വാസ്യത\nകാക്കുക.', topics.CTAS['jobsafe'][1], mentor='B', series='ആരതിയുടെ ആദ്യ ഓഫർ', ep=8, next='അടുത്ത എപ്പിസോഡിൽ കാണാം', scene='office', theme='faq',
 cap_ml='ആരതിയുടെ ആദ്യ ഓഫർ, എപ്പിസോഡ് 8: രാജി വെച്ചുപോകുന്ന ജീവനക്കാർക്ക് എപ്പോഴാണ് ശമ്പളം നൽകേണ്ടത്? ഈ നിയമം അറിയാമോ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. പുതിയ അപ്ഡേറ്റുകൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en="Aarathy's First Offer, episode 8: When should an exiting employee be paid their final wages? Drop your questions in comments. Follow for more updates.",
 cap_mg='Aarathiyude Aadya Offer, episode 8: Raji vechu pokunna jeevankarukku eppozhanu sambalam nalkendathu. doubts comment cheyyu. Follow for next episode.')
