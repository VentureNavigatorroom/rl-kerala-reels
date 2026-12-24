# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd050', 'student_interns', 'B', 'office', 'ഇന്റേണിന് കൊടുക്കേണ്ടത്\nപഠന പ്ലാനും\nമെന്ററുമാണ്!', [('A', 'wide', 'രാഹുലേ, ഇന്റേണിനെ എടുക്കുമ്പോൾ കൃത്യമായ പഠന പ്ലാൻ ഉണ്ടോ?'), ('V', 'V', 'നേഹ, പഠന പ്ലാനോ? അതോ വെറുതെ ജോലി ചെയ്യിക്കാനോ?'), ('A', 'A', 'ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ കൃത്യമായ സമയവും മെന്ററും വേണം.'), ('V', 'wide', 'പഠിക്കാൻ വന്ന കുട്ടിക്ക് കൃത്യമായ ഗൈഡൻസ് നൽകുക.')],
 'കൃത്യമായ മെന്റർ വേണം\nപഠനം ഉറപ്പാക്കാൻ', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേണുകളെ നിയമിക്കുമ്പോൾ കൃത്യമായ പഠന പ്ലാനും മെന്ററും ഉണ്ടായിരിക്കേണ്ടത് പ്രധാനമാണ്. ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ ഇതിന്റെ വിശദാംശങ്ങൾ നൽകുക. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇന്റേണുകൾക്ക് കൃത്യമായ ഗൈഡൻസ് നൽകാറുണ്ടോ?',
 cap_en='When onboarding interns, having a clear learning plan and a dedicated mentor is essential. Mention these details clearly in the internship letter. Do you provide proper guidance to interns in your business?',
 cap_mg='Interns-ne edukkumbol kruthyamaya padana planum mentarum undayirikkanam. Internship letter-il ivayude vivarangal nalkuka. Ningalute stapanathil interns-nu guidance nalkarundo?')

duo('ixd051', 'free_labour_trap', 'B', 'library', 'ഇന്റേണിനെ വെച്ച്\nഫുൾടൈം ജോലി\nചെയ്യിക്കാമോ?', [('A', 'wide', 'അനൂപേ, ആറു മാസമായി ഇന്റേൺ ഫുൾടൈം ജോലി ചെയ്യുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, സ്റ്റൈപെൻഡ് ഒന്നും കൊടുക്കുന്നില്ലല്ലോ അല്ലേ?'), ('A', 'A', 'ഇത് ഫ്രീ ലേബർ ആയി മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ദീർഘകാലം ജോലി ചെയ്താൽ ന്യായമായ പ്രതിഫലം നൽകുക.')],
 'ഫ്രീ ലേബർ അല്ല\nന്യായമായ പ്രതിഫലം', topics.CTAS['intern'][0], theme='faq',
 cap_ml='ദീർഘകാലം ഫുൾടൈം ജോലി ചെയ്യുന്ന ഇന്റേണുകളെ ഫ്രീ ലേബർ ആയി കാണുന്നത് നിയമപരമായി ശരിയല്ല. അവർക്ക് ന്യായമായ പ്രതിഫലം നൽകുക. ഇതുപോലെയുള്ള അനുഭവങ്ങൾ ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='Treating long-term full-time interns as free labour is not correct. Pay them fairly for their work. Have you faced similar situations in your workplace?',
 cap_mg='Deerghakalam full-time joli cheyyunna interns-ne free labour aayi kanathu thettanu. Avarukku nyayamaya prathifalam nalkuka. Ithu poleyulla anubhavangal undayitundo?')

duo('ixd054', 'college_letter', 'A', 'metro', 'കോളേജിൽ നിന്ന്\nഇന്റേൺഷിപ്പ് ലെറ്റർ\nചോദിച്ചാൽ?', [('A', 'wide', 'കിരണേ, കോളേജിൽ സമർപ്പിക്കാൻ ഇന്റേൺഷിപ്പ് ലെറ്റർ വേണം.'), ('V', 'V', 'അഞ്ജലീ, അതിൽ എന്തൊക്കെ വിവരങ്ങൾ ഉൾപ്പെടുത്തണം?'), ('A', 'A', 'കാലയളവ്, സമയം, മെന്റർ എന്നിവ ലെറ്ററിൽ ഉണ്ടാകണം.'), ('V', 'wide', 'ജോലി ചെയ്യാത്ത കാലയളവിന് സർട്ടിഫിക്കറ്റ് നൽകരുത്.')],
 'കൃത്യമായ വിവരങ്ങൾ\nമാത്രം നൽകുക', topics.CTAS['intern'][0], theme='faq',
 cap_ml='കോളേജിൽ നൽകുന്ന ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ കാലാവളവ്, പഠന പദ്ധതി, മെന്റർ എന്നിവ കൃത്യമായി രേഖപ്പെടുത്തണം. യഥാർത്ഥത്തിൽ ജോലി ചെയ്തതിന്റെ അടിസ്ഥാനത്തിൽ മാത്രം സർട്ടിഫിക്കറ്റ് നൽകുക.',
 cap_en='College internship letters must clearly mention the duration, learning plan, and mentor details. Issue certificates only based on actual work done.',
 cap_mg='College internship letter-il kaalayalavum mentor-um vyaktamayi kanikkanam. Yatharthathil joli cheytha alapathil mathram certificate nalkuka.')

