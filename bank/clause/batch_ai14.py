# clause: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld093', 'dev_contract', 'A', 'library', 'ആപ്പ് ഉണ്ടാക്കിയാൽ\nസോഴ്സ് കോഡ് ആരുടെ?', [('A', 'wide', 'അനൂപേ, സോഫ്റ്റ്\u200cവെയർ പണി കഴിഞ്ഞു പണം നൽകി, പക്ഷെ അവർ സോഴ്സ് കോഡ് തരുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ IP ആരുടെ കൈവശം ഇരിക്കണം എന്ന് വ്യക്തമായി എഴുതിയിരുന്നോ?'), ('A', 'A', 'പണം നൽകി കഴിഞ്ഞാൽ എല്ലാ ഐപിയും കോഡും കമ്പനിക്ക് നൽകുമെന്ന് എഴുതണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ആപ്പ് നിങ്ങളുടെ ആണെങ്കിലും അതിന്റെ അവകാശം ഡെവലപ്പർക്കായിരിക്കും.')],
 'കോഡ് നിങ്ങളുടെ\nകയ്യിൽ തന്നെ വേണം', topics.CTAS['clause'][1], theme='crm',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ നിർമ്മിക്കുമ്പോൾ സോഴ്സ് കോഡിന്റെ അവകാശം ആർക്കാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം. നിങ്ങളുടെ കരാറിലെ അപകടങ്ങൾ തിരിച്ചറിയാൻ REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When building software, the contract must specify who owns the source code. Comment REDFLAG to identify risks in your agreements.',
 cap_mg='Software nirmikkumpol source codinte avakasham aarkkanennu kararin vyakthamakkanam. Ningalude karari-le apakadangal thirichariyan REDFLAG ennu comment cheyyu.')

duo('cld094', 'about_to_sign', 'A', 'rooftop', 'കരാറിലെ നോൺ-കോംപീറ്റ്\nവാലിഡ് ആണോ?', [('A', 'wide', 'ശ്യാമേ, ജോലി കഴിഞ്ഞു സമാനമായ മറ്റൊരു ബിസിനസ് ചെയ്യരുത് എന്ന് കരാറിൽ എഴുതിയിട്ടുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം ഇത്തരം നിബന്ധനകൾക്ക് വിലക്കുണ്ട്.'), ('A', 'A', 'ബിസിനസ് നടത്തുന്നതിനെ തടയുന്ന കരാറുകൾ നിയമപരമായി നിലനിൽക്കില്ല.'), ('V', 'wide', 'എന്നാൽ ഗുഡ്\u200cവിൽ വിൽക്കുമ്പോഴും കരാർ നിലനിൽക്കുമ്പോഴും ചില നിയന്ത്രണങ്ങൾ വരാം.')],
 'ബിസിനസ് ചെയ്യാനുള്ള\nസ്വാതന്ത്ര്യം തടയാനാവില്ല', topics.CTAS['clause'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്നതിൽ നിന്ന് കരാറുകൾ നിങ്ങളെ തടയുന്നുണ്ടോ? സെക്ഷൻ 27 പ്രകാരം ഇത്തരം നിബന്ധനകൾ പലപ്പോഴും അസാധുവാണ്. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Are contracts preventing you from doing your business? Under Section 27, such clauses are often void. Comment CLAUSE if you have doubts.',
 cap_mg='Ningalude business cheyyunnathil ninnu kararukal ningale thadayunnundo? Section 27 prakaram itharam nibhandhanakal palappozhum asadhuvannu. Samshayamundenkil CLAUSE ennu comment cheyyu.')

duo('clt095', 'lease_franchise', 'B', 'metro', '3 കാര്യം:\nകട വാടകയ്ക്ക് എടുക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, കടയുടെ ലീസ് കരാർ ഒപ്പിടുമ്പോൾ എന്തൊക്കെയാണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, ലോക്ക്-ഇൻ പിരീഡ്, വാടക കൂടുന്ന നിരക്ക്, ഡെപ്പോസിറ്റ് തിരികെ കിട്ടുന്ന രീതി.'), ('A', 'A', 'ബിസിനസ് പൂട്ടിയാലും ലോക്ക്-ഇൻ കാലത്തെ വാടക നൽകേണ്ടി വരുമോ എന്ന് നോക്കണം.'), ('V', 'wide', 'ഓരോ വർഷവും വാടക എത്ര ശതമാനം കൂടുമെന്നും കരാറിൽ വ്യക്തമാക്കണം.')],
 'ലീസ് കരാർ\nശ്രദ്ധിച്ചു ഒപ്പിടൂ', topics.CTAS['clause'][1], theme='tip',
 cap_ml='കടയോ ഓഫീസോ വാടകയ്ക്ക് എടുക്കുമ്പോൾ ലീസ് കരാറിലെ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഇത്തരം റെഡ് ഫ്ലാഗുകളെക്കുറിച്ച് കൂടുതൽ അറിയാൻ REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Pay attention to these points in a lease agreement when renting a shop or office. Comment REDFLAG to know more about such red flags.',
 cap_mg='Kadayo office-o vadakaykk edukumpol lease kararile ee karyangal shredhikkuka. Itharam red flag-ukale kurichu kooduthal ariyan REDFLAG ennu comment cheyyu.')

