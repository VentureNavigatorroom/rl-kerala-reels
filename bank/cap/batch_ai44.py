# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ctd317', 'pre_round', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിക്കുമ്പോൾ \nഷെയർ കണക്ക് \nമാറിക്കൊണ്ടിരിക്കുകയാണോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ പഴയ എക്സൽ ഷീറ്റിലെ ഷെയർ ലിസ്റ്റും പുതിയ ഡേറ്റയും ഒത്തുപോകുന്നില്ല.'), ('V', 'V', 'നേഹ, അത് ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസ് ചെയ്യുമ്പോൾ വലിയ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'ശരിയാണ്, ക്യാപ് ടേബിൾ എപ്പോഴും സർട്ടിഫിക്കറ്റുകളുമായും ROC രേഖകളുമായും മാച്ച് ചെയ്യണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കൃത്യമായ ക്യാപ് ടേബിൾ \nനിക്ഷേപകരുടെ വിശ്വാസം കൂട്ടും', topics.CTAS['cap'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ കമ്പനിയുടെ ഷെയർ കണക്കുകൾ കൃത്യമാണോ? ഇൻവെസ്റ്റർമാർ വരുമ്പോൾ രേഖകൾ തമ്മിൽ പൊരുത്തക്കേടുണ്ടായാൽ അത് വലിയ തിരിച്ചടിയാകും. ക്യാപ് ടേബിൾ അപ്ഡേറ്റ് ചെയ്യാൻ നിങ്ങൾക്ക് ബുദ്ധിമുട്ടുണ്ടോ?',
 cap_en='Is your cap table investor-ready? Mismatches between internal records and official filings are a major red flag during due diligence. Do you face issues managing share records?',
 cap_mg='Ningalude companyude share kanakkukal krithyamano? Investor varumbol rekhakal thammil mismatch undayaal athu prashnamakum. Cap table update cheyyan ningalkku budhimuttundo?')

