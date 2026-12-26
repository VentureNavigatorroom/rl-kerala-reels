# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd165', 'pre_round', 'B', 'office', 'ആര്ക്ക് എത്ര ഷെയർ എന്ന് എങ്ങനെ\nഅറിയാം?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയിൽ ആർക്കൊക്കെ എത്ര ഓഹരിയുണ്ട് എന്ന് നോക്കണം.'), ('V', 'V', 'നേഹ, അത് അറിയാൻ ക്യാപ് ടേബിൾ പരിശോധിക്കണം.'), ('A', 'A', 'സ്ഥാപകർക്കും നിക്ഷേപകർക്കും ഉള്ള ഓഹരികൾ ഇതിലുണ്ട്.'), ('V', 'wide', 'ഓരോ റൗണ്ട് കഴിയുമ്പോഴും ഈ കണക്ക് മാറിക്കൊണ്ടിരിക്കും.')],
 'കൃത്യമായ കണക്ക്\nകമ്പനിക്ക് അത്യാവശ്യം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയിലെ ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ അറിയാൻ ക്യാപ് ടേബിൾ സഹായിക്കുന്നു. ഇത് എങ്ങനെ പരിശോധിക്കണം എന്ന് നോക്കൂ. ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how a cap table tracks ownership details in a company. Comment CAPTABLE to know more.',
 cap_mg='Kandariyoo enthanu cap table ennathu. Comment cheyyoo CAPTABLE.')

duo('ctd166', 'messy_shares', 'B', 'library', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കൃത്യമാണോ?', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ സ്വന്തം ഓഹരി ഉടമകളുടെ ലിസ്റ്റ് ആണിത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ക്യാപ് ടേബിളും ഈ രജിസ്റ്ററും തമ്മിൽ ഒത്തുപോകണം.'), ('A', 'A', 'ഇവ തമ്മിൽ വ്യത്യാസങ്ങൾ ഉണ്ടായാൽ പ്രശ്നമാണ്.'), ('V', 'wide', 'ഓഹരി വിവരങ്ങൾ എപ്പോഴും കൃത്യമായി സൂക്ഷിക്കുക.')],
 'രേഖകൾ തമ്മിൽ\nപൊരുത്തം വേണം', topics.CTAS['cap'][1], theme='crm',
 cap_ml='രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ക്യാപ് ടേബിളും ഒത്തുപോകേണ്ടത് എങ്ങനെയെന്ന് അറിയാം. ഷെയർസ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep company share records matching properly. Comment SHARES to get details.',
 cap_mg='Register of membersyum cap tableyum shariyakkan enthu cheyyണം. Comment cheyyoo SHARES.')

duo('ctd168', 'demat_due', 'B', 'classroom', 'PAS-3 ഫയലിംഗ് മറന്നുപോയോ?', [('A', 'wide', 'ആദർശേ, ഓഹരികൾ അനുവദിച്ച ശേഷം നൽകേണ്ട റിട്ടേൺ ആണിത്.'), ('V', 'V', 'നിമ്മീ, ആർ.ഒ.സി പോർട്ടലിൽ ഇത് കൃത്യമായി സമർപ്പിക്കണം.'), ('A', 'A', 'ഇത് ചെയ്യാതിരുന്നാൽ പിന്നീട് ബുദ്ധിമുട്ടാകും.'), ('V', 'wide', 'ഓരോ ഓഹരി മാറ്റത്തിന് ശേഷവും ഇത് വേണം.')],
 'ഫയലിംഗ് സമയം\nതെറ്റിക്കരുത്', topics.CTAS['cap'][1], theme='faq',
 cap_ml='PAS-3 ഫയലിംഗിന്റെ പ്രാധാന്യം എന്താണെന്ന് നോക്കൂ. ഷെയർസ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn about PAS-3 filing with ROC after share allotment. Comment SHARES.',
 cap_mg='PAS-3 filing kurichu ariyan sharesthekku varoo. Comment cheyyoo SHARES.')

duo('ctt169', 'founder_split', 'A', 'metro', '3 കാര്യം: പുതിയ നിക്ഷേപം വരുമ്പോൾ', [('A', 'wide', 'കിരണേ, പുതിയ നിക്ഷേപകർ വരുമ്പോൾ പഴയ ഓഹരികൾ കുറയും.'), ('V', 'V', 'അഞ്ജലീ, ഇതിനെ ഡൈല്യൂഷൻ എന്നാണ് ലളിതമായി പറയുന്നത്.'), ('A', 'A', 'എല്ലാ ഉടമകളുടെയും ശതമാനം അതുപോലെ മാറും.'), ('V', 'wide', 'ഈ കണക്കുകൾ മുൻകൂട്ടി മനസ്സിലാക്കണം.')],
 'ഓഹരി കണക്കുകൾ\nശ്രദ്ധയോടെ കൈകാര്യം ചെയ്യൂ', topics.CTAS['cap'][0], theme='tip',
 cap_ml='നിക്ഷേപം വരുമ്പോൾ ഓഹരി ശതമാനം എങ്ങനെ മാറുന്നു എന്ന് അറിയാം. ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand how new investment affects your share percentage. Comment CAPTABLE.',
 cap_mg='New investment varumbol share engane marum. Comment cheyyoo CAPTABLE.')

