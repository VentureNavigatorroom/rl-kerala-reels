# nda: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd146', 'freelancer_nda', 'A', 'rooftop', 'ഫ്രീലാൽസർക്ക് എൻഡിഎ\nനൽകുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ഫ്രീലാൽസർക്ക് പ്രോജക്ട് കൊടുക്കും മുമ്പ് എൻഡിഎ തയ്യാറാക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഇന്റർനെറ്റിലുള്ള സാധാരണ കാര്യങ്ങൾക്ക് എൻഡിഎ ബാധകമാകുമോ?'), ('A', 'A', 'പബ്ലിക് ആയ കാര്യങ്ങൾ എൻഡിഎ വഴി സംരക്ഷിക്കാൻ കഴിയില്ല.'), ('V', 'wide', 'രഹസ്യ വിവരങ്ങൾ മാത്രം കൃത്യമായി എൻഡിഎയിൽ എഴുതുക.')],
 'രഹസ്യങ്ങൾ മാത്രം\nഎൻഡിഎയിൽ', topics.CTAS['nda'][0], theme='crm',
 cap_ml='ഫ്രീലാൽസർമാർക്ക് ജോലി നൽകുമ്പോൾ എൻഡിഎ നൽകേണ്ടതുണ്ടോ? ഇന്റർനെറ്റിൽ ലഭ്യമായ പൊതുവിവരങ്ങൾ എൻഡിഎ വഴി സംരക്ഷിക്കാൻ സാധിക്കില്ല. നിങ്ങളുടെ പ്രധാന ബിസിനസ് രഹസ്യങ്ങൾ മാത്രം കരാറിൽ ഉൾപ്പെടുത്തുക. എൻഡിഎ കുറിച്ചുള്ള സംശയങ്ങൾ ചോദിക്കൂ?',
 cap_en='Should you sign an NDA with freelancers? NDAs cannot protect information that is already public. Make sure to define confidential data clearly. Have questions on NDAs?',
 cap_mg='Freelancerukalkku work kodukkumbol NDA nalkanamo? Already public aya karyangal NDA vechu protect cheyyaan pattilla. Ninkalude confidential details engane ezhuthanam?')

duo('ndd147', 'employee_nda', 'B', 'office', 'ജീവനക്കാർക്ക് എൻഡിഎ\nവേണമെന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ എൻഡിഎ ഒപ്പിടുവിക്കുന്നത് നിർബന്ധമാണോ?'), ('V', 'V', 'നേഹ, നിയമപരമായി ഇത് കോടതിയിൽ നിലനിൽക്കുമോ?'), ('A', 'A', 'കൃത്യമായി ഡ്രാഫ്റ്റ് ചെയ്ത് സ്റ്റാമ്പ് നിയമപ്രകാരം ഒപ്പിട്ടാൽ എൻഡിഎ നിലനിൽക്കും.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ രഹസ്യ വിവരങ്ങൾ സംരക്ഷിക്കാൻ ഇത് സഹായിക്കും.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['nda'][0], theme='crm',
 cap_ml='ജീവനക്കാർ ഒപ്പിടുന്ന എൻഡിഎ കരാറുകൾ നിയമപരമായി നിലനിൽക്കുമോ? സ്റ്റാമ്പ് ഡ്യൂട്ടി അടച്ച് കൃത്യമായി തയ്യാറാക്കിയ കരാറുകൾ ഇന്ത്യയിൽ നിയമപരമായി സാധുതയുള്ളതാണ്. ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are employee NDAs legally enforceable in India? Properly drafted and stamped NDAs are legally binding. Send this to a friend starting a business.',
 cap_mg='Employee NDA legal aano? Properly draft cheythu stamp law anusarichu oppittal ithu valid aaanu. Business thudangunna koottukaranu ithu ayachu kodukkoo.')

