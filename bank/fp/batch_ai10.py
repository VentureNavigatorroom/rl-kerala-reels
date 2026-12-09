# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd055', 'investor_pitch', 'B', 'office', '3 വർഷത്തെ പ്രൊജക്ഷൻ ചോദിച്ചു,\nആദ്യം മാസം തോറും വേണം.', [('A', 'wide', 'രാഹുലേ, ബാങ്കിൽ ലോണിന് ചെന്നപ്പോൾ പ്രൊജക്ഷൻ ചോദിച്ചു.'), ('V', 'V', 'നേഹ, ആദ്യ വർഷം മാത്രം മാസം തോറും വേണമെന്നോ?'), ('A', 'A', 'അതെ, റിവ്യൂ ചെയ്യാൻ മാസം തോറും വേണം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ പിന്നെ കാര്യങ്ങൾ എളുപ്പമാണ്.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്ക് ലോണിന് വേണം', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനും ഗ്രാന്റിനും പ്രൊജക്ഷൻ എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കാം. ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്കുകൾ വളരെ പ്രധാനമാണ്. നിങ്ങളുടെ ബിസിനസ് പ്ലാനിൽ ഇത് ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ?',
 cap_en="Let's look at how to prepare projections for bank loans and grants. Month-by-month numbers for the first year are crucial. Have you included this in your business plan?",
 cap_mg='Bank loanum grantinum projection eppadi thayarakkanam ennu nokkam. Aadhyam varsham masam thorulla kanakukal valare pradhanamanu. Ningalude business planil ithu ulppaduthitundo?')

duo('fpd056', 'bank_loan', 'A', 'library', 'കണക്കിൽ വെറുതെ ലാഭം കാണിച്ചാൽ\nബാങ്ക് വിശ്വസിക്കുമോ?', [('A', 'wide', 'അനൂപേ, വളരെ വലിയ വരുമാനമാണ് പ്രൊജക്ഷനിൽ കൊടുത്തത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, യഥാർത്ഥ കണക്കുകളുമായി ഇതിന് പൊരുത്തമില്ല.'), ('A', 'A', 'റിവ്യൂ ചെയ്യുമ്പോൾ ഈ വ്യത്യാസം പെട്ടെന്ന് പിടിക്കും.'), ('V', 'wide', 'യഥാർത്ഥ ട്രാക്ഷനുമായി ബന്ധപ്പെട്ട പ്രൊജക്ഷൻ നൽകുക.')],
 'വ്യാജ കണക്കുകൾ\nവിശ്വാസ്യത തകർക്കും', topics.CTAS['fp'][1], theme='crm',
 cap_ml='വരുമാനവും ചെലവുകളും കൃത്യമായി കണക്കാക്കി പ്രൊജക്ഷൻ തയ്യാറാക്കുക. നിങ്ങളുടെ ബിസിനസ് വളർച്ചയ്ക്ക് അനുസരിച്ചുള്ള കണക്കുകൾ നൽകുക. നിങ്ങളുടെ പ്രൊജക്ഷൻ എത്ര വർഷത്തേക്കാണ്?',
 cap_en='Prepare projections by accurately calculating revenue and costs. Provide numbers that match your business growth. How many years is your projection for?',
 cap_mg='Varumanavum chelavukalum kuryamayi kanakaki projection thayarakkuka. Ningalude business valarchakku anusaricha kanakukal nalkuka. Ningalude projection ethra varshathekanu?')

