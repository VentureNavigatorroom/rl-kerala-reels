# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd216', 'pre_round', 'B', 'office', 'ഇൻവെസ്റ്റർ വരും മുമ്പ്\nക്യാപ് ടേബിൾ നോക്കിയോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കമ്പനിയുടെ ക്യാപ് ടേബിൾ ഒന്ന് കാണിക്കാമോ?'), ('V', 'V', 'നേഹ, അതിനെന്താ ഈ എക്സൽ ഷീറ്റിൽ എല്ലാം കൃത്യമായി ഉണ്ട്.'), ('A', 'A', 'എക്സൽ മാത്രം പോരാ ഇത് ROC രേഖകളുമായി ഒത്തുനോക്കണം.'), ('V', 'wide', 'രേഖകൾ തമ്മിൽ മാറ്റം വന്നാൽ ഇൻവെസ്റ്റർ പിന്മാറാൻ സാധ്യതയുണ്ട്.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nനിക്ഷേപം ഉറപ്പാക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ കമ്പനിയിൽ ആർക്കൊക്കെ എത്ര ഓഹരി ഉണ്ടെന്ന് കാണിക്കുന്നതാണ് ക്യാപ് ടേബിൾ. ഇത് വെറും ഒരു എക്സൽ ഷീറ്റിൽ മാത്രം ഒതുങ്ങേണ്ട ഒന്നല്ല. ഇതിലെ കണക്കുകൾ സർക്കാർ രേഖകളുമായി ഒത്തുപോകാറുണ്ടോ?',
 cap_en='A cap table shows who owns how many shares in your company. It must match official government records to be valid during due diligence. Do your records match your excel sheet?',
 cap_mg='Ningalude companyil arkoke ethra shares undennu kanikkunnathaanu cap table. Ithu verum oru excel sheetil mathram othungenda onnalla. Ithinke kanakkukal sarkaar rekhakalumayi othupokaarundo?')

duo('ctd217', 'messy_shares', 'A', 'library', 'വാക്ക് കൊടുത്ത ഓഹരികൾ\nരേഖകളിൽ ഉണ്ടോ?', [('A', 'wide', 'അനൂപേ, ആദ്യകാലത്ത് സഹായിച്ചവർക്ക് കുറച്ച് ഷെയർ നൽകാമെന്ന് പറഞ്ഞിരുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് നിങ്ങൾ കമ്പനിയുടെ രജിസ്റ്ററിൽ രേഖപ്പെടുത്തിയോ?'), ('A', 'A', 'ഇല്ല വെറുതെ ഒരു വാക്ക് പറഞ്ഞതാണ് പിന്നീട് എഴുതാമെന്ന് കരുതി.'), ('V', 'wide', 'വാക്കുകൾക്ക് വിലയില്ല കൃത്യമായി ബോർഡ് അനുമതി വാങ്ങി എഴുതി വെക്കണം.')],
 'വാഗ്ദാനങ്ങൾ രേഖപ്പെടുത്തൂ\nതർക്കങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='തുടക്കകാലത്ത് സഹായിക്കുന്നവർക്ക് ഓഹരികൾ വാഗ്ദാനം ചെയ്യുന്നത് സാധാരണമാണ്. എന്നാൽ ഇത് കൃത്യമായ രേഖകളിൽ വരുത്തിയില്ലെങ്കിൽ പിന്നീട് വലിയ നിയമപ്രശ്നങ്ങൾ ഉണ്ടാകും. നിങ്ങൾ ഇത് എഴുതി വെച്ചിട്ടുണ്ടോ?',
 cap_en='Promising shares to early helpers is common, but verbal promises are risky. Ensure every share allocation is properly documented and board-approved. Have you documented your early promises?',
 cap_mg='Thudakkakaalathu sahayikkunnavarkku shares vagdhaanam cheyyunnathu saadharanamaanu. Ennaal ithu krithyamaya rekhakalil varuthiyillenkil pinnidu valiya niyamaprashnangal undakum. Ningal ithu ezhuthi vechittundo?')

duo('ctd218', 'share_transfer', 'B', 'metro', 'ഷെയർ കൈമാറിയാൽ\nROC അറിയിച്ചോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഓഹരികൾ ഞാൻ മറ്റൊരാൾക്ക് കൈമാറി.'), ('V', 'V', 'അഞ്ജലീ, നല്ലത് പക്ഷെ നിങ്ങൾ PAS-3 ഫോം ഫയൽ ചെയ്തോ?'), ('A', 'A', 'ഷെയർ സർട്ടിഫിക്കറ്റ് കൊടുത്താൽ പോരെ ഫോം നിർബന്ധമാണോ?'), ('V', 'wide', 'ഓഹരികൾ നൽകുമ്പോൾ ROC പോർട്ടലിൽ വിവരം അറിയിക്കേണ്ടത് നിർബന്ധമാണ്.')],
 'ഫയലിംഗ് കൃത്യമാക്കൂ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['cap'][0], theme='new',
 cap_ml='കമ്പനിയിലെ ഓഹരികൾ കൈമാറ്റം ചെയ്യുമ്പോൾ കേവലം സർട്ടിഫിക്കറ്റ് നൽകിയാൽ മാത്രം പോരാ. ഇത് കൃത്യമായി ROC രേഖകളിൽ വരുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം. നിങ്ങൾ അവസാനമായി ഓഹരി കൈമാറിയപ്പോൾ ഫോം നൽകിയോ?',
 cap_en='Transferring shares requires more than just handing over a certificate. You must file the necessary forms like PAS-3 with the ROC to make it official. Did you file your last transfer?',
 cap_mg='Companyile shares kaimattam cheyyumpol kevalam certificate nalkiyaal maathram pora. Ithu krithyamayi ROC rekhakalil varunnundennu urappakkanam. Ningal avasaanamaayi share kaimariyappol form nalkiyo?')

