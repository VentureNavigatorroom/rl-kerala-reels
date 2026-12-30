# clause: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld080', 'dev_contract', 'B', 'office', 'ആപ്പ് എന്ന് മാത്രം\nഎഴുതിയാൽ മതിയോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് പണിയാൻ കൊടുത്തു. കരാറിൽ ആപ്പ് എന്ന് മാത്രമേ എഴുതിയിട്ടുള്ളൂ.'), ('V', 'V', 'നേഹ, ഡെലിവറബിൾ എന്ന് വെച്ചാൽ എന്തൊക്കെ കിട്ടണം എന്ന് എഴുതിയില്ലേ?'), ('A', 'A', 'ഇല്ല. ഫീച്ചറുകളും ഓരോ ഘട്ടത്തിൽ കിട്ടേണ്ട കാര്യങ്ങളും കൃത്യമായി വേണം.'), ('V', 'wide', 'സ്കോപ്പ് വ്യക്തമല്ലെങ്കിൽ ഓരോ പുതിയ മാറ്റത്തിനും പണം അധികം വരും.')],
 'കൃത്യമായ സ്കോപ്പ്\nകരാറിൽ വേണം', topics.CTAS['clause'][1], theme='faq',
 cap_ml='കരാറിൽ വെറുതെ ഒരു ആപ്പ് എന്ന് മാത്രം എഴുതരുത്. എന്തൊക്കെ ഫീച്ചറുകൾ വേണമെന്നും ഓരോ ഘട്ടത്തിൽ എന്തൊക്കെ കിട്ടണമെന്നും കൃത്യമായി എഴുതണം. ഇല്ലെങ്കിൽ അധികം പണം നൽകേണ്ടി വരും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="Don't just write 'build an app' in your contract. Define specific features and deliverables clearly to avoid extra costs later. What questions do you have about this? Comment below and we will make a reel for the best ones.",
 cap_mg='Kararil veruthe oru app ennu mathram ezhutharuthu. Enthokke features venamennum oro ghattathil enthokke kittanamennum krithyamayi ezhuthanam. Illenkil adhikam panam nalkendi varum. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('cld082', 'about_to_sign', 'B', 'rooftop', 'ബാധ്യതയ്ക്ക്\nപരിധിയില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ഈ കരാറിൽ അൺലിമിറ്റഡ് ലയബിലിറ്റി എന്നാണ് എഴുതിയിരിക്കുന്നത്.'), ('V', 'V', 'ആര്യേ, അത് വലിയ അപകടമാണ്. നഷ്ടം വന്നാൽ നിങ്ങളുടെ ആസ്തിയെ ബാധിക്കും.'), ('A', 'A', 'നൽകിയ തുകയിലേക്ക് ബാധ്യത പരിമിതപ്പെടുത്തി ഒരു പരിധി വെക്കണം.'), ('V', 'wide', 'ഇൻഡയറക്ട് ലോസ് എന്ന ഭാഗം ഒഴിവാക്കാൻ എപ്പോഴും ശ്രദ്ധിക്കണം.')],
 'ബാധ്യതയ്ക്ക്\nലിമിറ്റ് വെക്കാം', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കരാറുകളിൽ അൺലിമിറ്റഡ് ലയബിലിറ്റി എന്ന വാക്ക് ശ്രദ്ധിക്കുക. ഇത് നിങ്ങളുടെ ബിസിനസിനെ വലിയ തകർച്ചയിലേക്ക് എത്തിക്കാം. ബാധ്യതകൾ എപ്പോഴും ഒരു പരിധിക്കുള്ളിൽ നിർത്തുക. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Watch out for 'unlimited liability' clauses in contracts. They can lead your business to ruin. Always cap your liabilities to a specific amount. Send this video to your friend.",
 cap_mg='Kararukalil unlimited liability enna vakku shraddhikkuka. Ithu ningalude businessine valiya thakarchayilekku ethikkam. Baadhyathakal eppozhum oru paridhikkullil nirthuka. Ee video ningalude suhruthinu ayachu kodukkoo.')

duo('cld083', 'dev_contract', 'B', 'library', 'സോഴ്സ് കോഡ്\nകയ്യിലുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ഡെവലപ്പർ ആപ്പ് പണിഞ്ഞു തന്നു. പക്ഷേ സോഴ്സ് കോഡ് തരുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം നൽകിയാൽ IP കമ്പനിക്ക് കിട്ടുമെന്ന് കരാറിൽ എഴുതിയിട്ടില്ലേ?'), ('A', 'A', 'ഇല്ല. സോഴ്സ് കോഡ് കമ്പനിക്ക് കൈമാറുമെന്ന് കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'പണം മുഴുവൻ നൽകിയാൽ ഉടമസ്ഥാവകാശം മാറുന്ന വരികൾ ചേർക്കണം.')],
 'സോഴ്സ് കോഡ്\nനിങ്ങളുടെ അവകാശം', topics.CTAS['clause'][0], theme='faq',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ പണി കഴിഞ്ഞാൽ സോഴ്സ് കോഡ് നിങ്ങളുടെ കമ്പനിക്ക് ലഭിക്കണം. കരാറിൽ IP അസൈൻമെന്റ് എന്ന വരി ഉണ്ടെന്ന് ഉറപ്പാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Once software is built, the source code should belong to your company. Ensure there is an IP assignment clause in your contract. Comment CLAUSE for more info.',
 cap_mg='Software pani kazhinjal source code ningalude companykku labhikkanam. Kararil IP assignment enna vari undennu urappakkuka. Kooduthal vivarangalkku comment CLAUSE.')

