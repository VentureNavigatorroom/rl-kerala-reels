# nda: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd087', 'freelancer_nda', 'A', 'metro', 'ഫ്രീലാൻസർ പകുതിക്ക് നിർത്തി\nഐഡിയയുമായി പോയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, വെബ്സൈറ്റ് പകുതിയാക്കി ഡെവലപ്പർ പോയി. ഈ ഐഡിയ ഇനി അവർ ചെയ്താൽ?'), ('V', 'V', 'അഞ്ജലീ, നമ്മൾ നേരത്തെ NDA ഒപ്പിട്ടില്ലായിരുന്നോ? അതിൽ എന്തൊക്കെ എഴുതിയിട്ടുണ്ട്?'), ('A', 'A', 'രഹസ്യവിവരങ്ങൾ ഏതൊക്കെയാണെന്നും അത് ഉപയോഗിക്കരുതെന്നും അതിൽ കൃത്യമായുണ്ട്.'), ('V', 'wide', 'കൃത്യമായി എഴുതി സ്റ്റാമ്പ് ചെയ്ത കരാറുണ്ടെങ്കിൽ കോടതി വഴി തടയാൻ സാധിക്കും.')],
 'കൃത്യമായ കരാർ\nബിസിനസ്സിന് സുരക്ഷ', topics.CTAS['nda'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് ഐഡിയകളും വിവരങ്ങളും സുരക്ഷിതമാണോ? കൃത്യമായി എഴുതി തയ്യാറാക്കിയ കരാറുകൾക്ക് മാത്രമേ നിയമസാധുതയുള്ളൂ. നിങ്ങൾ ഇത്തരം സന്ദർഭങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='Is your business idea safe with freelancers? A well-drafted and stamped NDA can protect your confidential information from being misused. Have you faced this issue?',
 cap_mg='Ningalude business idea safe aano? Krithyamayi ezhuthi tayyarakiya NDA undenkil mathrame niyamaparamayi munnottu pokan kazhiyu. Ningal ithu sradhikaruundo?')

duo('ndd088', 'founder_pitching', 'A', 'rooftop', 'ഇൻവെസ്റ്ററോട് NDA ചോദിച്ചാൽ\nപിച്ച് നടക്കില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ഐഡിയ പറയുന്നതിന് മുൻപ് ഇൻവെസ്റ്ററോട് NDA ഒപ്പിടാൻ പറഞ്ഞാലോ?'), ('V', 'V', 'ആര്യേ, പല വലിയ ഇൻവെസ്റ്റർമാരും ആദ്യ ഘട്ടത്തിൽ കരാറുകളിൽ ഒപ്പിടാൻ താല്പര്യപ്പെടില്ല.'), ('A', 'A', 'അപ്പോൾ ഐഡിയ മോഷണം പോകില്ലേ? എങ്ങനെ വിശ്വസിച്ച് പറയും?'), ('V', 'wide', 'ആദ്യത്തെ പിച്ച് ഡെക്കിൽ ബിസിനസ്സിന്റെ രഹസ്യങ്ങൾ പൂർണ്ണമായും വെളിപ്പെടുത്തേണ്ടതില്ല.')],
 'വിശ്വാസം പ്രധാനം\nവിവരങ്ങൾ സൂക്ഷിച്ചു നൽകുക', topics.CTAS['nda'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർ എപ്പോഴും NDA ഒപ്പിടണം എന്നില്ല. ആദ്യ കൂടിക്കാഴ്ചകളിൽ ബിസിനസ്സിന്റെ പ്രധാന രഹസ്യങ്ങൾ ഒഴിവാക്കി സംസാരിക്കുന്നതാണ് ബുദ്ധി. നിങ്ങളുടെ അനുഭവം എന്താണ്?',
 cap_en="Many investors don't sign NDAs at the pitch stage. It is wise not to reveal all confidential secrets in the very first meeting. What is your experience with investors?",
 cap_mg='Investor ellaayippozhum NDA oppidanam ennilla. Adya koodikkazhchakalil main secrets parayathirikkunnathaanu nallathu. Ningalkku ingane sambhavichittundo?')

