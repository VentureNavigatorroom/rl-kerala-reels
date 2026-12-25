# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd042', 'employer_fix', 'B', 'office', '12 സ്റ്റാഫുകൾ. ഒരാൾക്കും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ ഇല്ല!', [('A', 'wide', 'രാഹുലേ, 12 സ്റ്റാഫുകൾ. ഒരാൾക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ ഇല്ല!'), ('V', 'V', 'നേഹ, അത് വലിയൊരു പ്രശ്നമല്ലേ?'), ('A', 'A', 'ലേബർ കോഡ് പ്രകാരം റോൾ, ശമ്പളം, സമയം എന്നിവ വ്യക്തമാക്കുന്ന കത്ത് എല്ലാ ജീവനക്കാർക്കും നൽകണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ സ്ഥാപനത്തിന്റെ സുരക്ഷിതത്വത്തിന് ഉറപ്പാണ്.')],
 'എല്ലാ സ്റ്റാഫിനും\nനൽകുക ലെറ്റർ', topics.CTAS['jobsafe'][1], theme='crm',
 cap_ml='ഓഫീസിലെ എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുന്നുണ്ടോ? ലേബർ കോഡ് അനുസരിച്ച് ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് പാലിക്കുന്നുണ്ടോ?',
 cap_en='Are appointment letters given to all employees? Learn the labour code rules for your business.',
 cap_mg='Office-il ellarum appointment letter kodukkunundo? Labour code rules enthanu?')

duo('jsd043', 'job_seeker', 'A', 'library', 'ഓഫർ ലെറ്ററിൽ ശമ്പളം കണ്ടു. പക്ഷേ\nബേസിക് എത്ര?', [('A', 'wide', 'അനൂപേ, ഓഫർ ലെറ്ററിൽ ശമ്പളം കണ്ടു. പക്ഷേ ബേസിക് എത്ര?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് എങ്ങനെ മനസ്സിലാക്കും?'), ('A', 'A', 'അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടുതൽ ആണെങ്കിൽ അത് വേജസിലേക്ക് മാറ്റും.'), ('V', 'wide', 'ശമ്പളം പരിശോധിക്കുമ്പോൾ ബേസിക് തുക കൃത്യമായി നോക്കുക.')],
 'ശമ്പളത്തിലെ ബേസിക്\nതുക പരിശോധിക്കൂ', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ഓഫർ ലെറ്റർ കിട്ടുമ്പോൾ സിടിസി മാത്രമല്ല, ബേസിക് ശമ്പളവും അലവൻസുകളും കൃത്യമായി പരിശോധിക്കുക. ഇക്കാര്യത്തിൽ നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Check the basic pay and allowances split in your offer letter carefully before joining.',
 cap_mg='Offer letter kittumbol basic pay mathram alla, allowances koodi check cheyyuka.')

duo('jsd044', 'pf_missing', 'A', 'rooftop', 'ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചു.\nപക്ഷേ പാസ്ബുക്കിൽ ഇല്ല!', [('A', 'wide', 'ശ്യാമേ, ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചു. പക്ഷേ പാസ്ബുക്കിൽ ഇല്ല!'), ('V', 'V', 'ആര്യേ, ഇത് എന്തുകൊണ്ട് സംഭവിക്കുന്നു?'), ('A', 'A', 'പിഎഫ് പിടിക്കുന്ന സ്ഥാപനങ്ങൾ അത് കൃത്യമായി അടയ്ക്കണം.'), ('V', 'wide', 'ഇപിഎഫ്ഒ പാസ്ബുക്കിൽ നിങ്ങളുടെ യുഎൻ ഉപയോഗിച്ച് സ്റ്റാറ്റസ് പരിശോധിക്കാം.')],
 'പാസ്ബുക്കിൽ നോക്കൂ\nസ്റ്റാറ്റസ് അറിയാൻ', topics.CTAS['jobsafe'][1], theme='new',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചിട്ടുണ്ടോ എന്ന് പാസ്ബുക്കിൽ നോക്കാറുണ്ടോ? തുക കൃത്യമായി അടയ്ക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='Check your PF passbook to ensure your deducted amounts are deposited correctly.',
 cap_mg='PF passbookil amount check cheyyuka. Athu correct aayi deposit cheyyunundo?')