duo('fpd057', 'grant_application', 'A', 'rooftop', 'ഗ്രാന്റ് പാനൽ ചോദിക്കുന്നത്\nഈ മൂന്ന് കാര്യങ്ങൾ.', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് അപേക്ഷയിൽ എല്ലാ വിവരങ്ങളും നൽകിയിട്ടുണ്ട്.'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്തിനാണ് വീണ്ടും പ്രൊജക്ഷൻ ചോദിക്കുന്നത്?'), ('A', 'A', 'റവന്യൂ ഡ്രൈവേഴ്സ്, കോസ്റ്റ്, കാഷ് ഫ്ലോ എന്നിവ നോക്കാനാണ്.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങൾ കൂടെ വെക്കണം.')],
 'വ്യക്തമായ കണക്കുകൾ\nപാനലിന് മുന്നിൽ വെക്കുക', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഗ്രാന്റ് പാനലിന് മുന്നിൽ പ്രൊജക്ഷൻ അവതരിപ്പിക്കുമ്പോൾ റവന്യൂ ഡ്രൈവേഴ്സും കാഷ് ഫ്ലോയും വ്യക്തമാക്കണം. ഇത് അപേക്ഷയുടെ അംഗീകാരം എളുപ്പമാക്കും. നിങ്ങൾ ഗ്രാന്റിനായി അപേക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='When presenting projections to a grant panel, clearly state revenue drivers and cash flow. This makes approval easier. Have you applied for a grant yet?',
 cap_mg='Grant panelinu munnil projection avatharipikkumbol revenue driversum cash flowum vyakthamakkanam. Ithu abpekshayude angeekaram eluppamakkum. Ningal grantinayi abpekshichitundo?')

duo('fpt058', 'early_revenue', 'B', 'metro', '3 കാര്യം:\nപ്രൊജക്ഷനിൽ ഒരിക്കലും ഒഴിവാക്കരുത്.', [('A', 'wide', 'കിരണേ, ബിസിനസ് തുടങ്ങുമ്പോൾ പലരും പ്രൊജക്ഷൻ തെറ്റിക്കാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, എന്തൊക്കെയാണ് നമ്മൾ പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ബ്രേക്ക്-ഈവൻ പോയിന്റും ക്യാഷ് ഫ്ലോയും എഴുതി തയ്യാറാക്കണം.'), ('V', 'wide', 'യഥാർത്ഥ ട്രാക്ഷനെ അടിസ്ഥാനമാക്കി മാത്രം കണക്കുകൾ ഇടുക.')],
 'ശരിയായ കണക്കുകൾ\nബിസിനസ് സുരക്ഷിതമാക്കും', topics.CTAS['fp'][1], theme='tip',
 cap_ml='പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ബ്രേക്ക്-ഈവൻ, ക്യാഷ് ഫ്ലോ, റവന്യൂ ഡ്രൈവേഴ്സ് എന്നിവ കൃത്യമായി ഉൾപ്പെടുത്തണം. ഈ മുൻകരുതലുകൾ ബിസിനസിന് വളരെ അത്യാവശ്യമാണ്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാമോ?',
 cap_en='When preparing projections, accurately include break-even, cash flow, and revenue drivers. These precautions are essential for the business. Do you know more about this?',
 cap_mg='Projection thayarakkumbol break-even, cash flow, revenue drivers enniva kuryamayi ulppaduthanam. Ee munkaruthalukal businessinu valare athyavashamanu. Ithinukuzhichu kooduthal ariyamo?')

duo('fpd059', 'pre_revenue', 'A', 'home', 'കൈയിൽ വരുമാനമില്ലെങ്കിൽ പിന്നെ\nഎന്തിന് പ്രൊജക്ഷൻ?', [('A', 'wide', 'അരുണേ, ഇതുവരെ വരുമാനമൊന്നും വന്നിട്ടില്ല.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തിനാണ് മൂന്ന് വർഷത്തെ പ്രൊജക്ഷൻ?'), ('A', 'A', 'ഭാവിയിലെ ചെലവുകളും വളർച്ചയും കാണിക്കാനാണ്.'), ('V', 'wide', 'ഇൻവെസ്റ്റർമാർ ഇത് ചോദിക്കുന്നത് സ്വാഭാവികമാണ്.')],
 'വരുമാനമില്ലെങ്കിലും\nപ്രൊജക്ഷൻ നിർബന്ധമാണ്', topics.CTAS['fp'][0], theme='crm',
 cap_ml='വരുമാനം തുടങ്ങുന്നതിന് മുൻപ് തന്നെ പ്രൊജക്ഷൻ തയ്യാറാക്കുന്നത് ഇൻവെസ്റ്റർമാർക്കും ബാങ്കുകൾക്കും ആവശ്യമാണ്. ഭാവിയിലെ പ്ലാനുകൾ വ്യക്തമാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ പ്രൊജക്ഷൻ തയ്യാറാണോ?',
 cap_en='Preparing projections even before generating revenue is necessary for investors and banks. This helps clarify future plans. Is your projection ready?',
 cap_mg='Varumanam thudangunathin munpu thanne projection thayarakkunnathu investorsarkum bankulkum avashyamanu. Bhaviyile planukal vyakthamakkanu ithu sahayikkum. Ningalude projection thayarano?')