duo('ndd148', 'vendor_supplier', 'B', 'beach', 'സപ്ലയറുമായി എൻഡിഎ\nഏത് തരം?', [('A', 'wide', 'നിഖിലേ, സപ്ലയർക്ക് രഹസ്യങ്ങൾ നൽകുമ്പോൾ ഏത് തരം എൻഡിഎ നൽകണം?'), ('V', 'V', 'ദിവ്യേ, വൺവേ എൻഡിഎയാണോ മ്യൂച്വൽ എൻഡിഎയാണോ നല്ലത്?'), ('A', 'A', 'വിവരം ഒരാൾ മാത്രം നൽകുകയാണെങ്കിൽ വൺവേ എൻഡിഎ മതിയാകും.'), ('V', 'wide', 'ആവശ്യത്തിനനുസരിച്ച് എൻഡിഎ തരം തിരഞ്ഞെടുക്കുക.')],
 'ശരിയായ എൻഡിഎ\nതിരഞ്ഞെടുക്കൂ', topics.CTAS['nda'][1], theme='faq',
 cap_ml='സപ്ലയർമാരുമായി ഏത് തരം എൻഡിഎ ആണ് ഒപ്പിടേണ്ടത്? വൺവേ എൻഡിഎ ആണോ മ്യൂച്വൽ എൻഡിഎ ആണോ നിങ്ങളുടെ ബിസിനസിന് അനുയോജ്യം? സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='Which NDA type fits your relationship with suppliers? Learn the difference between one-way and mutual NDAs. Comment your queries below?',
 cap_mg='Supplierukalumaayi ethu tharam NDA aanu vendathu? One-way aano mutual NDA aano nallathu? Ninkalude doubts comment cheyyoo?')

duo('ndd149', 'agency_client', 'B', 'metro', 'എൻഡിഎ ലംഘിച്ചാൽ\nനിയമപരമായ വഴി?', [('A', 'wide', 'കിരണേ, ക്ലയന്റ് എൻഡിഎ ലംഘിച്ചാൽ എന്താണ് നിയമപരമായ പരിഹാരം?'), ('V', 'V', 'അഞ്ജലീ, കോടതി വഴി തടയാൻ കഴിയുമോ?'), ('A', 'A', 'ഇൻജംഗ്ഷൻ പോലുള്ള നിയമപരമായ പരിഹാരങ്ങൾ എൻഡിഎയിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'കരാറിൽ പരിഹാര മാർഗ്ഗങ്ങൾ നേരത്തെ എഴുതിച്ചേർക്കുക.')],
 'നിയമപരമായ വഴി\nകരാറിലാക്കുക', topics.CTAS['nda'][0], theme='new',
 cap_ml='എൻഡിഎ ലംഘിക്കപ്പെട്ടാൽ എന്തൊക്കെ നിയമപരമായ പരിഹാരങ്ങളാണ് ലഭ്യമാകുക? കോടതി വഴി ഇൻജംഗ്ഷൻ നേടാനുള്ള വ്യവസ്ഥകൾ കരാറിൽ മുൻകൂട്ടി ഉൾപ്പെടുത്തണം. കൂടുതൽ വിവരങ്ങൾ അറിയേണ്ടതുണ്ടോ?',
 cap_en='What legal remedies exist if an NDA is breached? Including terms for remedies like injunctions in your contract is crucial. Need to know more?',
 cap_mg='NDA breach aayaal legal remedy enthaanu? Injunction poleulla karyangal NDA-yil munkootti ezhuthanam. Kooduthal ariyanamo?')

duo('ndd150', 'founder_pitching', 'A', 'library', 'എൻഡിഎ ഒപ്പിടുമ്പോൾ\nസ്റ്റാമ്പ് വേണമോ?', [('A', 'wide', 'അനൂപേ, എൻഡിഎ ഉണ്ടാക്കുമ്പോൾ സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമം നോക്കണമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, സ്റ്റാമ്പ് ചെയ്യാതെ ഒപ്പിട്ടാൽ കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താലേ എൻഡിഎ നിലനിൽക്കൂ.'), ('V', 'wide', 'കൃത്യമായി ഡ്രാഫ്റ്റ് ചെയ്ത് സ്റ്റാമ്പ് ചെയ്യുക.')],
 'സ്റ്റാമ്പ് ചെയ്ത്\nഎൻഡിഎ ഉറപ്പാക്കൂ', topics.CTAS['nda'][1], theme='new',
 cap_ml='വെറും പേപ്പറിൽ ഒപ്പിട്ട എൻഡിഎ കോടതിയിൽ സാധുതയുള്ളതാണോ? അതത് സംസ്ഥാനങ്ങളിലെ സ്റ്റാമ്പ് നിയമപ്രകാരം പേപ്പറിൽ സ്റ്റാമ്പ് ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ?',
 cap_en='Is a non-stamped NDA valid in court? An NDA must be properly stamped according to state stamp laws to be enforceable. Have queries?',
 cap_mg='Stamp cheyyatha NDA court-il valid aano? State stamp laws anusarichu stamp cheythaale NDA legally valid aavoo. Doubts comment cheyyoo?')

duo('ndt151', 'agency_client', 'B', 'gym', '3 കാര്യം: എൻഡിഎ\nഒപ്പിടുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ഏജൻസിയുമായി എൻഡിഎ ഒപ്പിടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, കാലാവധിയും ഒഴിവാക്കലുകളും എഴുതേണ്ടതുണ്ടോ?'), ('A', 'A', 'രഹസ്യ വിവരങ്ങളുടെ വിവരണം, കാലാവധി, ഒഴിവാക്കലുകൾ എന്നിവ വേണം.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ വ്യക്തമായി എൻഡിഎയിൽ ഉൾപ്പെടുത്തുക.')],
 'എൻഡിഎയിലെ കാര്യങ്ങൾ\nവ്യക്തമാക്കൂ', topics.CTAS['nda'][0], theme='tip',
 cap_ml='ഏജൻസികളുമായോ പങ്കാളികളുമായോ എൻഡിഎ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. രഹസ്യ വിവരങ്ങളുടെ നിർവചനം, കാലാവധി, ഇളവുകൾ എന്നിവ കൃത്യമായി എഴുതുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ?',
 cap_en='3 essential elements every NDA must contain: clear definition of confidential info, duration, and exclusions. Want to know more?',
 cap_mg='NDA oppiduvaan poyal dhyanikkenda 3 karyangal. Confidential info definition, duration, exclusions ennihva ezhuthendathundu. Kooduthal ariyanamo?')