duo('ctd318', 'messy_shares', 'A', 'library', 'ഷെയർ നൽകാൻ \nവാക്കു കൊടുത്തു, \nപക്ഷേ രേഖകളിൽ ഇല്ലേ?', [('A', 'wide', 'അനൂപേ, തുടക്കത്തിൽ കൂടെ നിന്നവർക്ക് കുറച്ച് ഷെയർ നൽകാമെന്ന് പറഞ്ഞിരുന്നു, ഇപ്പോൾ അത് എങ്ങും രേഖപ്പെടുത്തിയിട്ടില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അവർ പിന്നീട് അവകാശവാദവുമായി വന്നാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'വാക്കാൽ പറയുന്നതിന് പകരം അത് കൃത്യമായി ബോർഡ് അപ്രൂവൽ വാങ്ങി രേഖകളിൽ കൊണ്ടുവരണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വാഗ്ദാനങ്ങൾ രേഖയാക്കൂ \nപിന്നീടുള്ള തർക്കം ഒഴിവാക്കൂ', topics.CTAS['cap'][1], theme='faq',
 cap_ml='വാക്കാൽ കൊടുത്ത ഷെയർ വാഗ്ദാനങ്ങൾ പിന്നീട് വലിയ നിയമപ്രശ്നങ്ങൾക്ക് കാരണമാകും. എല്ലാ ഷെയർ അലോട്ട്മെന്റുകളും കൃത്യമായി ഡോക്യുമെന്റ് ചെയ്തിട്ടുണ്ടോ? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Verbal promises of shares can lead to legal disputes later. Every share commitment must be properly documented and approved. Are your share records complete?',
 cap_mg='Vaakkal kodutha share vaagdhanangal pinnidu prashnamakum. Ella share allotmentum krithyayi document cheythittundo? Ningalude samshayangal chodikkoo.')

duo('ctd319', 'share_transfer', 'B', 'rooftop', 'ഷെയർ കൊടുത്തു, \nപക്ഷേ PAS-3 \nഫയൽ ചെയ്തില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങൾ പുതിയ ഷെയറുകൾ അലോട്ട് ചെയ്തു, പക്ഷേ ROC പോർട്ടലിൽ ഒന്നും നൽകിയിട്ടില്ല.'), ('V', 'V', 'ആര്യേ, അങ്ങനെ വന്നാൽ ആ ഷെയറുകൾക്ക് നിയമസാധുത ഉണ്ടാകുമോ?'), ('A', 'A', 'ഷെയർ അലോട്ട് ചെയ്താൽ ഉടൻ PAS-3 ഫോം ഫയൽ ചെയ്യണം, ഇല്ലെങ്കിൽ അത് വലിയ പിഴയ്ക്ക് കാരണമാകും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഓരോ അലോട്ട്മെന്റും \nROC-യെ അറിയിക്കണം', topics.CTAS['cap'][0], theme='new',
 cap_ml='ഷെയറുകൾ അലോട്ട് ചെയ്താൽ മാത്രം പോരാ, അത് കൃത്യസമയത്ത് ROC-ൽ റിപ്പോർട്ട് ചെയ്യണം. PAS-3 ഫയൽ ചെയ്യുന്നതിൽ നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ? ഞങ്ങളെ വിളിക്കൂ.',
 cap_en='Allotting shares is only half the work; you must file Form PAS-3 with the ROC. Failure to do so can lead to heavy penalties. Do you need help with filings?',
 cap_mg='Shares allot cheythaal mathira, athu krithya samayathu ROC-il report cheyanam. PAS-3 file cheyyunnathil samshayam undo? Njangale vilikkoo.')

duo('ctd320', 'demat_due', 'B', 'metro', 'പ്രൈവറ്റ് കമ്പനികൾക്ക് \nഇനി ഷെയറുകൾ \nഡീമാറ്റിൽ വേണോ?', [('A', 'wide', 'കിരണേ, നമ്മുടെ കമ്പനിയിലെ ഷെയറുകൾ ഇനിയും പേപ്പർ സർട്ടിഫിക്കറ്റായി തന്നെ വെച്ചാൽ മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, ചില കമ്പനികൾക്ക് ഡീമാറ്റ് നിർബന്ധമാണെന്ന് കേട്ടു, അത് സത്യമാണോ?'), ('A', 'A', 'ചെറുകിട കമ്പനികൾ ഒഴികെയുള്ളവർക്ക് ഡീമാറ്റ് നിർബന്ധമാണ്, 2025 ജൂൺ 30 വരെയാണ് ഇതിന് സമയം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഷെയറുകൾ ഡീമാറ്റിലാക്കാൻ \nസമയം വൈകിക്കരുത്', topics.CTAS['cap'][1], theme='new',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾ ഷെയറുകൾ ഡീമാറ്റിലേക്ക് മാറ്റേണ്ട സമയം അതിക്രമിച്ചിരിക്കുന്നു. നിങ്ങളുടെ കമ്പനി ഇതിൽ പെടുമോ എന്ന് അറിയണ്ടേ? ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Private companies (except small ones) must issue shares in demat form now. The extended deadline is June 30, 2025. Is your company compliant? Send this to a founder.',
 cap_mg='Private Limited companykal shares demat-ilekku maattanulla samayam ayi. Ningalude company ithil pedumo? Ee video share cheyyoo.')

duo('ctd321', 'founder_split', 'B', 'beach', 'പുതിയ റൗണ്ട് \nവരുമ്പോൾ നിങ്ങളുടെ \nഷെയർ കുറയുമോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ എന്റെ കയ്യിലുള്ള 40 ശതമാനം ഷെയർ കുറയുമെന്ന് പറയുന്നത് ശരിയാണോ?'), ('V', 'V', 'ദിവ്യേ, ഇതിനെയാണോ ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്?'), ('A', 'A', 'അതെ, പുതിയ ഷെയറുകൾ ഇഷ്യൂ ചെയ്യുമ്പോൾ നിലവിലുള്ളവരുടെ ശതമാനം കുറയും, ഇത് ക്യാപ് ടേബിളിൽ കൃത്യമായി കാണണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഡൈല്യൂഷൻ കൃത്യമായി\nമനസ്സിലാക്കി നിക്ഷേപം\nസ്വീകരിക്കൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='പുതിയ നിക്ഷേപം വരുമ്പോൾ നിങ്ങളുടെ ഓഹരി പങ്കാളിത്തം കുറയുന്നത് സ്വാഭാവികമാണ്. ഇത് എങ്ങനെ ക്യാപ് ടേബിളിൽ പ്രതിഫലിക്കും എന്ന് അറിയണ്ടേ? ഞങ്ങളെ ബന്ധപ്പെടൂ.',
 cap_en='Share dilution happens with every new funding round. Do you understand how your ownership percentage changes on the cap table? Reach out to us for clarity.',
 cap_mg='Puthiya nikshepam varumbol share percentage kurayunnathu sahajamanu. Ithu engine cap table-il kaanam ennu ariyanamoo? Njangale bandhappedoo.')

duo('ctd322', 'share_transfer', 'B', 'home', 'ഷെയർ കൈമാറ്റം \nകഴിഞ്ഞു, രേഖകൾ \nമാറ്റാൻ മറന്നോ?', [('A', 'wide', 'അരുണേ, ഞാൻ എന്റെ ഷെയറുകൾ മറ്റൊരു പാർട്ണർക്ക് നൽകി, പക്ഷേ കമ്പനിയുടെ ലിസ്റ്റിൽ ഇനിയും എന്റെ പേരാണ്.'), ('V', 'V', 'സ്നേഹേ, ഇത് ഭാവിയിൽ വോട്ടിംഗിനും ഡിവിഡന്റിനും പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'തീർച്ചയായും, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിലും ROC രേഖകളിലും ഈ മാറ്റം ഉടൻ വരുത്തണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഷെയർ കൈമാറ്റം \nരേഖകളിൽ കൃത്യമാക്കൂ', topics.CTAS['cap'][1], theme='faq',
 cap_ml='ഓഹരികൾ കൈമാറ്റം ചെയ്താൽ മാത്രം പോരാ, കമ്പനിയുടെ രജിസ്റ്ററിലും സർക്കാരിന്റെ രേഖകളിലും അത് അപ്ഡേറ്റ് ചെയ്യണം. നിങ്ങളുടെ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Share transfers must be recorded in the register of members and filed with the ROC. Without this, the transfer isn't legally complete. Send this to a friend starting a shop.",
 cap_mg='Shares kaimattam cheythal mathira, company register-ilum government rekhakalilum update cheyanam. Business thudangan agrahikkunna suhruthinu ithu ayachu kodukkoo.')

duo('ctt323', 'messy_shares', 'B', 'classroom', '3 കാര്യം: \nക്യാപ് ടേബിൾ \nതെറ്റാതിരിക്കാൻ', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ കമ്പനിയിൽ ആർക്കൊക്കെ എത്ര ഷെയർ ഉണ്ടെന്ന കാര്യത്തിൽ ഒരു വ്യക്തതയില്ല.'), ('V', 'V', 'നിമ്മീ, ഇൻവെസ്റ്റർമാർ ഇത് ചോദിച്ചാൽ നമ്മൾ എന്ത് മറുപടി പറയും?'), ('A', 'A', 'എക്സൽ ഷീറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ROC ഫയലിംഗും എപ്പോഴും ഒരേപോലെയായിരിക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'രേഖകൾ കൃത്യമാക്കിയാൽ \nനിക്ഷേപം എളുപ്പമാകും', topics.CTAS['cap'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ കമ്പനിയുടെ ഷെയർ ഹോൾഡിംഗ് വിവരങ്ങൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Keep your cap table accurate by syncing Excel sheets, member registers, and ROC filings. What questions do you have about this? Comment below, and we will answer.',
 cap_mg='Companyude share details krithyayi sookshikkan ee 3 karyangal shradhikkoo. Ningalkku ithil enthu samshayamanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

