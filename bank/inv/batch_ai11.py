# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd108', 'family_money', 'B', 'home', 'വീട്ടിൽ നിന്ന് പണം വാങ്ങി\nപേപ്പർ ഒന്നുമില്ലെങ്കിൽ എന്താകും?', [('A', 'wide', 'അരുണേ, അമ്മ തന്ന പണത്തിന് എന്ത് പേപ്പർ വെക്കാൻ?'), ('V', 'V', 'സ്നേഹേ, കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ പ്രശ്നം വരില്ലേ?'), ('A', 'A', 'സുഹൃത്തുക്കളിൽ നിന്നും കുടുംബത്തിൽ നിന്നും വാങ്ങുന്നതും നിക്ഷേപമാണ്.'), ('V', 'wide', 'അതിന് കൃത്യമായ ഷെയറും രേഖകളും തന്നെ വേണം.')],
 'കുടുംബ പണത്തിനും രേഖ വേണം\nഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോൾ അത് നിക്ഷേപമായി കണക്കാക്കാം. കൃത്യമായ രേഖകളും ഷെയറുകളും നൽകുക. ഇത് അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Money from family and friends is still an investment requiring proper shares and documents. Send this to someone who needs to know.',
 cap_mg='Kudumbathil ninno suhruthukkalil ninno panam vangumbol ath nishpepamatttamayi kanakkanam. Krithyaya rekhakalum share-ukalum nalkuka. Ith ariyeenda friendnu ayachu kodukku.')

duo('vd110', 'angel', 'A', 'metro', 'ഏഞ്ചൽ ടാക്സിനെ കുറിച്ച്\nഇപ്പോൾ എന്താണ് അറിയേണ്ടത്?', [('A', 'wide', 'കിരണേ, പുതിയ നിക്ഷേപകൻ വരുന്നുണ്ട്, ടാക്സ് പ്രശ്നമാകുമോ?'), ('V', 'V', 'അഞ്ജലീ, മുമ്പത്തെ പോലെ ടാക്സ് പേടിക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ഇപ്പോൾ ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'എല്ലാ നിക്ഷേപകർക്കും ഇത് ബാധകമാണ്.')],
 'നിയമ മാറ്റങ്ങൾ കൃത്യമായി അറിയുക\nആശങ്കകൾ ഇല്ലാതെ മുന്നോട്ട് പോവുക', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കിയത് നിക്ഷേപകർക്ക് വലിയ ആശ്വാസമാണ്. പുതിയ നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക. ഇത് നിങ്ങളുടെ ബിസിനസ്സ് ഗ്രൂപ്പിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Abolition of angel tax brings great relief for investors. Stay updated with current rules. Send this to your business group.',
 cap_mg='Angel tax ozhivakkiyathu nishpepakarkku valiya ashvasam aanu. Puthiya niyamangal arinju pravarthikkuka. Ith business groupilekku ayachu kodukku.')

duo('vd111', 'cofounder_split', 'A', 'library', 'ഷെയർ ഹോൾഡേഴ്സ് എഗ്രിമെന്റ്\nകമ്പനിയെ ബാധിക്കുമോ?', [('A', 'wide', 'അനൂപേ, രണ്ട് പേരും ഒപ്പിട്ട എഗ്രിമെന്റ് കയ്യിലുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എന്തിനാണ് ആർട്ടിക്കിൾസ് മാറ്റണം എന്ന് പറയുന്നത്?'), ('A', 'A', 'ഷെയർ മാറ്റങ്ങളും മറ്റും കമ്പനിയെ ബാധിക്കണമെങ്കിൽ.'), ('V', 'wide', 'അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതണം.')],
 'എഗ്രിമെന്റ് മാത്രം പോരാ\nആർട്ടിക്കിൾസിലും മാറ്റം വേണം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ഷെയർ ഹോൾഡേഴ്സ് എഗ്രിമെന്റിലെ നിബന്ധനകൾ കമ്പനിയെ പൂർണ്ണമായി ബാധിക്കണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഭേദഗതി വരുത്തണം. കൂടുതൽ വിവരങ്ങൾക്ക് ടേംഷീറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='For shareholder agreement rights to bind the company, they must be written into the Articles of Association. Comment TERMSHEET for details.',
 cap_mg='Shareholders agreementile nibandhanakal companye poornamayi badhikkamenkil Articles of Associationil bhedagathi varuthanam. Comment TERMSHEET.')

duo('vd112', 'founder_raising', 'A', 'library', 'ടേം ഷീറ്റിൽ ഒപ്പിട്ടു\nഇനി കരാറുകൾ എങ്ങനെ?', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്ററുമായി ടേം ഷീറ്റിൽ ഒപ്പിട്ടു കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി അടുത്തതായി എന്ത് രേഖയാണ് ഉണ്ടാക്കേണ്ടത്?'), ('A', 'A', 'ഷെയർ സബ്സ്ക്രിപ്ഷൻ എഗ്രിമെന്റും ഷെയർ ഹോൾഡേഴ്സ് എഗ്രിമെന്റും.'), ('V', 'wide', 'അതാണ് അടുത്ത പടിയായി ചെയ്യേണ്ടത്.')],
 'നിയമപരമായ രേഖകൾ തയ്യാറാക്കുക\nപടിയടിയായി മുന്നോട്ട് പോവുക', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ടേം ഷീറ്റിന് ശേഷം ഷെയർ സബ്സ്ക്രിപ്ഷൻ എഗ്രിമെന്റും ഷെയർ ഹോൾഡേഴ്സ് എഗ്രിമെന്റും ആണ് തയ്യാറാക്കേണ്ടത്. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='After the term sheet comes the share subscription agreement and shareholders agreement. Send this to your entrepreneur friends.',
 cap_mg='Term sheetinu sesham share subscription agreementum share holders agreementum aanu thayarakkendathu. Ith friendsnu ayachu kodukku.')