duo('jsd045', 'bond_clause', 'B', 'classroom', 'ജോലി വിട്ടുപോയാൽ മുഴുവൻ ബോണ്ട്\nതുകയും നൽകേണ്ടി വരുമോ?', [('A', 'wide', 'ആദർശേ, ജോലി വിട്ടുപോയാൽ മുഴുവൻ ബോണ്ട് തുകയും നൽകേണ്ടി വരുമോ?'), ('V', 'V', 'നിമ്മീ, അത് നിയമപരമാണോ?'), ('A', 'A', 'യഥാർത്ഥ ട്രെയിനിങ് ചെലവിന് തുല്യമായ തുക മാത്രമെ ബോണ്ടിൽ ഈടാക്കാൻ കഴിയൂ.'), ('V', 'wide', 'ഭീമമായ തുക പിഴയായി ഈടാക്കുന്നത് നിയമപരമായി നിലനിൽക്കില്ല.')],
 'ബോണ്ട് നിയമങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ട്രെയിനിങ് ബോണ്ട് വ്യവസ്ഥകളിൽ ഏതൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്? യഥാർത്ഥ ചെലവും പിഴയും തമ്മിലുള്ള വ്യത്യാസം അറിയാമോ?',
 cap_en='Understand training bond rules and actual training costs versus heavy penalties.',
 cap_mg='Training bond rules enthanu? Actual costum penaltyum thammilulla vyathyasam ariyamo?')

duo('jsd046', 'employer_fix', 'B', 'hospital', 'സ്റ്റാഫ് രാജി വെച്ചു. അവസാന ശമ്പളം\nഎപ്പോഴാണ് നൽകേണ്ടത്?', [('A', 'wide', 'ജോസഫേ, സ്റ്റാഫ് രാജി വെച്ചു. അവസാന ശമ്പളം എപ്പോഴാണ് നൽകേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, കൃത്യമായ ദിവസം ഏതാണ്?'), ('A', 'A', 'വേജസ് കോഡ് പ്രകാരം ജോലി അവസാനിപ്പിച്ച് രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം ശമ്പളം നൽകണം.'), ('V', 'wide', 'ഈ നിയമം എല്ലാ സ്ഥാപനങ്ങളും പാലിക്കേണ്ടതാണ്.')],
 'രണ്ട് ദിവസത്തിനകം\nശമ്പളം നൽകുക', topics.CTAS['jobsafe'][1], theme='faq',
 cap_ml='ജീവനക്കാർ ജോലി വിടുമ്പോൾ അവസാന ശമ്പള തീർപ്പാക്കൽ എത്ര ദിവസത്തിനകം നടത്തണം? നിയമപ്രകാരം ഉള്ള സമയം അറിയാമോ?',
 cap_en='Learn the legal timeline for final salary settlement when an employee exits.',
 cap_mg='Employee exit cheyyumbol final salary settlement ethra divasathinakam cheyyanam?')