duo('cld096', 'term_sheet', 'B', 'beach', 'ഇൻവെസ്റ്റർ ചോദിക്കുന്ന\nലിക്വിഡേഷൻ പ്രിഫറൻസ്', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർ വരുന്നത് നല്ലതല്ലേ, എന്തിനാണ് ഈ ലിക്വിഡേഷൻ പ്രിഫറൻസ് പേടിക്കുന്നത്?'), ('V', 'V', 'ദിവ്യേ, കമ്പനി വിൽക്കുമ്പോൾ ആർക്ക് ആദ്യം പണം കിട്ടണം എന്ന് തീരുമാനിക്കുന്നത് ഇതാണ്.'), ('A', 'A', 'പാർട്ടിസിപ്പേറ്റിംഗ് ആണെങ്കിൽ ഇൻവെസ്റ്റർക്ക് വലിയ ലാഭം കിട്ടും, ഫൗണ്ടർക്ക് കുറയും.'), ('V', 'wide', 'വൺ-എക്സ് നോൺ-പാർട്ടിസിപ്പേറ്റിംഗ് ആണ് ഫൗണ്ടർമാർക്ക് എപ്പോഴും ഗുണകരം.')],
 'ഇൻവെസ്റ്റർ കരാറുകൾ\nപഠിച്ചു മാത്രം ഒപ്പിടൂ', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാരിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ ലിക്വിഡേഷൻ പ്രിഫറൻസ് പോലുള്ള നിബന്ധനകൾ ശ്രദ്ധിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When taking money from investors, watch out for terms like liquidation preference. What doubts do you have? Comment below, we will make reels for good questions. Comment CLAUSE.',
 cap_mg='Investormaril ninnu panam vangumpol liquidation preference polulla nibhandhanakal shredhikkkanam. Ningalkk ithil enth samshayamannu? Comment cheyyu, nalla chodyangalkk njangal reel cheyyum. CLAUSE ennu comment cheyyu.')

duo('cld097', 'about_to_sign', 'A', 'classroom', 'മുദ്ര പേപ്പറിൽ\nഒപ്പിട്ടില്ലെങ്കിൽ കരാർ തെറ്റോ?', [('A', 'wide', 'ആദർശേ, സാധാരണ പേപ്പറിൽ കരാർ എഴുതിയാൽ അതിന് നിയമസാധുത ഉണ്ടാവില്ലേ?'), ('V', 'V', 'നിമ്മീ, കരാർ അസാധുവാകില്ല, പക്ഷെ കോടതിയിൽ തെളിവായി ഹാജരാക്കാൻ പ്രയാസമായിരിക്കും.'), ('A', 'A', 'സ്റ്റാമ്പ് ഡ്യൂട്ടിയും പിഴയും അടച്ചാൽ മാത്രമേ കോടതി അത് സ്വീകരിക്കുകയുള്ളൂ.'), ('V', 'wide', 'കേരളത്തിൽ ഇപ്പോൾ ഇ-സ്റ്റാമ്പിംഗ് സൗകര്യം ലഭ്യമാണ്, അത് ഉപയോഗിക്കാം.')],
 'കരാർ കൃത്യമായി\nസ്റ്റാമ്പ് ചെയ്യണം', topics.CTAS['clause'][1], theme='new',
 cap_ml='മുദ്രപ്പത്രത്തിൽ അല്ലാത്ത കരാറുകൾ കോടതിയിൽ ഹാജരാക്കാൻ ബുദ്ധിമുട്ടാണ്. നിങ്ങളുടെ കരാറുകളിലെ നിയമപരമായ പ്രശ്നങ്ങൾ അറിയാൻ REDFLAG എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Agreements not on stamp paper are difficult to produce in court. Comment REDFLAG to know legal issues in your contracts. Send this to a friend starting a business.',
 cap_mg='Muthrappathrathil allatha kararukal kodathiyil hajarakkan budhimuttannu. Ningalude kararukalile niyamaparamaya prashnangal ariyan REDFLAG ennu comment cheyyu. Ningalude business thudanguna suhruthinu ith ayachu kodukku.')
