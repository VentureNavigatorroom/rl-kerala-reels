# inv: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd118', 'founder_raising', 'B', 'office', 'ഇൻവെസ്റ്റർ പണം അയച്ചു. \nഇന്ന് തന്നെ സാധനങ്ങൾ വാങ്ങാമോ?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ പണം അയച്ചു കഴിഞ്ഞു. ഈ കമ്പ്യൂട്ടറുകൾ ഇന്ന് തന്നെ വാങ്ങിക്കൂടെ?'), ('V', 'V', 'നേഹ, വാങ്ങാൻ പറ്റില്ല. PAS-3 എന്ന ഫോം ROC-യിൽ ഫയൽ ചെയ്യണം.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ പണം എടുക്കാമോ?'), ('V', 'wide', 'അതെ, അത് വരെ ആ തുക ബാങ്ക് അക്കൗണ്ടിൽ തന്നെ ഇരിക്കണം.')],
 'പണം വന്ന ഉടനെ \nചെലവാക്കരുത്', topics.CTAS['inv'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ പണം അയച്ച ഉടനെ അത് ബിസിനസ് ആവശ്യങ്ങൾക്ക് ഉപയോഗിക്കാൻ പറ്റില്ല. PAS-3 എന്ന ഫോം ഫയൽ ചെയ്തതിന് ശേഷം മാത്രമേ ഈ പണം തൊടാൻ പാടുള്ളൂ. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് ശ്രദ്ധിച്ചിട്ടുണ്ടോ?',
 cap_en='You cannot use investment funds immediately after they hit your account. Filing form PAS-3 with the ROC is mandatory before spending. Did you follow this rule in your last round?',
 cap_mg='Investor panam ayacha udane athu business avashyangalkku upayogikkan pattilla. PAS-3 enna form file cheytha shesham mathrame ee panam thodan padullu. Ningalude business-il ithu dhrishichittundo?')

duo('vd119', 'nri_investor', 'A', 'gym', 'ഗൾഫിൽ നിന്ന് പണം വന്നു. \nRBI-യെ അറിയിക്കാൻ മറന്നോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ദുബായിലെ കസിൻ 20 ലക്ഷം അയച്ചു. ഇനി ഷെയർ കൊടുത്താൽ പോരെ?'), ('V', 'V', 'റിയാ, പോരാ, വിദേശത്ത് നിന്ന് പണം വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ റിപ്പോർട്ട് ചെയ്യണം.'), ('A', 'A', 'അതിന് പ്രത്യേക ഫോം ഉണ്ടോ?'), ('V', 'wide', 'അതെ, FC-GPR എന്ന റിപ്പോർട്ട് RBI-ക്ക് നൽകണം.')],
 'വിദേശ നിക്ഷേപത്തിന് \nRBI റിപ്പോർട്ട് നിർബന്ധം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്നോ വിദേശത്ത് നിന്നോ പണം സ്വീകരിക്കുമ്പോൾ RBI നിയമങ്ങൾ പാലിക്കണം. FC-GPR റിപ്പോർട്ട് കൃത്യസമയത്ത് നൽകിയില്ലെങ്കിൽ വലിയ ബുദ്ധിമുട്ടാകും. ഇത് അറിയാത്തവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When receiving funds from abroad, RBI reporting is mandatory. Failing to file the FC-GPR report within 30 days can lead to complications. Send this to someone starting up with NRI funds.',
 cap_mg='Gulf-il ninno videshathunno panam sweekarikkumpol RBI niyamangal palikkanam. FC-GPR report krithya samayathu nalkiyillenkil valiya budhimuttakum. Ithu ariyathavarkku ayachu kodukkoo.')

duo('vd120', 'family_money', 'B', 'home', 'വീട്ടുകാർ തന്ന പണം. \nപേപ്പറുകൾ ഒന്നും വേണ്ടേ?', [('A', 'wide', 'അരുണേ, അച്ഛൻ തന്ന ഈ പണം വെച്ച് ബിസിനസ് തുടങ്ങിയാൽ മതിയല്ലോ?'), ('V', 'V', 'സ്നേഹേ, ഇത് ഇൻവെസ്റ്റ്മെന്റ് ആയി കാണിക്കണമെങ്കിൽ കമ്പനി ഷെയർ നൽകണം.'), ('A', 'A', 'അതിന് അഗ്രിമെന്റ് ഒക്കെ വേണോ?'), ('V', 'wide', 'അതെ, ഇൻവെസ്റ്റർ അച്ഛനായാലും SSA, SHA എന്നീ രേഖകൾ കൃത്യമായിരിക്കണം.')],
 'കുടുംബത്തിലെ പണത്തിനും \nരേഖകൾ പ്രധാനം', topics.CTAS['inv'][1], theme='crm',
 cap_ml='കുടുംബാംഗങ്ങളിൽ നിന്ന് വാങ്ങുന്ന പണം വെറും സഹായമല്ല, അതൊരു നിക്ഷേപമാണ്. കൃത്യമായ രേഖകളും ഷെയർ അലോട്ട്\u200cമെന്റും ഉണ്ടെങ്കിൽ ഭാവിയിൽ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം. നിങ്ങളുടെ അനുഭവം എന്താണ്?',
 cap_en='Money from family is an investment, not just help. Having proper agreements and share allotments prevents future disputes. How did you document your family investment?',
 cap_mg='Kudumbamgalil ninnu vanguna panam verum sahayamalla, athoru investment anu. Krithyamaya rekhakalum share allotmentum undenkil bhaviyil prashnangal ozhivakkam. Ningalude anubhavam enthanu?')