duo('jst047', 'fresher_offer', 'A', 'metro', '3 കാര്യം: ജോലിക്ക് കയറുമ്പോൾ\nഅറിഞ്ഞിരിക്കേണ്ടത്', [('A', 'wide', 'കിരണേ, 3 കാര്യം: ജോലിക്ക് കയറുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ടത്'), ('V', 'V', 'അഞ്ജലീ, ഇവ എന്തൊക്കെയാണ്?'), ('A', 'A', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, കൃത്യമായ ശമ്പള വിവരങ്ങൾ, ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങുമ്പോൾ രസീത്.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ ആദ്യം തന്നെ പരിശോധിക്കുക.')],
 'സുരക്ഷിതമായി തുടരാൻ\nഈ മൂന്ന് കാര്യം', topics.CTAS['jobsafe'][0], theme='tip',
 cap_ml='പുതിയ ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='Three key things to check when starting a new job. Send this video to your friend.',
 cap_mg='Puthiya joliyil praveshikkumbol arinjirikkanam ee moonu karyangal. Ee video koottukaranu ayakkoo.')

duo('jsd048', 'job_seeker', 'A', 'home', 'ജോലി കിട്ടാൻ ആദ്യം പണം\nഅടയ്ക്കണമെന്ന് പറഞ്ഞാൽ?', [('A', 'wide', 'അരുണേ, ജോലി കിട്ടാൻ ആദ്യം പണം അടയ്ക്കണമെന്ന് പറഞ്ഞാൽ?'), ('V', 'V', 'സ്നേഹേ, അത് അംഗീകരിക്കാമോ?'), ('A', 'A', 'ജോലിക്കായി പണം ചോദിക്കുന്നത് വ്യക്തമായ ഒരു റെഡ് ഫ്ലാഗ് ആണ്.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ വിവരങ്ങൾ കൃത്യമായി പരിശോധിച്ച ശേഷം മാത്രം മുന്നോട്ട് പോവുക.')],
 'പണം ചോദിച്ചാൽ\nസൂക്ഷിക്കുക', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='ജോലി വാഗ്ദാനം ചെയ്ത് പണം ആവശ്യപ്പെടുന്ന തട്ടിപ്പുകളെ കുറിച്ച് അറിയാമോ? ഈ വീഡിയോ ഗൾഫിൽ ജോലി നോക്കുന്ന നിങ്ങളുടെ സഹോദരന് അയക്കൂ.',
 cap_en='Beware of job offers asking for money upfront. Send this video to your brother in the Gulf.',
 cap_mg='Joli offer cheythu panam avashyappeduva thattippukal sradhikkuka. Ee video Gulf-il ulla sahodaranu ayakkoo.')

toon('jsx05', 'employer_fix', 'B', {'A': 'ആരതി', 'B': 'അമ്മൂമ്മ'}, 'ഒറിജിനൽ സർട്ടിഫിക്കറ്റ്\nവാങ്ങി വെക്കുമ്പോൾ\nശ്രദ്ധിക്കുക', [('A', 'അമ്മൂമ്മേ, ജോലിക്കാർ സർട്ടിഫിക്കറ്റ് തരുമ്പോൾ എന്താണ് ചെയ്യേണ്ടത്?'), ('B', 'ആരതേ, ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങുമ്പോൾ എഴുതി നൽകിയ രസീത് നൽകണം.'), ('A', 'അത് എന്തിനാണ് അമ്മൂമ്മേ?'), ('B', 'രസീത് ഇല്ലെങ്കിൽ പിന്നീട് വലിയ തർക്കങ്ങൾക്ക് അത് കാരണമാകും.')],
 {'title': 'സർട്ടിഫിക്കറ്റ് സൂക്ഷിക്കാൻ', 'rows': [('ഓഹരി', 'സർട്ടിഫിക്കറ്റ്'), ('ഉറപ്പ്', 'ലിഖിത രസീത്'), ('സൂക്ഷ്മത', 'തർക്കങ്ങൾ ഒഴിവാക്കാം')], 'total': ('നിയമം', 'രസീത് നൽകുക')},
 ['ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങുമ്പോൾ രസീത് നൽകുക.', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ രേഖകൾ സൂക്ഷിക്കുക.'],
 'സർട്ടിഫിക്കറ്റ്\nസൂക്ഷിക്കുമ്പോൾ രസീത് നൽകാൻ\nമറക്കരുത്.', topics.CTAS['jobsafe'][0], mentor='B', series='ആരതിയുടെ ആദ്യ ഓഫർ', ep=5, next='അടുത്ത എപ്പിസോഡിൽ കാണാം', scene='office', theme='faq',
 cap_ml='ആരതിയുടെ ആദ്യ ഓഫർ, എപ്പിസോഡ് 5: ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങുമ്പോൾ എഴുതി നൽകിയ രസീത് നൽകാൻ ശ്രദ്ധിക്കുക. ഇത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ഫോളോ ചെയ്യുക!',
 cap_en="Aarathy's First Offer, episode 5: Always provide a written receipt when keeping original certificates. Follow for more!",
 cap_mg='Aarathyude Aadya Offer, episode 5: Original certificates vangumbol ezhuthi nalkiya raseed nalkuka. Follow cheyyuka!')