duo('fpd060', 'investor_pitch', 'A', 'classroom', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\nഈ കണക്കുകൾ എവിടെ നിന്ന്?', [('A', 'wide', 'ആദർശേ, വളരെ പെട്ടെന്ന് വളരുമെന്ന് പ്രൊജക്ഷനിൽ എഴുതി.'), ('V', 'V', 'നിമ്മീ, എന്നാൽ അതിനുള്ള ട്രാക്ഷൻ എന്താണെന്ന് ചോദിച്ചു.'), ('A', 'A', 'കൈവശമുള്ള കസ്റ്റമർ ഡാറ്റ വെച്ചാണ് കണക്കാക്കിയത്.'), ('V', 'wide', 'കൃത്യമായ അസംപ്ഷൻസ് വെച്ച് വേണം പ്രൊജക്ഷൻ ഉണ്ടാക്കാൻ.')],
 'അടിസ്ഥാനമില്ലാത്ത കണക്കുകൾ\nആരും വിശ്വസിക്കില്ല', topics.CTAS['fp'][1], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ കണക്കുകൾ അവതരിപ്പിക്കുമ്പോൾ വ്യക്തമായ അസംപ്ഷൻസ് ഉണ്ടായിരിക്കണം. വായുവിൽ നിന്നെടുത്ത നമ്പറുകൾ അവർ പെട്ടെന്ന് തിരിച്ചറിയും. നിങ്ങളും ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='When presenting numbers to investors, clear assumptions must be in place. They will quickly spot numbers pulled out of thin air. Do you also watch out for this?',
 cap_mg='Investorsarude munnil kanakukal avatharipikkumbol vyakthumaya assumptions undayirikanam. Vayuvil ninnetutha numberukal avar pettennu thirichariyum. Ningalum ithu shraddha karundo?')

duo('fpd061', 'bank_loan', 'A', 'beach', 'ലോൺ കിട്ടാൻ പ്രൊജക്ഷൻ മാത്രം\nമതിയാകുമോ?', [('A', 'wide', 'നിഖിലേ, ബാങ്കിൽ ലോണിനായി പ്രൊജക്ഷൻ സമർപ്പിച്ചു.'), ('V', 'V', 'ദിവ്യേ, ഇത് മാത്രം മതിയോ അതോ വേറെയും വേണോ?'), ('A', 'A', 'ഒരു പ്രൊജക്റ്റ് റിപ്പോർട്ട് കൂടെ ആവശ്യമായി വന്നേക്കാം.'), ('V', 'wide', 'എല്ലാ രേഖകളും കൃത്യമായി തയ്യാറാക്കി വെക്കുക.')],
 'ഈ സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ഷനൊപ്പം വിശദമായ പ്രൊജക്റ്റ് റിപ്പോർട്ടും ആവശ്യമായി വന്നേക്കാം. ഇത് ലോൺ നടപടികൾ വേഗത്തിലാക്കാൻ സഹായിക്കും. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='For a bank loan, along with projections, a detailed project report may also be required. This helps speed up loan procedures. Send this to a friend who needs to know this info.',
 cap_mg='Bank loaninayi projectionkoppam visadumaya project reportum avashyamayi vannekam. Ithu loan nadapadikal vegathilakkan sahayikkum. Ee vivaram ariyenda suhruthinathu ayachu kodukku.')