duo('ixt055', 'student_interns', 'B', 'home', '3 കാര്യം:\nഇന്റേണുകളെ നിയമിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'അരുണേ, ഇന്റേണുകളെ എടുക്കുമ്പോൾ നിയമപരമായ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെയാണ് ആ മൂന്ന് കാര്യങ്ങൾ?'), ('A', 'A', 'കരാർ, പഠന പ്ലാൻ, പിന്നെ ഐ.പി വ്യവസ്ഥ.'), ('V', 'wide', 'ഇവ കൃത്യമായാൽ നിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ കരാർ\nനല്ല തുടക്കം', topics.CTAS['intern'][0], theme='tip',
 cap_ml='ഇന്റേണുകളെ നിയമിക്കുമ്പോൾ കൃത്യമായ കരാറും പഠന പ്ലാനും ഐ.പി വ്യവസ്ഥയും ഉണ്ടായിരിക്കണം. ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ വലിയൊരു പരിധി വരെ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When hiring interns, ensure a proper agreement, learning plan, and IP clause are in place. These three things prevent many legal issues. Send this to your friends who hire interns.',
 cap_mg='Interns-ne edukkumbol karar, learning plan, IP clause enna moonu karyangal shradhikkuka. Ee vivaram ningalude koottukarkku ayachu kodukku.')

duo('ixd056', 'free_labour_trap', 'B', 'classroom', 'ഇന്റേൺ ഓഫീസിൽ\nഎപ്പോഴും നിൽക്കാറുണ്ടോ?', [('A', 'wide', 'ആദർശേ, രാത്രി വൈകിയും ഇന്റേൺ ഓഫീസിൽ തന്നെ ഇരിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, അത് ജോലിയോടുള്ള ആത്മാർത്ഥതയല്ലേ?'), ('A', 'A', 'ഇന്റേണുകളെ അധിക സമയം ജോലി ചെയ്യിക്കരുത്.'), ('V', 'wide', 'അവരുടെ പഠനത്തിന് പ്രാധാന്യം നൽകുക.')],
 'പഠനത്തിന് സമയം\nനൽകുക', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേണുകളെ അനാവശ്യമായി രാത്രി വൈകി വരെ ജോലി ചെയ്യിക്കുന്നത് ശരിയല്ല. അവരുടെ പഠന കാലയളവ് പരമാവധി പ്രയോജനകരമാക്കാൻ സഹായിക്കുക. ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Making interns work late hours unnecessarily is not advisable. Help them make the most of their learning period. Send this reel to your friend who is starting a business.',
 cap_mg='Interns-ne rathri varai joli cheyyikkunnathu shari alla. Avarude padanathinu munnurima nalkuka. Ee reel ningalude frindin ayachu kodukku.')