duo('vd121', 'angel', 'A', 'metro', 'ഏഞ്ചൽ ടാക്സ് പേടി വേണ്ട. \nപുതിയ മാറ്റം അറിഞ്ഞോ?', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്റർ പണം തന്നാൽ ടാക്സ് അടക്കേണ്ടി വരുമെന്ന് കേട്ടു.'), ('V', 'V', 'അഞ്ജലീ, അത് പഴയ കാര്യമാണ്, ഈ വർഷം മുതൽ ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കി.'), ('A', 'A', 'എല്ലാ ഇൻവെസ്റ്റർമാർക്കും ഇത് ബാധകമാണോ?'), ('V', 'wide', 'അതെ, 2024-25 സാമ്പത്തിക വർഷം മുതൽ ഇത് പൂർണ്ണമായും മാറി.')],
 'ഏഞ്ചൽ ടാക്സ് \nഇനി ചരിത്രം', topics.CTAS['inv'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾക്ക് വലിയ ആശ്വാസമായി ഏഞ്ചൽ ടാക്സ് നിർത്തലാക്കി. ഇനി നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ഈ ടാക്സിനെ പേടിക്കേണ്ടതില്ല. പുതിയ മാറ്റങ്ങൾ ശ്രദ്ധിക്കുന്നുണ്ടോ?',
 cap_en='Angel tax has been abolished, providing huge relief for startups. No more worrying about tax on investments from this financial year. Are you keeping up with these changes?',
 cap_mg='Startuupukalkku valiya ashwasamayi angel tax nirthalaki. Ini nikshepam sweekarikkumpol ee taxine pedikkendathilla. Puthiya mathangal shraddhikunnundo?')

duo('vd122', 'founder_raising', 'A', 'library', 'LLP-യിൽ ഇൻവെസ്റ്റർക്ക് \nഷെയർ നൽകാൻ പറ്റുമോ?', [('A', 'wide', 'അനൂപേ, എന്റെ LLP-യിൽ ഒരു ഇൻവെസ്റ്റർക്ക് ഷെയർ നൽകാൻ നോക്കിയതാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, നടക്കില്ല, LLP-യിൽ ഷെയറുകൾ ഇഷ്യൂ ചെയ്യാൻ നിയമമില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെ പണം വാങ്ങും?'), ('V', 'wide', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി ഇൻവെസ്റ്റ്മെന്റ് എടുക്കാൻ കഴിയൂ.')],
 'ഇൻവെസ്റ്റ്മെന്റിന് \nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='നിക്ഷേപം സ്വീകരിക്കാൻ പ്ലാൻ ഉണ്ടെങ്കിൽ കമ്പനി ടൈപ്പ് ശ്രദ്ധിക്കണം. LLP അല്ലെങ്കിൽ പാർട്ണർഷിപ്പിൽ ഷെയറുകൾ നൽകാൻ കഴിയില്ല. നിങ്ങളുടെ ബിസിനസ് ഏത് ടൈപ്പ് ആണ്?',
 cap_en='If you plan to raise investment, choose your company type wisely. LLPs and partnerships cannot issue shares. What is your current business structure?',
 cap_mg='Nikshepam sweekarikkan plan undenkil company type shraddhikkanam. LLP allenkil partnership-il shares nalkaan kazhiyilla. Ningalude business ethu type anu?')

duo('vt124', 'founder_raising', 'B', 'rooftop', '3 കാര്യം: \nടേം ഷീറ്റിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, ടേം ഷീറ്റ് വന്നാൽ ഉടനെ ഒപ്പിടാമോ?'), ('V', 'V', 'ആര്യേ, അതിലെ നോ-ഷോപ്പ്, കോസ്റ്റ്സ് എന്നിവ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'അവ നിയമപരമായി ബാധകമാണോ?'), ('V', 'wide', 'അതെ, ബാക്കി കാര്യങ്ങൾ നോൺ-ബൈൻഡിംഗ് ആണെങ്കിലും ഇവ നമ്മളെ ബാധിക്കും.')],
 'ടേം ഷീറ്റിലെ \nചെറിയ അക്ഷരങ്ങൾ ശ്രദ്ധിക്കൂ', topics.CTAS['inv'][1], theme='tip',
 cap_ml='ടേം ഷീറ്റ് ഒപ്പിടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ പലപ്പോഴും നമ്മൾ വിട്ടുപോകാറുണ്ട്. എക്സ്ക്ലൂസിവിറ്റി പോലുള്ള കാര്യങ്ങൾ ഗൗരവമായി കാണണം. നിങ്ങൾ ഒരു ടേം ഷീറ്റ് കണ്ടിട്ടുണ്ടോ?',
 cap_en="Don't rush to sign a term sheet. Even if it's non-binding, clauses like exclusivity and costs are legally binding. Have you ever reviewed a term sheet before?",
 cap_mg='Term sheet oppidumpol shraddhikenda karyangal palappozhum namma vittupokarundu. Exclusivity polulla karyangal gauravamayi kananam. Ningal oru term sheet kandittundo?')