duo('cld084', 'lease_franchise', 'A', 'home', 'കട പൂട്ടിയാലും\nവാടക നൽകണോ?', [('A', 'wide', 'അരുണേ, ബിസിനസ് ലാഭമല്ല. കട പൂട്ടാൻ നോക്കുമ്പോൾ ലോക്ക് ഇൻ ഉണ്ടെന്ന് ഉടമ.'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് വർഷം ലോക്ക് ഇൻ ഉണ്ടെങ്കിൽ ആ കാലത്തെ വാടക നൽകേണ്ടി വരും.'), ('A', 'A', 'കരാർ ഒപ്പിടുമ്പോൾ ലോക്ക് ഇൻ കാലാവധി കുറയ്ക്കാൻ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'ഡെപ്പോസിറ്റ് തിരികെ കിട്ടാനുള്ള കാര്യങ്ങളും നേരത്തെ വ്യക്തമാക്കണം.')],
 'ലോക്ക് ഇൻ\nശ്രദ്ധിച്ചു ഒപ്പിടൂ', topics.CTAS['clause'][1], theme='new',
 cap_ml='വാടക കരാറിലെ ലോക്ക് ഇൻ പിരീഡ് വലിയൊരു ബാധ്യതയാണ്. ബിസിനസ് നിർത്തിയാലും ആ കാലത്തെ വാടക നൽകേണ്ടി വരും. ഒപ്പിടും മുൻപ് ഇത് ശ്രദ്ധിക്കുക. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ കമന്റ് ചെയ്യൂ.',
 cap_en='The lock-in period in a lease is a major liability. You may have to pay rent even if you close the business. Be careful before signing. Comment if you have doubts.',
 cap_mg='Vadaka kararile lock-in period valiyoru baadhyathayanu. Business nirthiyalum aa kalathe vadaka nalkendi varum. Oppidum munpu ithu shraddhikkuka. Samshayamundenkil comment cheyyoo.')

duo('cld085', 'term_sheet', 'B', 'beach', 'ഇൻവെസ്റ്റർ വരുന്നത്\nപേടിയാണോ?', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർ വരുന്നുണ്ട്. പക്ഷേ ടേം ഷീറ്റിലെ വരികൾ പേടിപ്പിക്കുന്നു.'), ('V', 'V', 'ദിവ്യേ, ലിക്വിഡേഷൻ പ്രിഫറൻസ് എന്ന ഭാഗം ശ്രദ്ധിച്ച് വായിച്ചു നോക്കൂ.'), ('A', 'A', 'കമ്പനി വിൽക്കുമ്പോൾ ആർക്ക് ആദ്യം പണം കിട്ടുമെന്ന് ഇത് തീരുമാനിക്കും.'), ('V', 'wide', '1x നോൺ പാർട്ടിസിപ്പേറ്റിംഗ് ആണ് ഫൗണ്ടർമാർക്ക് എപ്പോഴും നല്ലത്.')],
 'ടേം ഷീറ്റ്\nപഠിച്ചു തുടങ്ങാം', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാരിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ ടേം ഷീറ്റിലെ ഓരോ വാക്കും പ്രധാനമാണ്. ലിക്വിഡേഷൻ പ്രിഫറൻസ് നിങ്ങളുടെ ഷെയറിനെ ബാധിക്കും. കൂടുതൽ അറിയാൻ CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Every word in a term sheet matters when taking investor money. Liquidation preference will affect your shares. Comment CLAUSE to learn more.',
 cap_mg='Investormaril ninnu panam vangumpol term sheetile oro vakkum pradhanamanu. Liquidation preference ningalude share-ine baadhikkum. Kooduthal ariyan comment CLAUSE.')

duo('clt086', 'about_to_sign', 'A', 'classroom', '3 കാര്യം:\nകരാർ ഒപ്പിടുമ്പോൾ', [('A', 'wide', 'ആദർശേ, പുതിയ കരാറിൽ ഒപ്പിടുകയാണ്. എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യം തർക്കങ്ങൾ വന്നാൽ എവിടെ വെച്ച് പരിഹരിക്കണമെന്ന് നോക്കുക.'), ('A', 'A', 'നോൺ കംപീറ്റ് ക്ലോസ് നിയമപരമായി നിലനിൽക്കുമോ എന്ന് പരിശോധിക്കണം.'), ('V', 'wide', 'സ്റ്റാമ്പിംഗ് കൃത്യമായി ചെയ്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കി മാത്രം ഒപ്പിടുക.')],
 'സുരക്ഷിതമായി\nകരാർ ചെയ്യാം', topics.CTAS['clause'][1], theme='tip',
 cap_ml='ഒരു കരാറിൽ ഒപ്പിടുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. ആർബിട്രേഷൻ സ്ഥലം, നോൺ കംപീറ്റ് ക്ലോസ്, സ്റ്റാമ്പിംഗ് എന്നിവ മറക്കരുത്. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ കമന്റ് ചെയ്യൂ.',
 cap_en="Here are 3 key things to check before signing a contract. Don't forget arbitration seat, non-compete clauses, and stamping. Comment if you have questions.",
 cap_mg='Oru kararil oppidunnathinu munpu shraddhikkenda 3 pradhana karyangal ivayanu. Arbitration sthalam, non-compete clause, stamping enniva marakkaruthu. Samshayamundenkil comment cheyyoo.')

