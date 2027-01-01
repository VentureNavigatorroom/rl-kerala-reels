# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd060', 'job_seeker', 'B', 'metro', 'ഓഫർ ലെറ്ററിൽ ബേസിക് ശമ്പളം നോക്കിയോ?', [('A', 'wide', 'കിരണേ, ഓഫർ ലെറ്ററിൽ വലിയൊരു സംഖ്യ കണ്ട ഉടൻ ഒപ്പിടരുത്.'), ('V', 'V', 'അഞ്ജലീ, ബേസിക് ശമ്പളം എത്രയെന്ന് പരിശോധിക്കുന്നത് വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'അലവൻസുകൾ കൂടുതലാണെങ്കിൽ നിയമപ്രകാരം കണക്കാക്കേണ്ടി വരും.'), ('V', 'wide', 'കയ്യിൽ കിട്ടുന്ന തുകയും സിടിസിയും കൃത്യമായി മനസ്സിലാക്കുക.')],
 'ഓഫർ ലെറ്റർ പരിശോധിക്കൂ\nകണക്കുകൾ അറിയൂ', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ഓഫർ ലെറ്റർ ലഭിക്കുമ്പോൾ ബേസിക് ശമ്പളവും മറ്റ് ഘടകങ്ങളും പരിശോധിക്കുന്നത് എങ്ങനെയാണ്? നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='Always check the basic salary breakdown in your offer letter carefully.',
 cap_mg='Offer letter labikkumbol basic sambalavum matra gatakangalum parisodhikkunnathu enganeyanu?')

duo('jsd062', 'bond_clause', 'B', 'library', 'ബോണ്ട് തുക മുഴുവൻ നൽകേണ്ടി വരുമോ?', [('A', 'wide', 'അനൂപേ, ജോലി വിട്ടുപോകുമ്പോൾ വലിയ ബോണ്ട് തുക ആവശ്യപ്പെടുന്നുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, യഥാർത്ഥ ട്രെയിനിങ് ചെലവുമായി ബന്ധപ്പെട്ടാകണം ബോണ്ട് തുക.'), ('A', 'A', 'തുക പിഴയായി ഈടാക്കുന്നത് നിയമപരമായി നിലനിൽക്കില്ല.'), ('V', 'wide', 'ഇക്കാര്യത്തിൽ കൃത്യമായ മാനദണ്ഡങ്ങൾ പാലിക്കേണ്ടതുണ്ട്.')],
 'നിയമങ്ങൾ അറിയൂ\nതർക്കങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ട്രെയിനിങ് ബോണ്ട് തുകയെക്കുറിച്ചുള്ള നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are your doubts regarding training bond amounts and rules?',
 cap_mg='Training bond thukayekkurichulla ningalude samshayangal enthokkeyanu?')

duo('jsd064', 'employer_fix', 'A', 'hospital', 'ശമ്പളം നൽകാൻ രണ്ട് ദിവസത്തെ സമയം', [('A', 'wide', 'ജോസഫേ, സ്ഥാപനം വിട്ടുപോകുന്ന ജീവനക്കാരന്റെ അന്തിമ ശമ്പളം എപ്പോൾ നൽകണം?'), ('V', 'V', 'ലക്ഷ്മീ, തൊഴിൽ നിയമപ്രകാരം രണ്ട് ദിവസത്തിനുള്ളിൽ നൽകേണ്ടതുണ്ട്.'), ('A', 'A', 'ഇത് കൃത്യസമയത്ത് നൽകിയില്ലെങ്കിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.'), ('V', 'wide', 'ഓൺബോർഡിംഗ് പോലെ എക്സിറ്റ് നടപടികളും വ്യവസ്ഥാപിതമാക്കണം.')],
 'കൃത്യത പാലിക്കാം\nവിശ്വാസം നിലനിർത്താം', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ജീവനക്കാരുടെ എക്സിറ്റ് നടപടികൾ കൈകാര്യം ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?',
 cap_en='What should be kept in mind while handling employee exit processes?',
 cap_mg='Jeevnakarkude exit nadapathikal kaykaryam cheyumbol enthokke ശ്രദ്ധikkam?')

