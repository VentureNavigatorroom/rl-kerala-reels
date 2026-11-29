# clause tips 02 (29 Nov), theme="tip", as duo3d scenes. Facts only from topics.FACTS_CLAUSE. General information, not legal advice.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CLAUSE, CTA_REDFLAG = topics.CTA_CLAUSE, topics.CTA_REDFLAG

duo('clt002', 'about_to_sign', 'A', 'gulfoffice', 'ദുബായിൽ ഇരുന്ന്\nനാട്ടിലെ കരാർ\nഒപ്പിടാമോ?', [('A', 'wide', 'ആസിഫേ, കൊച്ചിയിലെ വെണ്ടർ കരാർ ഒപ്പിടാൻ നാട്ടിൽ പോകണോ?'), ('V', 'V', 'ഷഹാനാ, വേണ്ട. ഇലക്ട്രോണിക് കരാറുകളും ആധാർ ഇ-സൈനും ഐടി ആക്ട് പ്രകാരം സാധുവാണ്.'), ('A', 'A', 'എല്ലാത്തിനും പറ്റുമോ?'), ('V', 'V', 'ഇല്ല. വിൽപത്രം, സ്ഥലം വിൽപന പോലുള്ളവയ്ക്ക് ഒഴിവുണ്ട്. ബിസിനസ് കരാറുകൾക്ക് സാധാരണ പറ്റും.'), ('A', 'wide', 'ഇ-സൈൻ ചെയ്താലും സ്റ്റാമ്പ് ഡ്യൂട്ടി മറക്കരുത്.')],
 'ഇ-സൈൻ സാധു,\nസ്റ്റാമ്പ് മറക്കരുത്', CTA_CLAUSE, theme='tip',
 cap_ml='ഇലക്ട്രോണിക് കരാറുകളും ആധാർ ഇ-സൈനും ഐടി ആക്ട് പ്രകാരം സാധുവാണ്; വിൽപത്രം, സ്ഥലം വിൽപന പോലുള്ളവയ്ക്ക് ഒഴിവുണ്ട്. സ്റ്റാമ്പ് ഡ്യൂട്ടി മറക്കരുത്. പൊതു വിവരം മാത്രം. ഗൾഫിലുള്ള സുഹൃത്തിന് അയക്കൂ.',
 cap_en="Signing a Kochi vendor contract from Dubai? Electronic contracts and Aadhaar eSign are valid under the IT Act, with exceptions such as wills and property sales. Don't forget the stamp duty. General information, not legal advice. Send this to a friend in the Gulf.",
 cap_mg='Electronic karaarukalum Aadhaar eSign-um IT Act prakaaram saadhuvaanu; vilpathram, sthalam vilpana pole ullavaykku ozhivundu. Stamp duty marakkaruthu. Pothu vivaram maathram. Gulf-il ulla suhruthinu ayakku.')