desk('ixk002', 'college_letter', 'A', 'കോളേജിൽ കൊടുക്കാൻ\nഇന്റേൺഷിപ്പ് ലെറ്റർ വേണോ?', [('W', 'wide', 'കോളേജിൽ കൊടുക്കാൻ ഇന്റേൺഷിപ്പ് ലെറ്റർ ചോദിച്ചോ, ജോൺസൺ വെറുതെ തരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അവൻ യഥാർത്ഥ പ്രവൃത്തി ചെയ്യാതെ സർട്ടിഫിക്കറ്റ് ചോദിക്കരുത്.'), ('W', 'close', 'അതിന് അവൻ കുറച്ചു ദിവസങ്ങൾ ഓഫീസിൽ വന്നില്ലേ?'), ('K', 'panel:certificate', 'കൃത്യമായ പഠന പദ്ധതിയും മെന്ററും ഇല്ലാതെ സർട്ടിഫിക്കറ്റ് നൽകരുത്.'), ('K', 'panel:clock', 'കോളേജ് കത്തിൽ ഡ്യൂറേഷനും സമയവും വ്യക്തമായി എഴുതിയിരിക്കണം.'), ('W', 'think:calendar', 'അപ്പോൾ വെറുതെ വന്ന് പോയതിന് സർട്ടിഫിക്കറ്റ് കൊടുക്കാൻ പറ്റില്ലേ?'), ('K', 'panel:tick', 'യഥാർത്ഥ പ്രവൃത്തി പരിചയം ഉണ്ടെങ്കിൽ മാത്രം സർട്ടിഫിക്കറ്റ് നൽകുക.'), ('K', 'panel:office', 'രേഖകളിൽ കൃത്യമായ മണിക്കൂറുകളും പഠിച്ച കാര്യങ്ങളും രേഖപ്പെടുത്തണം.'), ('W', 'gag:papers', 'ഇനി കോളേജിൽ നിന്ന് ചോദിക്കുമ്പോൾ കൃത്യമായ ലെറ്റർ നൽകണം.'), ('K', 'react:laugh', 'ശരിയാണ്, കൃത്യമായ നിബന്ധനകളോടെ മാത്രം സർട്ടിഫിക്കറ്റ് നൽകുക.')],
 'ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റിന്\nയഥാർത്ഥ പ്രവൃത്തി വേണം', topics.CTAS['intern'][0], example='ജോൺസൺ', theme='faq', opener='docs',
 cap_ml='കോളേജുകൾ ആവശ്യപ്പെടുന്ന ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ ഏതൊക്കെ വിവരങ്ങൾ ഉണ്ടായിരിക്കണം? യഥാർത്ഥ പ്രവൃത്തി പരിചയം ഇല്ലാതെ സർട്ടിഫിക്കറ്റ് നൽകാൻ പാടില്ലേ? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What details should be included in an internship letter requested by colleges? Can certificates be given without actual work? Comment your doubts below.',
 cap_mg='കോളേജ് ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ് നൽകുന്നത് എങ്ങനെയെന്ന് അറിയാമോ?')

desk('ixk003', 'free_labour_trap', 'A', 'ആറ് മാസം ഫുൾടൈം ജോലി;\nഇന്റേണിന് സ്റ്റൈപെൻഡ് ഇല്ലേ?', [('W', 'wide', 'ആറ് മാസം ഫുൾടൈം ജോലി ചെയ്യിപ്പിച്ചിട്ടും അമലയ്ക്ക് സ്റ്റൈപെൻഡ് കൊടുത്തില്ലേ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ മുഴുവൻ സമയ ജോലിയാണെങ്കിൽ ഇന്റേണിനെ സൗജന്യമായി ചൂഷണം ചെയ്യാൻ പാടില്ല.'), ('W', 'close', 'പഠനത്തിന്റെ ഭാഗമല്ലേ, പിന്നെ എന്തിനാണ് ശമ്പളം?'), ('K', 'panel:laptop', 'നീണ്ട നാളത്തെ ഫുൾടൈം ജോലി സാധാരണ എംപ്ലോയ്മെന്റ് ആയി മാറാൻ സാധ്യതയുണ്ട്.'), ('K', 'panel:bank', 'നിയമപരമായി അർഹമായ വേതനം നൽകിയില്ലെങ്കിൽ അത് വലിയ നിയമപ്രശ്നമാകും.'), ('W', 'think:notice', 'അപ്പോൾ ഇന്റേൺസിനെക്കൊണ്ട് മുഴുവൻ സമയവും പണി എടുപ്പിച്ചാൽ പ്രശ്നമാകുമോ?'), ('K', 'panel:shield', 'തീർച്ചയായും, സൗജന്യ തൊഴിൽ എന്ന കെണിയിൽ പെടാതെ ന്യായമായ വേതനം നൽകണം.'), ('K', 'wide', 'കൃത്യമായ നിബന്ധനകളും സ്റ്റൈപെൻഡും നൽകി മാത്രം ജീവനക്കാരെ വളർത്തുക.'), ('W', 'gag:shake', 'ഇനി ആരെയും വെറുതെ ജോലി ചെയ്യിക്കാൻ നിൽക്കില്ല.'), ('K', 'wide', 'കൃത്യമായ വേതനം നൽകി ജോലി ചെയ്യിക്കുക.')],
 'ഇന്റേൺ എന്നാൽ\nസൗജന്യ തൊഴിലാളിയല്ല', topics.CTAS['intern'][1], example='അമല', theme='faq', opener='warning',
 cap_ml='മുഴുവൻ സമയവും ജോലി ചെയ്യുന്ന ഇന്റേൺസിന് സ്റ്റൈപെൻഡ് നിർബന്ധമാണോ? സൗജന്യ തൊഴിൽ ചൂഷണം ഒഴിവാക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം? അപ്പ്രന്റീസ് വിവരം അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Is stipend mandatory for full-time interns? What should be kept in mind to avoid free labour exploitation? Comment below to know more.',
 cap_mg='ഇന്റേൺസിനെ ജോലി ചെയ്യിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?')

