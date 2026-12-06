# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd066', 'agency_client', 'B', 'library', 'ക്ലയന്റ് തന്ന ഡാറ്റ പരസ്യമായി\nഇന്റർനെറ്റിൽ കിടക്കുന്നുണ്ടായിരുന്നു', [('A', 'wide', 'അനൂപേ, ഇത് രഹസ്യമാണെന്ന് പറഞ്ഞിരുന്നതല്ലേ.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പണ്ടേ പബ്ലിക് ആയതാണല്ലോ.'), ('A', 'A', 'പബ്ലിക് ആയ വിവരങ്ങൾ എൻഡിഎയിൽ വരില്ല.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും രഹസ്യമാകില്ല.')],
 'പബ്ലിക് ആയ കാര്യങ്ങൾക്ക്\nഎൻഡിഎ ബാധകമല്ല.', topics.CTAS['nda'][0], theme='crm',
 cap_ml='ഇന്റർനെറ്റിൽ ഉള്ള വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമാണോ?\nകൂടുതൽ അറിയാൻ എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Are publicly available details covered under NDA?\nComment NDA to learn more.',
 cap_mg='Public-il ulla vivarangalkk NDA badhakamano?\nComment NDA for details.')

duo('ndd067', 'freelancer_nda', 'A', 'rooftop', 'രണ്ട് പേർ മാത്രം അറിഞ്ഞ കാര്യം\nമറ്റൊരു കമ്പനി അറിഞ്ഞു', [('A', 'wide', 'ശ്യാമേ, നമ്മൾ ഒപ്പിട്ട കരാർ ലംഘിക്കപ്പെട്ടു.'), ('V', 'V', 'ആര്യേ, ഇനി കോടതിയിൽ പോകാൻ പറ്റുമോ?'), ('A', 'A', 'ഇഞ്ചങ്ഷൻ പോലുള്ള പരിഹാരങ്ങൾ ഉണ്ട്.'), ('V', 'wide', 'ശരിയായി തയ്യാറാക്കിയ കരാർ വേണം.')],
 'കരാർ ലംഘിച്ചാൽ\nകോടതിയെ സമീപിക്കാം.', topics.CTAS['nda'][1], theme='new',
 cap_ml='എൻഡിഎ ലംഘിക്കപ്പെട്ടാൽ എന്ത് നിയമപരമായ പരിഹാരങ്ങൾ ഉണ്ട്?\nസെക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What legal remedies are available if an NDA is breached?\nComment SECRET.',
 cap_mg='NDA langhikkappettal enthu niyama pariharangal und?\nComment SECRET.')

duo('ndd068', 'vendor_supplier', 'A', 'home', 'നമ്മുടെ സപ്ലയർ തന്ന രേഖയിൽ\nമുദ്രപ്പത്രം ഇല്ലായിരുന്നു', [('A', 'wide', 'അരുണേ, സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാതെ ഒപ്പിട്ടു.'), ('V', 'V', 'സ്നേഹേ, ഇത് കോടതിയിൽ നിൽക്കുമോ?'), ('A', 'A', 'സംസ്ഥാനത്തിന്റെ സ്റ്റാമ്പ് നിയമം വേണം.'), ('V', 'wide', 'നിയമപ്രകാരം സ്റ്റാമ്പ് ഒട്ടിക്കണം.')],
 'സ്റ്റാമ്പ് നിയമപ്രകാരം\nകരാർ ഉറപ്പുള്ളതാകണം.', topics.CTAS['nda'][0], theme='faq',
 cap_ml='സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാത്ത എൻഡിഎ കോടതിയിൽ നിലനിൽക്കുമോ?\nകൂടുതൽ അറിയാൻ എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Will an NDA without proper stamp paper hold up in court?\nComment NDA to know more.',
 cap_mg='Stamp paper illatha NDA court-il nilanilkkumo?\nComment NDA for details.')