duo('ctd171', 'messy_shares', 'A', 'office', 'ഡ്യൂ ഡിലിജൻസിൽ കണക്ക് തെറ്റിയാൽ?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപകർ പരിശോധന നടത്തുമ്പോൾ രേഖകൾ നോക്കും.'), ('V', 'V', 'നേഹ, ക്യാപ് ടേബിളും മറ്റു ഫയലുകളും തമ്മിൽ ഒക്കണം.'), ('A', 'A', 'ചെറിയൊരു വ്യത്യാസം പോലും വലിയ തടസ്സമാകും.'), ('V', 'wide', 'കണക്കുകൾ എല്ലാം ഒന്നിച്ച് കൃത്യമായി വെക്കുക.')],
 'കണക്കിലെ പിഴവ്\nവലിയ പ്രശ്നം', topics.CTAS['cap'][0], theme='new',
 cap_ml='നിക്ഷേപകരുടെ പരിശോധനയ്ക്ക് കമ്പനി എങ്ങനെ തയ്യാറെടുക്കണം എന്ന് അറിയാം. ഇത് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Prepare your company records for investor due diligence. Send this to a friend starting a business.',
 cap_mg='Investor varumbol records engane set cheyyam. Send this to your business partner.')

desk('ctk004', 'pre_round', 'A', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ\nകണക്ക് തെറ്റുമോ?', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർ വരുമ്പോൾ എന്റെ കമ്പനിയുടെ ക്യാപ് ടേബിൾ പണി തരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ക്യാപ് ടേബിളും കമ്പനിയുടെ രേഖകളും ഒത്തു നോക്കണം.'), ('W', 'close', 'എക്സൽ ഷീറ്റിൽ എല്ലാം കറക്റ്റ് അല്ലേ?'), ('K', 'panel:docs', 'കാവ്യ ചെയ്തത് എക്സൽ ഷീറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഒരേപോലെ സൂക്ഷിക്കുകയാണ്.'), ('K', 'panel:tick', 'ഓരോ ഷെയർ ഇഷ്യു ചെയ്യുമ്പോഴും ROC യിൽ ഫോം PAS-3 നൽകി.'), ('W', 'think:warning', 'ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലീജൻസ് ചെയ്യുമ്പോൾ ഇത് നോക്കുമോ?'), ('K', 'panel:search', 'തീർച്ചയായും. ക്യാപ് ടേബിളും ROC ഫയലിംഗും തമ്മിൽ വ്യത്യാസം ഉണ്ടായാൽ അത് റെഡ് ഫ്ലാഗ് ആണ്.'), ('K', 'panel:scale', 'പുതിയ റൗണ്ടിന് മുമ്പ് രേഖകൾ കൃത്യമാണെന്ന് പരിശോധിക്കുക.'), ('W', 'gag:shake', 'അയ്യോ, ഞാൻ ഉടനെ രേഖകൾ ഒന്ന് കൂടി ചെക്ക് ചെയ്യാം!'), ('K', 'wide', 'ശരിയാണ്, കണക്കുകൾ കൃത്യമായാൽ ഇൻവെസ്റ്റർമാരുടെ പരിശോധന എളുപ്പമാകും.'), ('W', 'close', 'വളരെ നന്ദി, ഇത് വലിയൊരു ഉപകാരമായി.')],
 'ക്യാപ് ടേബിൾ കൃത്യം.\nഇൻവെസ്റ്റർ ഹാപ്പി.', topics.CTAS['cap'][0], example='കാവ്യ', theme='faq', opener='laptop',
 cap_ml='കമ്പനിയുടെ ക്യാപ് ടേബിളും ROC രേഖകളും ഒത്തുപോകേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലീജൻസിന് ഇത് വളരെ പ്രധാനമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Why cap table reconciliation with ROC records matters for your startup during investor due diligence. What is your biggest doubt about this?',
 cap_mg='സ്റ്റാർട്ടപ്പ് ഇൻവെസ്റ്റ്മെന്റും ക്യാപ് ടേബിളും തമ്മിലുള്ള ബന്ധം എന്താണ്?')
