# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd064', 'first_employee', 'B', 'office', '12 സ്റ്റാഫുള്ള ഓഫീസിൽ ഒരാൾക്കും\nനിയമന ഉത്തരവില്ല', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ ആളെ എടുത്തപ്പോൾ മുതൽ കടലാസ് ഒന്നും വെച്ചില്ല.'), ('V', 'V', 'നേഹ, അതൊരു നിയമപ്രശ്നമായി മാറിയാലോ?'), ('A', 'A', 'ഇന്ത്യൻ ലേബർ കോഡ് അനുസരിച്ച് എല്ലാ ജീവനക്കാരനും എഴുതി തയ്യാറാക്കിയ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്.'), ('V', 'wide', 'നിയമം പാലിച്ചില്ലെങ്കിൽ വലിയ പിഴ വരാം.')],
 'നിയമപരമായ രേഖകൾ\nതുടക്കത്തിൽ തന്നെ നൽകുക', topics.CTAS['hire'][0], theme='crm',
 cap_ml='ഓഫീസിൽ നിയമന ഉത്തരവ് നൽകാത്തത് വലിയ പിഴയ്ക്ക് കാരണമാകാം. ഇത് നിങ്ങളുടെ ബിസിനസിനെ എങ്ങനെ ബാധിക്കും?',
 cap_en='Not giving appointment letters can lead to penalties. How does this affect your business?',
 cap_mg='Appointment letter kodukkathathu enna kuzhappam undakkum? Comment cheyyu.')

duo('hxt067', 'fixed_term', 'A', 'metro', '3 കാര്യം: ഫിക്സഡ് ടേം നിയമനം', [('A', 'wide', 'കിരണേ, കരാർ അടിസ്ഥാനത്തിൽ ആളെ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അഞ്ജലീ, ശമ്പളവും മറ്റ് ആനുകൂല്യങ്ങളും സ്ഥിര ജീവനക്കാർക്ക് തുല്യമായിരിക്കണം.'), ('A', 'A', 'ഒരു വർഷം കഴിഞ്ഞാൽ ഗ്രാറ്റുവിറ്റി നൽകേണ്ടി വരും.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള വ്യവസ്ഥകൾ കൃത്യമായി പാലിക്കുക.')],
 'കരാർ ജോലികളിൽ\nനിയമം പാലിക്കുക', topics.CTAS['hire'][1], theme='tip',
 cap_ml='ഫിക്സഡ് ടേം ജീവനക്കാരെ നിയമിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Important things to know when hiring fixed-term staff.',
 cap_mg='Fixed term hiring cheyyumbol ariyendathu enthu? Comment cheyyu.')