duo('ndd089', 'vendor_supplier', 'B', 'office', 'എല്ലാ വിവരവും NDA വഴി\nമറച്ചു വെക്കാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ വെബ്സൈറ്റിലുള്ള വിവരങ്ങൾ സപ്ലയർ പുറത്തുപറയാതിരിക്കാൻ NDA മതിയല്ലോ?'), ('V', 'V', 'നേഹ, ഇന്റർനെറ്റിൽ നേരത്തെ തന്നെയുള്ള പൊതുവായ വിവരങ്ങൾ NDA വഴി സംരക്ഷിക്കാൻ കഴിയില്ല.'), ('A', 'A', 'അതായത് എല്ലാവർക്കും അറിയാവുന്ന കാര്യങ്ങൾ ഇതിൽ പെടില്ല എന്നാണോ?'), ('V', 'wide', 'അതെ, രഹസ്യമായി സൂക്ഷിക്കുന്ന വിവരങ്ങൾ മാത്രമേ ഈ കരാർ വഴി സംരക്ഷിക്കപ്പെടൂ.')],
 'പൊതുവിവരങ്ങൾക്ക്\nകരാർ ബാധകമല്ല', topics.CTAS['nda'][0], theme='new',
 cap_ml='എല്ലാ വിവരങ്ങളും NDA വഴി സംരക്ഷിക്കാൻ കഴിയില്ല. പൊതുജനങ്ങൾക്ക് ലഭ്യമായ വിവരങ്ങൾ ഇതിൽ നിന്നും ഒഴിവാക്കപ്പെടും. നിങ്ങൾ കരാറുകൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Not everything can be protected by an NDA. Information already in the public domain is excluded from confidentiality clauses. Do you read your contracts carefully?',
 cap_mg='Ella vivaravum NDA vazhi protect cheyyan kazhiyilla. Public aaya karyangal ithil varilla. Ningal contracts vayikkaaruundo?')

duo('ndd090', 'agency_client', 'A', 'beach', 'രണ്ട് പേർക്കും വിവരങ്ങൾ\nകൈമാറാനുണ്ടെങ്കിൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'നിഖിലേ, ഞാൻ ഏജൻസിക്ക് വിവരങ്ങൾ നൽകുന്നുണ്ട്, അവർ തിരിച്ച് തന്ത്രങ്ങളും പറയുന്നുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, അങ്ങനെയെങ്കിൽ രണ്ട് പേർക്കും ബാധകമായ മ്യൂച്വൽ NDA ഒപ്പിടുന്നതാണ് നല്ലത്.'), ('A', 'A', 'ഒരു വശത്തേക്ക് മാത്രമുള്ള കരാറല്ലേ സാധാരണ എല്ലാവരും ചെയ്യാറുള്ളത്?'), ('V', 'wide', 'രണ്ട് കൂട്ടരും രഹസ്യങ്ങൾ പങ്കുവെക്കുമ്പോൾ മ്യൂച്വൽ കരാറാണ് കൂടുതൽ സുരക്ഷിതം.')],
 'രണ്ട് കൂട്ടർക്കും\nതുല്യ സുരക്ഷ', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ബിസിനസ്സിൽ വിവരങ്ങൾ പരസ്പരം കൈമാറുന്നുണ്ടെങ്കിൽ മ്യൂച്വൽ NDA ആണ് ഉചിതം. ഇത് രണ്ട് കക്ഷികൾക്കും തുല്യ സുരക്ഷ ഉറപ്പാക്കുന്നു. നിങ്ങൾ ഏത് തരം കരാറാണ് ഉപയോഗിക്കുന്നത്?',
 cap_en='A mutual NDA is best when both parties share confidential information. It ensures equal protection for both the client and the agency. Which type of NDA do you use?',
 cap_mg='Randu koottarum vivarangal panguvekkunnundenkil mutual NDA aanu nallathu. Ithu randu perkum orepole raksha nalkum. Ningal ethu contract aanu upayogikkunnath?')