duo('clt003', 'term_sheet', 'B', 'library', 'ഡ്രാഗ്-അലോങ്:\nഒപ്പിടും മുമ്പ്\n2 ചോദ്യം', [('V', 'wide', 'ഗ്രീഷ്മേ, ടേം ഷീറ്റിൽ ഡ്രാഗ്-അലോങ് ഉണ്ട്. ഭൂരിപക്ഷം വിറ്റാൽ ഞങ്ങളും വിൽക്കണം എന്ന്.'), ('A', 'A', 'അനൂപേ, രണ്ട് കാര്യം ചോദിക്കൂ. ഒന്ന്, കുറഞ്ഞത് എത്ര നിരക്കിൽ മാത്രം എന്ന മിനിമം.'), ('V', 'V', 'രണ്ട്?'), ('A', 'A', 'എത്ര ശതമാനം ഷെയർഹോൾഡർമാർ സമ്മതിക്കണം എന്ന പരിധി. ഫൗണ്ടർമാരെയും അതിൽ ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'മിനിമവും പരിധിയും ഇല്ലാത്ത ഡ്രാഗ് റെഡ് ഫ്ലാഗ്.')],
 'മിനിമവും പരിധിയും\nഎഴുതിക്കൂ', CTA_REDFLAG, theme='tip',
 cap_ml='ടേം ഷീറ്റിലെ ഡ്രാഗ്-അലോങ്: ഭൂരിപക്ഷം വിറ്റാൽ മറ്റുള്ളവരും വിൽക്കണം. മിനിമം വിൽപന നിരക്കും സമ്മതിക്കേണ്ടവരുടെ പരിധിയും എഴുതിക്കൂ. പൊതു വിവരം മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Drag-along means if the majority sells, everyone must sell. Before you sign, ask for two things: a minimum sale amount per share and a threshold of shareholders who must agree, ideally including the founders. General information, not legal advice. Save this.",
 cap_mg='Term sheet-ile drag-along: bhooripaksham vittaal mattullavarum vilkkanam. Minimum vilpana nirakkum sammathikkendavarude parithiyum ezhuthikku. Pothu vivaram maathram. Ithu save cheyyu.')

duo('clt004', 'about_to_sign', 'A', 'bakery', 'വിതരണക്കാരൻ:\n"കരാർ കഴിഞ്ഞാലും\nഎതിരാളിക്ക് വിൽക്കരുത്"', [('A', 'wide', 'സാബുവേട്ടാ, ബേക്കറി ചെയിൻ കരാറിൽ ഒരു വരി: കരാർ കഴിഞ്ഞ് രണ്ട് വർഷം അവരുടെ എതിരാളികൾക്ക് കേക്ക് കൊടുക്കരുത്.'), ('V', 'V', 'ജിഷേ, കരാർ കഴിഞ്ഞുള്ള അത്തരം നിയന്ത്രണം സെക്ഷൻ 27 പ്രകാരം ആ അളവിൽ സാധുവല്ല, ഗുഡ്‌വിൽ വിൽക്കുമ്പോൾ ഒഴികെ.'), ('A', 'A', 'കരാർ ഉള്ളപ്പോഴോ?'), ('V', 'V', 'കരാർ കാലത്തുള്ള നിയന്ത്രണം സാധാരണ ശരിയാണ്. എങ്കിലും എപ്പോഴും അസാധു എന്ന് കരുതരുത്.'), ('A', 'wide', 'ഒപ്പിടും മുമ്പ് ആ വരിയുടെ കാലം ചോദിക്കൂ.')],
 'കരാർ കാലം വേറെ,\nകഴിഞ്ഞുള്ളത് വേറെ', CTA_CLAUSE, theme='tip',
 cap_ml='ബിസിനസ് കരാറിൽ കരാർ കഴിഞ്ഞുള്ള നോൺ-കോംപീറ്റ് സെക്ഷൻ 27 പ്രകാരം ആ അളവിൽ സാധുവല്ല, ഗുഡ്‌വിൽ വിൽക്കുമ്പോൾ ഒഴികെ. കരാർ കാലത്തുള്ള നിയന്ത്രണം സാധാരണ ശരിയാണ്. എപ്പോഴും അസാധു എന്ന് കരുതരുത്. പൊതു വിവരം മാത്രം. നിങ്ങളുടെ കരാറിൽ ഇങ്ങനെ ഉണ്ടോ?',
 cap_en="A bakery chain's contract says Jisha can't supply its rivals for two years after the contract ends. Under Section 27, a restraint after the contract is void to that extent, except on sale of goodwill; restraints during the contract are generally fine. Never assume 'always void'. General information, not legal advice. Is this in yours?",
 cap_mg='Business karaaril karaar kazhinjulla non-compete Section 27 prakaaram aa alavil saadhuvalla, goodwill vilkkumpol ozhike. Karaar kaalathulla niyanthranam saadhaarana shariyaanu. Eppozhum asaadhu ennu karutharuthu. Pothu vivaram maathram. Ningalude karaaril ingane undo?')

duo('clt005', 'dev_contract', 'B', 'garage', 'ക്ലയന്റ് ലിസ്റ്റ്\nവെണ്ടർക്ക് കൊടുത്തു.\nകരാറിൽ ഒരു വരി ഇല്ല', [('V', 'wide', 'ഐശ്വര്യേ, മാർക്കറ്റിംഗ് ഏജൻസിക്ക് നമ്മുടെ മുഴുവൻ കസ്റ്റമർ ലിസ്റ്റും കൊടുത്തു. കരാറിൽ രഹസ്യം സൂക്ഷിക്കണം എന്ന് ഒന്നുമില്ല.'), ('A', 'A', 'ജിതിനേ, ഇന്ന് തന്നെ ഒരു കോൺഫിഡൻഷ്യാലിറ്റി ക്ലോസ് ചേർക്കാൻ പറയൂ.'), ('V', 'V', 'അതിൽ എന്ത് വേണം?'), ('A', 'A', 'എന്താണ് രഹസ്യം, എത്ര കാലം, ജോലി കഴിഞ്ഞാൽ ഡാറ്റ തിരിച്ചോ നശിപ്പിച്ചോ.'), ('V', 'wide', 'ഡാറ്റ കൊടുക്കും മുമ്പ് രഹസ്യ ക്ലോസ്.')],
 'ഡാറ്റ കൊടുക്കും മുമ്പ്\nരഹസ്യ ക്ലോസ്', CTA_CLAUSE, theme='tip',
 cap_ml='വെണ്ടർക്ക് കസ്റ്റമർ ഡാറ്റ കൊടുക്കും മുമ്പ് കരാറിൽ കോൺഫിഡൻഷ്യാലിറ്റി ക്ലോസ്: എന്താണ് രഹസ്യം, എത്ര കാലം, ജോലി കഴിഞ്ഞാൽ ഡാറ്റ തിരിച്ചോ നശിപ്പിച്ചോ. പൊതു വിവരം മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Jithin handed the whole customer list to a marketing agency, and the contract has no confidentiality clause. Add one before sharing data: what is confidential, for how long, and that data is returned or destroyed when the work ends. General information, not legal advice. Save this.",
 cap_mg='Vendor-kku customer data kodukkum mumpu karaaril confidentiality clause: enthaanu rahasyam, ethra kaalam, joli kazhinjaal data thiricho nashippicho. Pothu vivaram maathram. Ithu save cheyyu.')
