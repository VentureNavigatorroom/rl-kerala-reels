# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd173', 'founder_pitching', 'A', 'office', 'ഇൻവെസ്റ്റർ NDA ഒപ്പിടാൻ\nമടിക്കുന്നുവോ?', [('A', 'wide', 'രാഹുലേ, പിച്ച് ചെയ്യുന്ന സമയത്ത് ഇൻവെസ്റ്റർ എൻഡിഎ ഒപ്പിടാൻ തയ്യാറാകില്ല.'), ('V', 'V', 'നേഹ, അത് എന്തുകൊണ്ടാണ് അങ്ങനെ?'), ('A', 'A', 'നിരവധി പ്രൊപ്പോസലുകൾ നോക്കുന്നതിനാൽ അവർ സാധാരണ ഒപ്പിടാറില്ല.'), ('V', 'wide', 'ആശയങ്ങൾ പങ്കുവെക്കുമ്പോൾ വിശ്വസ്തതയാണ് പ്രധാനം.')],
 'വിശ്വസ്തതയാണ് പ്രധാനം\nതുടക്കത്തിൽ ശ്രദ്ധിക്കുക', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർ എൻഡിഎ ഒപ്പിടാത്തത് എന്തുകൊണ്ടാണെന്ന് അറിയാമോ? ഈ വീഡിയോ കാണൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Why investors often refuse to sign an NDA during early pitches. Watch to know more. Drop your questions in comments.',
 cap_mg='Investors NDA oppikkarathathu enthennu ariyamo? ee video kaanu. Ningalude sanchayangal comment cheyyoo.')

duo('ndt175', 'freelancer_nda', 'B', 'rooftop', '3 കാര്യം: ഫ്രീലാൻസർ എൻഡിഎ\nഒപ്പിടുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ക്ലയന്റുമായി വർക്ക് ചെയ്യുമ്പോൾ എൻഡിഎ നിർബന്ധമാണ്.'), ('V', 'V', 'ആര്യേ, എന്തൊക്കെയാണ് അതിൽ ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം ചേർക്കണം.'), ('V', 'wide', 'കാലാവധിയും ലംഘിച്ചാൽ ഉള്ള നടപടിയും എഴുതണം.')],
 'കൃത്യമായ വിവരങ്ങൾ\nകരാറിൽ വേണം', topics.CTAS['nda'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ എൻഡിഎ ഒപ്പിടുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഈ ടിപ്സ് ഉപകാരപ്പെടും. എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important points for freelancers while signing an NDA. Useful tips for your work. Comment NDA.',
 cap_mg='Freelancers NDA oppidumpol enthenke shradhikkanam? Ee tips upakarappadum. NDA ennu comment cheyyoo.')