desk('ndk006', 'freelancer_nda', 'A', 'ഫ്രീലാൻസർ ജെറിൻ ചെയ്ത തെറ്റ്!\nക്ലയന്റിന് എൻഡിഎ കൊടുത്തോ?', [('W', 'wide', 'സത്യം പറ, ഫ്രീ ലാൻസ് വർക്ക് ചെയ്യുമ്പോൾ എൻഡിഎ ഒപ്പിടുന്നത് നിർബന്ധമാണോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. പക്ഷേ അത് സ്റ്റാമ്പ് നിയമപ്രകാരം ശരിയായി തയ്യാറാക്കിയതാകണം.'), ('W', 'close', 'സാധാരണ പേപ്പറിൽ ഒപ്പിട്ടാൽ പോരെ?'), ('K', 'panel:certificate', 'ജെറിൻ ചെയ്തത് കൃത്യമായ സ്റ്റാമ്പ് പേപ്പറിൽ മ്യൂച്വൽ ആയ എൻഡിഎ ഒപ്പിടുകയാണ്.'), ('K', 'panel:shield', 'അത് രഹസ്യ വിവരങ്ങൾ സംരക്ഷിക്കാനും നിയമപരമായി നിലനിൽക്കാനും സഹായിക്കും.'), ('W', 'think:laptop', 'ഇൻറർനെറ്റിൽ കിട്ടുന്ന മാതൃക വെച്ചാൽ മതിയോ എന്ന് ഞാൻ കരുതി.'), ('K', 'panel:tick', 'രഹസ്യ വിവരങ്ങളുടെ പരിധിയും ഒഴിവാക്കപ്പെടേണ്ട കാര്യങ്ങളും കൃത്യമായി അതിൽ പറയണം.'), ('K', 'panel:scale', 'ലംഘനം ഉണ്ടായാൽ കോടതിയിൽ ഇൻജങ്ഷൻ പോലുള്ള പരിഹാരങ്ങൾ തേടാം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കാനുണ്ടോ?'), ('K', 'react:laugh', 'ശരിയായ കരാർ ബിസിനസിനെ എപ്പോഴും സുരക്ഷിതമായി സൂക്ഷിക്കും.'), ('W', 'close', 'ഇനി മുതൽ ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'ശരിയായ കരാർ\nബിസിനസിന് സുരക്ഷിതം', topics.CTAS['nda'][0], example='ജെറിൻ', theme='faq', opener='docs',
 cap_ml='ഫ്രീലാൻസ് വർക്കുകളിൽ എൻഡിഎ ഒപ്പിടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? സ്റ്റാമ്പ് നിയമവും വ്യവസ്ഥകളും അറിയൂ.',
 cap_en='Why a properly drafted and stamped NDA matters for freelancers and clients.',
 cap_mg='ഫ്രീലാൻസ് ചെയ്യുമ്പോൾ എൻഡിഎ കരാർ എത്രത്തോളം പ്രധാനമാണ്?')