duo('ctd220', 'founder_split', 'B', 'beach', 'നിക്ഷേപം വരുമ്പോൾ\nനിങ്ങളുടെ ഷെയർ കുറയുമോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ എന്റെ 50 ശതമാനം ഓഹരി കൂടുമോ?'), ('V', 'V', 'ദിവ്യേ, ഇല്ല പുതിയ ഷെയർ ഇറക്കുമ്പോൾ നിങ്ങളുടെ ശതമാനം കുറയും.'), ('A', 'A', 'ഇതിനെയാണോ ഡൈല്യൂഷൻ എന്ന് വിളിക്കുന്നത്?'), ('V', 'wide', 'അതെ ഓരോ റൗണ്ട് കഴിയുമ്പോഴും നിലവിലുള്ളവരുടെ ഓഹരി ശതമാനം കുറയും.')],
 'ഡൈല്യൂഷൻ മനസ്സിലാക്കൂ\nകണക്കുകൾ പഠിക്കൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='പുതിയ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ കമ്പനി പുതിയ ഓഹരികൾ നൽകുന്നു. ഇത് നിലവിലുള്ള ഉടമകളുടെ ഓഹരി ശതമാനം കുറയാൻ കാരണമാകും. ഈ മാറ്റങ്ങൾ നിങ്ങളുടെ ക്യാപ് ടേബിളിൽ കൃത്യമാണോ?',
 cap_en='When new investment comes in, your ownership percentage decreases as new shares are issued. This is called dilution. Do you track how each round affects your stake in the cap table?',
 cap_mg='Puthiya nikshepam sweekarikkumpol company puthiya shares nalkunnu. Ithu nilavillulla udamakalude share shathamaanam kurayaan kaaranamaakum. Ee maattangal ningalude cap table-il krithyamano?')

duo('ctd221', 'pre_round', 'B', 'classroom', 'ഇൻവെസ്റ്റർ ചോദിക്കുന്ന\nആ രേഖ ഏതാണ്?', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്റർ നമ്മുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് ചോദിക്കുന്നുണ്ട്.'), ('V', 'V', 'നിമ്മീ, അത് നമ്മുടെ ക്യാപ് ടേബിൾ തന്നെയാണോ?'), ('A', 'A', 'അല്ല കമ്പനി നിയമപ്രകാരം സൂക്ഷിക്കേണ്ട ഔദ്യോഗിക പട്ടികയാണത്.'), ('V', 'wide', 'ക്യാപ് ടേബിളും ഈ രജിസ്റ്ററും തമ്മിൽ എപ്പോഴും ഒത്തുപോകണം.')],
 'രജിസ്റ്റർ സൂക്ഷിക്കൂ\nവിശ്വാസം നേടൂ', topics.CTAS['cap'][1], theme='faq',
 cap_ml='നിക്ഷേപകർ ഡ്യൂ ഡിലിജൻസ് നടത്തുമ്പോൾ നിങ്ങളുടെ ക്യാപ് ടേബിളും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഒത്തുനോക്കും. ഇതിൽ വ്യത്യാസമുണ്ടാകുന്നത് വലിയ തിരിച്ചടിയാകും. ഈ രേഖകൾ കൈവശം വെക്കാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Investors compare your cap table with the Register of Members during due diligence. Any mismatch is a red flag. Send this to a friend who needs to keep their company records straight.',
 cap_mg='Nikshepakar due diligence nadathumpol ningalude cap table-um register of members-um othunokkum. Ithil vyathyasamundakunnathu valiya thirichadiyaakum. Ee rekhakal kaivasham vekkan agrahikkunna suhruthinu ithu ayachu kodukkoo.')

duo('ctt222', 'messy_shares', 'B', 'home', '3 കാര്യം:\nക്യാപ് ടേബിൾ നോക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, നമ്മുടെ ഷെയർ കണക്കുകൾ കൃത്യമാണോ എന്ന് എങ്ങനെ നോക്കും?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം നിങ്ങളുടെ എക്സൽ ഷീറ്റും ROC രേഖകളും ഒത്തുനോക്കണം.'), ('A', 'A', 'പിന്നീട് എല്ലാ അലോട്ട്മെന്റും ഫോം നൽകി എന്ന് ഉറപ്പാക്കണം.'), ('V', 'wide', 'എല്ലാ ഓഹരി ഉടമകളുടെയും പേര് രജിസ്റ്ററിൽ ഉണ്ടെന്നും നോക്കണം.')],
 'കണക്കുകൾ പരിശോധിക്കൂ\nസുരക്ഷിതരാകൂ', topics.CTAS['cap'][0], theme='tip',
 cap_ml='കമ്പനിയുടെ ഉടമസ്ഥാവകാശം വ്യക്തമാക്കുന്ന രേഖകൾ എപ്പോഴും കൃത്യമായിരിക്കണം. എക്സൽ ഷീറ്റും സർക്കാർ രേഖകളും തമ്മിൽ മാറ്റമില്ലെന്ന് ഉറപ്പാക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Ownership records must always be accurate. Ensure your internal sheets match government filings. What doubts do you have about this? Comment below and we will make a reel on good questions.',
 cap_mg='Companyude udamasthavakaasham vyakthamaakkunna rekhakal eppozhum krithyamayirikkanam. Excel sheetum sarkar rekhakalum thammil maattamillenny urappakkuka. Ningalkku ithil enth swapnamannu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