duo('ndd176', 'vendor_supplier', 'A', 'home', 'മ്യൂച്വൽ NDA എന്നാൽ എന്താണ്?', [('A', 'wide', 'അരുണേ, ബിസിനസ് പങ്കാളിയുമായി വിവരങ്ങൾ കൈമാറാൻ എൻഡിഎ വേണം.'), ('V', 'V', 'സ്നേഹേ, ഇത് ആർക്കാണ് ബാധകം?'), ('A', 'A', 'രണ്ട് കൂട്ടർക്കും പരസ്പരം വിവരങ്ങൾ സംരക്ഷിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'wide', 'ഇരുഭാഗത്തിന്റെയും വിവരങ്ങൾ സുരക്ഷിതമായിരിക്കും.')],
 'പരസ്പര വിശ്വാസം\nവളരെ പ്രധാനം', topics.CTAS['nda'][1], theme='new',
 cap_ml='മ്യൂച്വൽ എൻഡിഎ എന്നാൽ എന്താണെന്ന് അറിയാമോ? ബിസിനസ് പങ്കാളികൾ ഇത് അറിഞ്ഞിരിക്കണം. സീക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What is a mutual NDA and why business partners need it. Comment SECRET.',
 cap_mg='Mutual NDA ennaannu ariyamo? Business pankalikal ithu arinjirikkanam. SECRET ennu comment cheyyoo.')

duo('ndd178', 'founder_pitching', 'A', 'metro', 'എൻഡിഎ ലംഘിച്ചാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'കിരണേ, രഹസ്യ വിവരങ്ങൾ പുറത്തുവിട്ടാൽ എന്താണ് പരിഹാരം?'), ('V', 'V', 'അഞ്ജലീ, കോടതിയെ സമീപിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഇൻജങ്ഷൻ പോലുള്ള നിയമപരമായ പരിഹാരങ്ങൾ ലഭ്യമാണ്.'), ('V', 'wide', 'കരാറിലെ വ്യവസ്ഥകൾ അനുസരിച്ച് നടപടി എടുക്കാം.')],
 'നിയമപരമായ നടപടികൾ\nഉടൻ സ്വീകരിക്കാം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='എൻഡിഎ ലംഘനം ഉണ്ടായാൽ എന്ത് നിയമനടപടികൾ സ്വീകരിക്കാം? അറിയാൻ ഈ വീഡിയോ കാണൂ. സീക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What remedies are available if an NDA is breached? Watch to know. Comment SECRET.',
 cap_mg='NDA langhanam undayal enth niyamanaadapadikal swീകരിക്കam? Ariyan ee video kaanu. SECRET ennu comment cheyyoo.')

duo('ndd179', 'agency_client', 'B', 'office', 'സ്വന്തമായി വികസിപ്പിച്ച ആശയത്തിന്\nNDA ബാധകമോ?', [('A', 'wide', 'രാഹുലേ, സ്വന്തമായി കണ്ടെത്തിയ വിവരങ്ങൾ എൻഡിഎയിൽ വരുമോ?'), ('V', 'V', 'നേഹ, അത് ഒഴിവാക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'സ്വതന്ത്രമായി വികസിപ്പിച്ചെടുത്ത വിവരങ്ങൾ ഒഴിവാക്കലിൽ പെടും.'), ('V', 'wide', 'കരാറിൽ ഈ കാര്യങ്ങൾ വ്യക്തമായി എഴുതിയിരിക്കണം.')],
 'സ്വതന്ത്ര കണ്ടെത്തലുകൾ\nകരാറിൽ ഒഴിവാക്കാം', topics.CTAS['nda'][0], theme='new',
 cap_ml='സ്വതന്ത്രമായി വികസിപ്പിച്ച ആശയങ്ങൾ എൻഡിഎയിൽ എങ്ങനെ ബാധകമാകുന്നു? ഈ കൂട്ടുകാരിക്ക് അല്ലെങ്കിൽ സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='How independently developed information is handled in an NDA. Send this to a friend who needs it.',
 cap_mg='Swatandramayi vikasppicha ashayangal NDA-il engane baadhakamakunnu? Ee koottukarikku ayachukodukku.')

desk('ndk011', 'freelancer_nda', 'A', 'പബ്ലിക്കായ വിവരത്തിന്\nഎൻഡിഎ ബാധകമോ?', [('W', 'wide', 'പബ്ലിക്കായ വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമാണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പബ്ലിക്കായ വിവരങ്ങൾ ഒഴിവാക്കണം.'), ('W', 'close', 'എന്റെ ഐഡിയ ഒക്കെ ആളുകൾക്ക് അറിയാമല്ലോ?'), ('K', 'panel:docs', 'നിഖിൽ കരാറിൽ എക്സ്ക്ലൂഷൻസ് കൃത്യമായി എഴുതി.'), ('K', 'panel:tick', 'അതുകൊണ്ട് പരസ്യമായ വിവരങ്ങൾക്ക് പ്രശ്നമില്ല.'), ('W', 'think:search', 'ഇത് കോടതിയിൽ ചോദ്യം ചെയ്യാൻ പറ്റുമോ?'), ('K', 'panel:shield', 'ഇന്ത്യയിൽ സ്റ്റാമ്പ് ചെയ്ത എൻഡിഎ നിലനിൽക്കും.'), ('K', 'panel:scale', 'ലംഘനം ഉണ്ടായാൽ കോടതിയിൽ ഇൻജങ്ഷൻ തേടാം.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കേണ്ടതുണ്ടായിരുന്നോ!'), ('K', 'wide', 'കരാർ ഒപ്പിടും മുൻപ് വ്യവസ്ഥകൾ വായിക്കുക.'), ('W', 'close', 'ശരി, ഇനി ഇത് ശ്രദ്ധിക്കാം.')],
 'വ്യവസ്ഥകൾ നോക്കുക\nകരാറുകൾ പരിശോധിക്കുക', topics.CTAS['nda'][0], example='നിഖിൽ', theme='faq', opener='notice',
 cap_ml='പബ്ലിക്കായ വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമല്ല. കരാറിൽ ഒഴിവാക്കേണ്ട കാര്യങ്ങൾ വ്യക്തമായി എഴുതണം. ഇന്ത്യയിൽ ശരിയായി സ്റ്റാമ്പ് ചെയ്ത എൻഡിഎ നിയമപരമായി നിലനിൽക്കും.',
 cap_en='Publicly available information cannot be protected under an NDA. Clear exclusions must be defined in the contract.',
 cap_mg='പബ്ലിക്കായ വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമാണോ?')