duo('hxd070', 'shop_staff', 'A', 'library', 'കടയിൽ പത്ത് സ്റ്റാഫ് തികഞ്ഞാൽ എന്ത്\nവേണം?', [('A', 'wide', 'അനൂപേ, പത്താമത്തെ ആൾ ജോയിൻ ചെയ്തപ്പോൾ രജിസ്ട്രേഷനുകൾ മാറി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ എന്തൊക്കെയാണ് ബാധ്യതകൾ?'), ('A', 'A', 'പത്തോ അതിലധികമോ ജീവനക്കാർ ആയാൽ ESIC ഉം POSH കമ്മിറ്റിയും നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇരുപതിന് മുകളിൽ ആയാൽ EPF കൂടി ബാധകമാകും.')],
 'സ്റ്റാഫ് കൂടുമ്പോൾ\nനിയമങ്ങളും മാറും', topics.CTAS['hire'][0], theme='new',
 cap_ml='കടയിൽ ജീവനക്കാരുടെ എണ്ണം കൂടുമ്പോൾ എടുക്കേണ്ട ലൈസൻസുകളും രജിസ്ട്രേഷനുകളും.',
 cap_en='Registrations needed as your staff count grows.',
 cap_mg='Staff ennam koodumbol enna rules aanu? Comment cheyyu. ഈ വീഡിയോ സ്റ്റാഫ് നിയമനം നടത്തുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

toon('hxx15', 'first_employee', 'B', {'A': 'നിഖിൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആര്യ'}, 'ഫിക്സഡ്‑ടേം നിയമനത്തിൽ\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?', [('A', 'അപ്പൂപ്പേ, ഒരു വർഷത്തേക്ക് ഫിക്സഡ്‑ടേം സ്റ്റാഫിനെ എടുത്തു.'), ('B', 'മോളെ, ശമ്പളത്തിലും ആനുകൂല്യങ്ങളിലും സ്ഥിര ജീവനക്കാരോട് തുല്യത വേണം.'), ('A', 'അത് നിർബന്ധമാണോ?'), ('B', 'തീർച്ചയായും, ഒപ്പം ഒരു വർഷം പൂർത്തിയായാൽ ഗ്രാറ്റുവിറ്റിക്കും അർഹതയുണ്ട്.')],
 {'title': 'ഫിക്സഡ് ടേം നിയമനം', 'rows': [('ആനുകൂല്യങ്ങൾ', 'തുല്യത പാലിക്കുക'), ('ഗ്രാറ്റുവിറ്റി', 'ഒരു വർഷത്തിന് ശേഷം'), ('നിയമം', 'ലേബർ കോഡ് വ്യവസ്ഥകൾ')], 'total': ('ശ്രദ്ധിക്കുക', 'തുല്യ പരിഗണന')},
 ['ശമ്പളത്തിലും ആനുകൂല്യങ്ങളിലും സ്ഥിര ജീവനക്കാരോട് തുല്യത നൽകുക.', 'ഒരു വർഷം പൂർത്തിയായാൽ ഫിക്സഡ്‑ടേം ജീവനക്കാർക്കും ഗ്രാറ്റുവിറ്റി നൽകുക.'],
 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക,\nസ്ഥാപനം സുരക്ഷിതമായി വളർത്തുക.', topics.CTAS['hire'][0], mentor='B', series='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്', ep=15, next='അടുത്ത ബിസിനസ് പാഠം എന്താണ്?', scene='office', theme='faq',
 cap_ml='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്, എപ്പിസോഡ് 15: ഫിക്സഡ്‑ടേം നിയമനം നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ശമ്പളത്തിലും ആനുകൂല്യങ്ങളിലും സ്ഥിര ജീവനക്കാരോട് തുല്യത പാലിക്കണം. ഒരു വർഷം തികഞ്ഞാൽ ഗ്രാറ്റുവിറ്റിയും നൽകേണ്ടതുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Nikhil's First Staff, episode 15: What to keep in mind during fixed-term hiring? Maintain parity in pay and benefits with regular employees, and provide gratuity after one year. Comment your questions and follow for more.",
 cap_mg='Nikhilinte adhyスタッフ, episode 15: Fixed-term staff employmentil shradhikkendathu enthennu nokkaam. Parity and gratuity rules ariyuka. Comment cheyyoo, follow cheyyoo.')

toon('hxx16', 'shop_staff', 'B', {'A': 'നിഖിൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആര്യ'}, 'സെയിൽസ് ജീവനക്കാരന്\nലിംഗവിവേചനം പാടില്ല', [('A', 'അപ്പൂപ്പേ, കടയിലെ സെയിൽസ് ജോലിക്ക് പുരുഷന്മാരെ മാത്രം മതിയെന്ന് പരസ്യം കൊടുക്കാമോ?'), ('B', 'അത് പാടില്ല നിഖിലെ, ലേബർ കോഡ് അനുസരിച്ച് നിയമനത്തിൽ ലിംഗവിവേചനം പാടില്ല.'), ('A', 'ശമ്പളത്തിന്റെ കാര്യത്തിലോ?'), ('B', 'ഒരേ ജോലിക്ക് സ്ത്രീപുരുഷ ഭേദമില്ലാതെ ഒരേ ശമ്പളം തന്നെ നൽകണം.')],
 {'title': 'നിയമനവും ശമ്പളവും', 'rows': [('പരസ്യം', 'ലിംഗവിവേചനം പാടില്ല'), ('ശമ്പളം', 'ഒരേ ജോലിക്ക് തുല്യ വേതനം'), ('നിയമം', 'ലേബർ കോഡ് വ്യവസ്ഥകൾ')], 'total': ('പ്രധാന പാഠം', 'തുല്യ അവസരം')},
 ['നിയമന പരസ്യങ്ങളിൽ ലിംഗവിവേചനം കാണിക്കാതിരിക്കുക.', 'ഒരേ ജോലി ചെയ്യുന്ന ജീവനക്കാർക്ക് തുല്യ വേതനം ഉറപ്പാക്കുക.'],
 'തുല്യത പാലിച്ചു മുന്നോട്ട്\nപോവുക, ബിസിനസ് വിജയകരമായി\nനടത്തുക.', topics.CTAS['hire'][1], mentor='B', series='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്', ep=16, next='അടുത്ത ബിസിനസ് പാഠം എന്താണ്?', scene='office', theme='faq',
 cap_ml='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്, എപ്പിസോഡ് 16: ജീവനക്കാരെ നിയമിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന നിയമങ്ങൾ എന്തൊക്കെയാണ്? നിയമന പരസ്യങ്ങളിൽ ലിംഗവിവേചനം പാടില്ല. ഒരേ ജോലിക്ക് സ്ത്രീപുരുഷ ഭേദമില്ലാതെ ഒരേ വേതനം തന്നെ നൽകണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Nikhil's First Staff, episode 16: Key rules while hiring staff! No gender discrimination in recruitment ads, and equal wages for the same work. Comment your questions and follow for more.",
 cap_mg='Nikhilinte adhy staff, episode 16: Jeevanakkare niyamikumpol gender discrimination paadilla. Same workkinu equal pay nalkuka. Comment cheyyoo, follow cheyyoo.')

desk('hxk003', 'fixed_term', 'A', 'കരാർ ജോലിക്ക്\nസമത്വം വേണോ?', [('W', 'wide', 'അഖിൽ ഫിക്സഡ് ടേം ജീവനക്കാരനെ എടുത്തു. ശമ്പളത്തിലും ആനുകൂല്യങ്ങളിലും സമത്വം വേണോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് തുല്യമായ ആനുകൂല്യങ്ങൾ നൽകണം.'), ('W', 'close', 'അതൊരു പുതിയ നിയമമാണോ?'), ('K', 'panel:scale', 'അതെ, ലേബർ കോഡ് പ്രകാരം സ്ഥിര ജീവനക്കാരെ പോലെ തന്നെ കാണണം.'), ('K', 'panel:tick', 'ഒരു വർഷത്തിന് ശേഷം ഗ്രാറ്റുവിറ്റിയും നൽകേണ്ടി വരും.'), ('W', 'wide', 'ഞാൻ അത് കണക്കുകൂട്ടിയില്ല.'), ('K', 'close', 'കരാർ ജോലിക്കാർക്കും കൃത്യമായ ആനുകൂല്യങ്ങൾ നൽകുക.'), ('K', 'panel:shield', 'നിയമപരമായ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.'), ('W', 'gag:shake', 'ഇതുവരെ ശ്രദ്ധിച്ചില്ല.'), ('K', 'react:smile', 'ഇപ്പോൾ തിരുത്താമല്ലോ.'), ('W', 'close', 'തീർച്ചയായും മാറ്റങ്ങൾ വരുത്താം.')],
 'ഫിക്സഡ് ടേം ജോലി\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['hire'][0], example='അഖിൽ', theme='faq', opener='calendar',
 cap_ml='ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് സ്ഥിര ജീവനക്കാരോട് തുല്യമായ ആനുകൂല്യങ്ങളും ഗ്രാറ്റുവിറ്റിയും നൽകണം.',
 cap_en='Fixed term employees must get parity in pay and benefits under labour codes.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

