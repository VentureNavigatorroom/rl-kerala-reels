# FP batch 07 (1 Dec): "What is X?" explainers (P&L, cash flow, break-even, revenue drivers, assumptions). Facts only from topics.FACTS_FP.
# Never mention our fee. People, firms, towns and numbers invented.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTION, CTA_FORECAST = topics.CTA_PROJECTION, topics.CTA_FORECAST

duo("fp039", "pre_revenue", "A", "metro", "ഇൻവെസ്റ്റർ:\n\"P&L അയക്കൂ\"\nഅത് ഏത് ഫയൽ?", [
 ("A","wide","കിരണേ, ഇൻവെസ്റ്റർ P&L ചോദിക്കുന്നു. എനിക്ക് ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് മാത്രമേ ഉള്ളൂ."),
 ("V","V","അഞ്ജലീ, P&L എന്നാൽ പ്രോഫിറ്റ് ആൻഡ് ലോസ്. ഒരു കാലയളവിലെ വരുമാനം, ചെലവ്, ബാക്കി ലാഭമോ നഷ്ടമോ."),
 ("A","A","ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് തന്നെ അതല്ലേ?"),
 ("V","wide","അല്ല. സ്റ്റേറ്റ്മെന്റ് പണം വന്നതും പോയതും. P&L ബിസിനസ് ലാഭത്തിലാണോ എന്ന് പറയും. പ്രൊജക്ഷനിൽ മൂന്ന് വർഷത്തേത് വേണം."),
 ("A","A","ആദ്യ വർഷം മാസം തിരിച്ച്, അല്ലേ?"),
 ("V","V","അതെ. ലാഭം ഒരു വരിയിൽ, കാരണം താഴെ എല്ലാ വരിയിലും.")],
 "P&L = വരുമാനം\nമൈനസ് ചെലവ്", CTA_PROJECTION, theme="faq",
 cap_ml="P&L അഥവാ പ്രോഫിറ്റ് ആൻഡ് ലോസ്: ഒരു കാലയളവിലെ വരുമാനവും ചെലവും, ബാക്കി ലാഭമോ നഷ്ടമോ. ഇൻവെസ്റ്റർമാരും ബാങ്കുകളും ചോദിക്കുന്ന പ്രൊജക്ഷനിൽ മൂന്ന് വർഷത്തെ P&L, ആദ്യ വർഷം മാസം തിരിച്ച്. നിങ്ങളുടെ P&L തയ്യാറാണോ?",
 cap_en="P&L means profit and loss: income minus costs for a period, showing profit or loss. Projections that investors and banks ask for carry three years of P&L, month by month for year one. Is yours ready?",
 cap_mg="P&L athava profit and loss: oru kaalayalavile varumaanavum chelavum, baakki laabhamo nashtamo. Investor-maarum bank-ukalum chodikkunna projection-il moonnu varshathe P&L, aadya varsham maasam thirichu. Ningalude P&L thayyaaraano?")

duo("fp040", "early_revenue", "B", "gym", "ലാഭത്തിലാണ് ജിം.\nഎന്നിട്ടും ശമ്പളത്തിന്\nകാശില്ല", [
 ("A","wide","ജസ്റ്റിനേ, P&L പ്രകാരം ജിം ലാഭത്തിലാ. പക്ഷേ ഈ മാസം ട്രെയിനർമാർക്ക് ശമ്പളം കൊടുക്കാൻ കാശില്ല."),
 ("V","V","റിയേ, ഒരു വർഷത്തെ മെമ്പർഷിപ്പ് കോർപ്പറേറ്റിന് കടമായി കൊടുത്തില്ലേ? പണം ഇനിയും വന്നിട്ടില്ലല്ലോ."),
 ("A","A","അതെ, കണക്കിൽ വരുമാനം, കയ്യിൽ ഒന്നുമില്ല."),
 ("V","wide","അതാണ് ക്യാഷ് ഫ്ലോ. പണം എപ്പോൾ വരുന്നു, എപ്പോൾ പോകുന്നു എന്ന കണക്ക്. പ്രൊജക്ഷനിൽ P&L-ന് ഒപ്പം ഇതും വേണം."),
 ("A","A","ലാഭം കടലാസിൽ, ശമ്പളം കാശിൽ."),
 ("V","V","ബിസിനസ് ശ്വസിക്കുന്നത് ക്യാഷ് ഫ്ലോയിലാണ്.")],
 "ലാഭം കടലാസിൽ,\nശമ്പളം കാശിൽ", CTA_FORECAST, theme="faq",
 cap_ml="ക്യാഷ് ഫ്ലോ: പണം എപ്പോൾ വരുന്നു, എപ്പോൾ പോകുന്നു എന്ന കണക്ക്. കടമായി വിറ്റാൽ P&L-ൽ ലാഭം കാണും, കയ്യിൽ പണം ഇല്ലാതാകാം. അതുകൊണ്ട് പ്രൊജക്ഷനിൽ P&L-നൊപ്പം ക്യാഷ് ഫ്ലോയും. നിങ്ങളുടെ കസ്റ്റമർമാർ എത്ര ദിവസം കഴിഞ്ഞാണ് പണം തരുന്നത്?",
 cap_en="Cash flow is when money actually comes in and goes out. Sell on credit and the P&L shows profit while the bank account runs dry, so projections carry cash flow next to the P&L. How long do your customers take to pay?",
 cap_mg="Cash flow: panam eppol varunnu, eppol pokunnu enna kanakku. Kadamaayi vittaal P&L-il laabham kaanum, kayyil panam illaathaakaam. Athukondu projection-il P&L-inoppam cash flow-um. Ningalude customer-maar ethra divasam kazhinjaanu panam tharunnathu?")