duo('jst065', 'job_seeker', 'A', 'classroom', '3 കാര്യം: ജോലി മാറുന്നതിന് മുൻപ്\nശ്രദ്ധിക്കുക', [('A', 'wide', 'ആദർശേ, പുതിയ ജോലിക്ക് കയറുന്നതിന് മുൻപ് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വാങ്ങുക.'), ('V', 'V', 'നിമ്മീ, ശമ്പള ഘടനയും അലവൻസുകളും കൃത്യമായി മനസ്സിലാക്കുക.'), ('A', 'A', 'പിഎഫ് വിവരങ്ങളും യുഎൻ നമ്പറും ആദ്യമേ പരിശോധിക്കുക.'), ('V', 'wide', 'നിയമപരമായ എല്ലാ രേഖകളും കയ്യിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കുക.')],
 'ശരിയായ രേഖകൾ\nസുരക്ഷിതമായ ജോലി', topics.CTAS['jobsafe'][0], theme='tip',
 cap_ml='പുതിയ ജോലിക്ക് കയറുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='What are the important things to know when joining a new job? Comment below.',
 cap_mg='Puthiya jobukku kayrumbol arinjirikkanam pradhana karyangal enthokkeyanu? Comment cheyyu.')

toon('jsx06', 'bond_clause', 'B', {'A': 'ആരതി', 'B': 'അമ്മൂമ്മ'}, 'ട്രെയിനിംഗ് ബോണ്ട് തുക\nയഥാർത്ഥ ചിലവിന്\nമാത്രമാണോ?', [('A', 'അമ്മൂമ്മേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('B', 'മോളെ, യഥാർത്ഥ ട്രെയിനിംഗ് ചിലവുമായി ബന്ധപ്പെട്ടതായിരിക്കണം ബോണ്ട് തുക.'), ('A', 'അതായത് വെറുമൊരു പെനാൽറ്റി ആകാൻ പാടില്ലെന്നാണോ?'), ('B', 'തീർച്ചയായും, ന്യായമായ തുക മാത്രമേ അതിൽ ഉൾപ്പെടുത്താവൂ.')],
 {'title': 'ട്രെയിനിംഗ് ബോണ്ട്', 'rows': [('ചിലവ്', 'യഥാർത്ഥ തുക'), ('സ്വഭാവം', 'പെനാൽറ്റി അല്ല'), ('നിയമം', 'ന്യായമായത്')], 'total': ('ബോണ്ട്', 'വ്യക്തത വേണം')},
 ['ട്രെയിനിംഗ് ബോണ്ട് യഥാർത്ഥ ചിലവിന് മാത്രമാകണം.', 'അത് വെറുമൊരു പെനാൽറ്റി തുകയാകാൻ പാടില്ല.'],
 'വ്യക്തതയോടെ മാത്രം\nകരാറുകളിൽ ഒപ്പിടുക.', topics.CTAS['jobsafe'][0], mentor='B', series='ആരതിയുടെ ആദ്യ ഓഫർ', ep=6, next='അടുത്ത എപ്പിസോഡിൽ കാണാം', scene='office', theme='faq',
 cap_ml='ആരതിയുടെ ആദ്യ ഓഫർ, എപ്പിസോഡ് 6: ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുമ്പോൾ യഥാർത്ഥ ചിലവുകൾ മാത്രമാണോ എന്ന് പരിശോധിക്കുക. ഇത് സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nOFFERCHECK എന്ന് കമന്റ് ചെയ്യൂ.\n\nതുടർന്നുള്ള അപ്ഡേറ്റുകൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en='Aarathiyude Aadhy Offer, episode 6: Check if training bonds are tied to real training cost. Comment your questions below!\n\nComment OFFERCHECK.\n\nFollow for more updates.',
 cap_mg='Aarathiyude Aadhy Offer, episode 6: Training bond real training cost aano ennariyuka. Comment cheyyoo OFFERCHECK.')