duo('ndd069', 'founder_pitching', 'A', 'gym', 'ഒരു വർഷത്തേക്ക് മാത്രം വെച്ച\nഎൻഡിഎ കാലാവധി കഴിഞ്ഞു', [('A', 'wide', 'ജസ്റ്റിനേ, ഇനി രഹസ്യം സൂക്ഷിക്കേണ്ടതില്ലേ?'), ('V', 'V', 'റിയാ, കാലാവധി കരാറിൽ പറഞ്ഞിട്ടുണ്ടാകും.'), ('A', 'A', 'കൃത്യമായ ഡ്യൂറേഷൻ കൊടുക്കണം.'), ('V', 'wide', 'അതിന് ശേഷം നിയമം ബാധകമല്ല.')],
 'കരാറിലെ കാലാവധി\nശ്രദ്ധയോടെ എഴുതുക.', topics.CTAS['nda'][0], theme='new',
 cap_ml='എൻഡിഎ കരാറുകളിൽ കാലാവധി എത്ര നാളായിരിക്കണം?\nകൂടുതൽ അറിയാൻ എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What should be the ideal duration for an NDA?\nComment NDA to learn more.',
 cap_mg='NDA kararangalil kalavadhi ethra nalayirikkanam?\nComment NDA for details.')

toon('ndx12', 'vendor_supplier', 'B', {'A': 'ഹന്ന', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആൽബിൻ'}, 'കോടതിയിൽ എൻഡിഎ\nനടപ്പിലാക്കാൻ പറ്റുമോ?', [('A', 'അപ്പൂപ്പേ, എൻഡിഎ ലംഘിച്ചാൽ കോടതിയിൽ പോകാൻ പറ്റുമോ?'), ('B', 'ശരിയായി ഡ്രാഫ്റ്റ് ചെയ്ത് സ്റ്റാമ്പ് ചെയ്താൽ ഇന്ത്യയിൽ ഇത് നടപ്പിലാക്കാം.'), ('A', 'സ്റ്റാമ്പ് പേപ്പർ ഇല്ലെങ്കിൽ പ്രശ്നമാകുമോ?'), ('B', 'സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമം അനുസരിച്ച് സ്റ്റാമ്പ് ചെയ്യേണ്ടത് അത്യാവശ്യമാണ്.')],
 {'title': 'എൻഡിഎ സാധുത', 'rows': [('നടപ്പിലാക്കൽ', 'ഇന്ത്യയിൽ നിയമപരമാണ്'), ('ആവശ്യം', 'ശരിയായ സ്റ്റാമ്പിംഗ്'), ('പരിഹാരം', 'ഇഞ്ചങ്ഷൻ ഉത്തരവുകൾ')], 'total': ('നിയമം', 'കൃത്യമായ കരാർ പാലിക്കുക')},
 ['സംസ്ഥാന സ്റ്റാമ്പ് നിയമപ്രകാരം എൻഡിഎ സ്റ്റാമ്പ് ചെയ്തിരിക്കണം.', 'ഇത് പൊതുവായ വിവരം; നിങ്ങളുടെ കരാർ അറിയുന്ന ഒരാളെ കാണിക്കുക.'],
 'നിയമപരമായ കരാറുകൾ,\nബിസിനസിന് എന്നും സുരക്ഷ.', topics.CTAS['nda'][1], mentor='B', series='ഹന്നയുടെ ഡിസൈൻ ഏജൻസി', ep=12, next='ഏതൊക്കെ വിവരങ്ങൾ എൻഡിഎയിൽ ഒഴിവാക്കണം?', scene='office', theme='faq',
 cap_ml='ഹന്നയുടെ ഡിസൈൻ ഏജൻസി, എപ്പിസോഡ് 12: കോടതിയിൽ എൻഡിഎ എങ്ങനെയാണ് നടപ്പിലാക്കുന്നത്? സ്റ്റാമ്പ് നിയമങ്ങളുടെ പ്രാധാന്യം എന്താണ്? അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Hanna's Design Agency, episode 12: How is an NDA enforced in court? What is the importance of stamp laws? Follow so you don't miss the next episode!",
 cap_mg="Hanna's Design Agency, episode 12: Court-il NDA nadappilakkunnathu enganeyanu? Follow cheyyu!")