duo("fp041", "pre_revenue", "C", "classroom", "\"ബ്രേക്ക്-ഈവൻ\nഎപ്പോ?\"\nഉത്തരം: \"ഉടനെ\"", [
 ("A","wide","ആദർശേ, ഗ്രാന്റ് പാനൽ ചോദിച്ചു ബ്രേക്ക്-ഈവൻ എപ്പോ എന്ന്. ഞാൻ പറഞ്ഞു ഉടനെ എന്ന്."),
 ("V","V","നിമ്മീ, ബ്രേക്ക്-ഈവൻ എന്നാൽ വരുമാനം ചെലവിന് ഒപ്പമെത്തുന്ന പോയിന്റ്. ലാഭവുമില്ല, നഷ്ടവുമില്ല."),
 ("A","A","അത് എനിക്കറിയാം. പക്ഷേ മാസം എത്ര എന്ന് എങ്ങനെ പറയും?"),
 ("V","wide","ട്യൂഷൻ ആപ്പിന് മാസച്ചെലവ് എത്ര, ഒരു കുട്ടിയിൽ നിന്ന് എത്ര ബാക്കി. ചെലവ് തീർക്കാൻ എത്ര കുട്ടികൾ വേണം. അതാണ് ഉത്തരം."),
 ("A","A","ഉടനെ അല്ല, ഇത്ര കുട്ടികൾ ആകുമ്പോൾ."),
 ("V","V","തീയതിയല്ല, എണ്ണം പറയൂ.")],
 "ബ്രേക്ക്-ഈവൻ:\nതീയതിയല്ല, എണ്ണം", CTA_FORECAST, theme="faq",
 cap_ml="ബ്രേക്ക്-ഈവൻ: വരുമാനം ചെലവിന് ഒപ്പമെത്തുന്ന പോയിന്റ്. ഉടനെ എന്നല്ല, മാസച്ചെലവ് തീർക്കാൻ എത്ര കസ്റ്റമർ വേണം എന്ന് കണക്കോടെ പറയൂ. പ്രൊജക്ഷനിൽ ഇത് കാണിക്കണം. നിങ്ങളുടെ ബ്രേക്ക്-ഈവൻ എത്ര കസ്റ്റമറിൽ?",
 cap_en="Break-even is the point where income covers costs. Instead of 'soon', say how many customers cover your monthly costs, with the working shown in your projections. At how many customers do you break even?",
 cap_mg="Break-even: varumaanam chelavinu oppamethunna point. Udane ennalla, maasachelavu theerkkaan ethra customer venam ennu kanakkode parayoo. Projection-il ithu kaanikkanam. Ningalude break-even ethra customer-il?")