duo('ndd091', 'employee_nda', 'B', 'office', 'ജോലി കഴിഞ്ഞാലും വിവരങ്ങൾ\nപറയാൻ പാടില്ലേ?', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരൻ ജോലി വിട്ടുപോയി. ഇപ്പോഴും പഴയ വിവരങ്ങൾ രഹസ്യമായി വെക്കണോ?'), ('V', 'V', 'നേഹ, കരാറിൽ പറഞ്ഞിട്ടുള്ള കാലാവധി തീരുന്നത് വരെ വിവരങ്ങൾ പുറത്തുവിടാൻ പാടില്ല.'), ('A', 'A', 'ജോലിയിൽ ഇല്ലാത്തപ്പോൾ ഈ നിയമം അവർക്ക് ബാധകമാണോ?'), ('V', 'wide', 'അതെ, കാലാവധി കൃത്യമായി രേഖപ്പെടുത്തിയ NDA ഉണ്ടെങ്കിൽ അത് നിയമപരമായി നിലനിൽക്കും.')],
 'കാലാവധി പ്രധാനം\nകരാർ കൃത്യമാക്കുക', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ജോലി വിട്ടുപോയാലും കരാറിലെ കാലാവധി കഴിയുന്നത് വരെ ജീവനക്കാർ രഹസ്യങ്ങൾ സൂക്ഷിക്കാൻ ബാധ്യസ്ഥരാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത്തരം കരാറുകൾ ഉണ്ടോ?',
 cap_en='Employees are bound to maintain confidentiality until the duration mentioned in the NDA expires, even after leaving. Does your company have such agreements?',
 cap_mg='Joli vittu poyaalum NDA-yil parayunna kaalavadhi vare vivarangal purathu parayan paadilla. Ningalude sthapanathil ithu undoo?')

duo('ndd092', 'vendor_supplier', 'A', 'home', 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരനോട് ഇത് പറയൂ', [('A', 'wide', 'അരുണേ, സപ്ലയർക്ക് എന്റെ പുതിയ ഡിസൈനുകൾ അയച്ചു കൊടുക്കുകയാണ്. പേടിയുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, അയക്കുന്നതിന് മുൻപ് വിവരങ്ങൾ സംരക്ഷിക്കാൻ ഒരു NDA ഒപ്പിടാൻ പറയൂ.'), ('A', 'A', 'കേരളത്തിലെ നിയമപ്രകാരം സ്റ്റാമ്പ് പേപ്പറിൽ ഇത് ചെയ്താൽ മതിയോ?'), ('V', 'wide', 'അതെ, സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമപ്രകാരം കൃത്യമായി തയ്യാറാക്കിയാൽ സുരക്ഷിതമാണ്.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['nda'][1], theme='crm',
 cap_ml='പുതിയ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ ഡിസൈനുകളും ഐഡിയകളും സുരക്ഷിതമായി വെക്കാൻ ശ്രദ്ധിക്കണം. കൃത്യമായി സ്റ്റാമ്പ് ചെയ്ത കരാറുകൾ ഇതിന് സഹായിക്കും. പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Protect your designs and ideas when starting a new business. A properly stamped NDA is essential for safety. Send this to a friend starting a new shop.',
 cap_mg='Puthiya business thudangumbol designs safe aayi vekkan sradhikkanam. Krithyamayi stamp cheytha NDA sahayikkum. Puthiya kada thudangunna koottukaranu ithu ayachu kodukkoo.')

duo('ndt093', 'freelancer_nda', 'B', 'classroom', 'NDA ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കാൻ 3 കാര്യങ്ങൾ', [('A', 'wide', 'ആദർശേ, കരാറിൽ രഹസ്യവിവരങ്ങൾ എന്തൊക്കെയാണെന്ന് കൃത്യമായി എഴുതിയിരിക്കണം.'), ('V', 'V', 'നിമ്മീ, എത്ര കാലത്തേക്കാണ് ഈ രഹസ്യം സൂക്ഷിക്കേണ്ടതെന്ന് വ്യക്തമാക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'അതെ, കാലാവധിയും അതുപോലെ ഒഴിവാക്കപ്പെട്ട കാര്യങ്ങളും കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'സംസ്ഥാനത്തെ നിയമപ്രകാരം സ്റ്റാമ്പ് പേപ്പറിൽ ചെയ്താൽ മാത്രമേ ഇതിന് ബലമുള്ളൂ.')],
 'കൃത്യമായ രേഖകൾ\nബിസിനസ്സിന് കരുത്ത്', topics.CTAS['nda'][0], theme='tip',
 cap_ml='ഒരു NDA തയ്യാറാക്കുമ്പോൾ വിവരങ്ങളുടെ കൃത്യതയും കാലാവധിയും സ്റ്റാമ്പ് ഡ്യൂട്ടിയും ശ്രദ്ധിക്കണം. ഇവ പാലിച്ചില്ലെങ്കിൽ കരാർ നിയമപരമായി നിലനിൽക്കില്ല. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='When drafting an NDA, focus on clear definitions, duration, and proper stamping. Without these, the contract may not be legally enforceable. Ask your doubts.',
 cap_mg='Oru NDA tayyarakkumbol vivarangal, kaalavadhi, stamp duty enniva sradhikkanam. Ningalkku enthenkilum samshayam undo?')