duo("fp042", "investor_pitch", "A", "hospital", "\"അടുത്ത വർഷം\nവരുമാനം ഇരട്ടി\"\nഎങ്ങനെ എന്ന് ചോദിച്ചു", [
 ("A","wide","ജോസഫേ, ലാബിന്റെ വരുമാനം അടുത്ത വർഷം ഇരട്ടിയാകും എന്ന് എഴുതി. ഇൻവെസ്റ്റർ ചോദിച്ചു എങ്ങനെ എന്ന്."),
 ("V","V","ലക്ഷ്മീ, വരുമാനം താനേ ഇരട്ടിക്കില്ല. അതിനെ ഓടിക്കുന്നത് എന്താ? അതാണ് റെവന്യൂ ഡ്രൈവർ."),
 ("A","A","എന്ന് വെച്ചാൽ?"),
 ("V","wide","എത്ര രോഗികൾ, ഒരാൾക്ക് ശരാശരി എത്ര ടെസ്റ്റ്, ഓരോ ടെസ്റ്റിന്റെ നിരക്ക്, മാസം എത്ര വളർച്ച. ഇവ ഗുണിച്ചാൽ വരുമാനം."),
 ("A","A","അപ്പോ ഇരട്ടി എന്ന് പറയാൻ രോഗികൾ എവിടെ നിന്ന് എന്ന് കാണിക്കണം."),
 ("V","V","ഫലം അല്ല, കാരണം എഴുതൂ.")],
 "വരുമാനത്തിന്\nകാരണം എഴുതൂ", CTA_PROJECTION, theme="faq",
 cap_ml="റെവന്യൂ ഡ്രൈവർ: വരുമാനം ഉണ്ടാക്കുന്ന ഘടകങ്ങൾ, എത്ര കസ്റ്റമർ, ഒരാൾ എത്ര വാങ്ങുന്നു, നിരക്ക്, വളർച്ച. ഇരട്ടി എന്ന് എഴുതും മുമ്പ് ഇവ കാണിക്കൂ. ട്രാക്ഷനുമായി ബന്ധമില്ലാത്ത വലിയ നമ്പർ വിശ്വാസം കളയും. നിങ്ങളുടെ പ്രധാന ഡ്രൈവർ ഏത്?",
 cap_en="Revenue drivers are what produce revenue: number of customers, how much each buys, the rate, growth. Show them before writing 'double'. Big numbers not tied to traction lose trust. What's your main driver?",
 cap_mg="Revenue driver: varumaanam undaakkunna ghatakangal, ethra customer, oraal ethra vaangunnu, nirakku, valarcha. Irati ennu ezhuthum mumpu iva kaanikkoo. Traction-umaayi bandhamillaatha valiya number viswaasam kalayum. Ningalude pradhaana driver ethu?")

duo("fp043", "bank_loan", "B", "home", "ബാങ്ക് മാനേജർ:\n\"ഈ നമ്പർ\nഎവിടെ നിന്ന്?\"", [
 ("A","wide","അരുണേ, ബാങ്ക് മാനേജർ ഓരോ നമ്പറിലും വിരൽ വെച്ച് ചോദിച്ചു, ഇത് എവിടെ നിന്ന് എന്ന്. എനിക്ക് മറുപടി ഇല്ലായിരുന്നു."),
 ("V","V","സ്നേഹേ, പ്രൊജക്ഷന്റെ കൂടെ അസംപ്ഷൻ ഷീറ്റ് കൊടുത്തോ? ഓരോ നമ്പറിന്റെയും അടിസ്ഥാനം എഴുതിയ പേജ്."),
 ("A","A","ഇല്ല. എല്ലാം എന്റെ തലയിൽ ആയിരുന്നു."),
 ("V","wide","തലയിൽ ഉള്ളത് മാനേജർക്ക് കാണില്ല. കേറ്ററിംഗ് ഓർഡർ ഇത്ര, കാരണം കഴിഞ്ഞ ആറ് മാസം ഇത്ര. ചെലവ് ഇത്ര, കാരണം ഈ ബില്ലുകൾ."),
 ("A","A","നമ്പർ ഒരു വശത്ത്, കാരണം അതിന്റെ അടുത്ത്."),
 ("V","V","എഴുതിയ അസംപ്ഷൻ, പകുതി ചോദ്യം തീരും.")],
 "ഓരോ നമ്പറിനും\nഒരു കാരണം", CTA_FORECAST, theme="faq",
 cap_ml="അസംപ്ഷൻ എന്നാൽ പ്രൊജക്ഷനിലെ ഓരോ നമ്പറിന്റെയും അടിസ്ഥാനം. ബാങ്കും ഇൻവെസ്റ്ററും ആദ്യം ചോദിക്കുന്നത് ഇത് എവിടെ നിന്ന് എന്നാണ്. കാരണങ്ങൾ എഴുതിയ ഷീറ്റ് കൂടെ വെക്കൂ. നിങ്ങളുടെ ഏറ്റവും ദുർബലമായ നമ്പർ ഏത്?",
 cap_en="Assumptions are the basis behind every number in a projection. Banks and investors first ask where a number came from, so attach a written assumptions sheet. Which of your numbers is weakest?",
 cap_mg="Assumption ennaal projection-ile oro number-inteyum adisthaanam. Bank-um investor-um aadyam chodikkunnathu ithu evide ninnu ennaanu. Kaaranangal ezhuthiya sheet koode vekkoo. Ningalude ettavum durbalamaaya number ethu?")
