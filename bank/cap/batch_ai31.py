# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd259', 'pre_round', 'A', 'office', 'ആർക്കൊക്കെ എത്ര ഷെയർ\nഎന്ന് എക്സൽ ഷീറ്റിൽ\nമാത്രമാണോ നോക്കുന്നത്?', [('A', 'wide', 'രാഹുലേ, എക്സൽ ഷീറ്റ് മാത്രം പോരാ, കമ്പനിയുടെ രേഖകൾ വേണം.'), ('V', 'V', 'നേഹ, രേഖകൾ എന്ന് പറഞ്ഞാൽ?'), ('A', 'A', 'ഷെയർ സർട്ടിഫിക്കറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും.'), ('V', 'wide', 'രണ്ടും ഒത്തുനോക്കിയാൽ മാത്രമേ കണക്ക് ശരിയാകൂ.')],
 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക\nരേഖകൾ എന്നും ഒപ്പം ഉണ്ടാകണം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ഷെയർ വിവരങ്ങൾ എക്സൽ ഷീറ്റിൽ മാത്രമായി സൂക്ഷിക്കുന്നത് പിന്നീട് വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകും. ഷെയർ സർട്ടിഫിക്കറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും തമ്മിൽ ഒത്തു നോക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ?',
 cap_en='Keeping share details only in an excel sheet can cause major issues later. Do you know how to cross-check share certificates and the register of members?',
 cap_mg='Kampaniyude share vivarangal excel sheetil mathramayi sookshikkunathu valiya prashnangalkku karanamakum. Share certificateum register of membersum thammil othunokendathu enganeyannu ariamo?')

duo('ctd260', 'messy_shares', 'B', 'rooftop', 'പുതിയ നിക്ഷേപം വരുമ്പോൾ\nഷെയർ ശതമാനം കുറയുന്നത്\nശ്രദ്ധിക്കാറുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ നിക്ഷേപകർ വരുമ്പോൾ പഴയ ഷെയർ ശതമാനം കുറയും.'), ('V', 'V', 'ആര്യേ, അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഓരോ പുതിയ റൗണ്ടിലും നിലവിലെ ഓഹരി വിഹിതം കുറയുന്നു.'), ('V', 'wide', 'ഡൈല്യൂഷൻ കൃത്യമായി മനസ്സിലാക്കി മുന്നോട്ട് പോവുക.')],
 'ഓഹരി വിഹിതം കുറയുന്നത്\nമുൻകൂട്ടി കാണുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='പുതിയ നിക്ഷേപകർ കമ്പനിയിലേക്ക് വരുമ്പോൾ നിലവിലുള്ള ഉടമകളുടെ ഓഹരി ശതമാനം കുറയാറുണ്ട്. ഡൈല്യൂഷൻ എന്ന ഈ അവസ്ഥയെക്കുറിച്ച് നിങ്ങൾ ചിന്തിച്ചിട്ടുണ്ടോ? SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When new investors come into the company, the ownership percentage of existing holders decreases. Have you thought about this dilution? Comment SHARES.',
 cap_mg='Puthiya nishedhakarkku companylekku varumbol nilavulla udamakalude share shathamanam kurayarundu. Dilution enna ee avasthayechurichu ningal chinthichittundo? SHARES ennu comment cheyoo.')

duo('ctd263', 'founder_split', 'A', 'home', 'തുടക്കത്തിൽ നൽകിയ വാക്ക്\nരേഖകളിൽ ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, ആദ്യകാലങ്ങളിൽ സഹായിച്ചവർക്ക് വാക്കാൽ ഓഹരികൾ നൽകി.'), ('V', 'V', 'സ്നേഹേ, അത് രേഖകളിൽ കാണിച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'വാക്കുകൾ മാത്രം പോരാ, കൃത്യമായ അനുമതി വേണം.'), ('V', 'wide', 'തുടക്കത്തിലെ വീഴ്ചകൾ പിന്നീട് വലിയ കുരുക്കാകും.')],
 'വാഗ്ദാനങ്ങൾ എഴുതിവെക്കുക\nരേഖകൾ കൃത്യമാക്കുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='തുടക്കത്തിൽ കൂടെ നിന്നവർക്ക് വാക്കാൽ നൽകിയ വാഗ്ദാനങ്ങൾ പിന്നീട് വലിയ തർക്കങ്ങൾക്ക് കാരണമാകാറുണ്ട്. അവ എങ്ങനെ കൃത്യമായി രേഖപ്പെടുത്താം എന്ന് നോക്കൂ.',
 cap_en='Verbal promises made to early supporters often lead to major disputes later. See how you can document them properly.',
 cap_mg='Thudakkathil koode ninnavarkku vaakkal nalkiya vagdanamkal pinne valiya tharkkangalukku karanamakurarundu. Ava engane krithyamayi rekhappadutham ennu nookku.')

desk('ctk008', 'messy_shares', 'A', 'ഷെയർ വിവരങ്ങൾ\nഎക്സൽ ഷീറ്റിൽ മാത്രം മതിയോ?', [('W', 'wide', 'സത്യം പറ, ക്യാപ് ടേബിൾ എക്സൽ ഷീറ്റിൽ മാത്രം പോരെ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അവൾ ഔദ്യോഗിക രേഖകളുമായി ഒത്തുനോക്കണം.'), ('W', 'close', 'പിന്നെ എന്തൊക്കെ രേഖകളാണ് പരിശോധിക്കേണ്ടത്?'), ('K', 'panel:docs', 'വീണ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഷെയർ സർട്ടിഫിക്കറ്റുകളും എടുത്തു.'), ('K', 'panel:office', 'ഓരോ ഓഹരി മാറ്റവും ROC ഫയലിംഗുമായി ഒത്തുപോകണം.'), ('W', 'think:search', 'രേഖകൾ തമ്മിൽ ചെറിയ വ്യത്യാസങ്ങൾ വന്നാൽ പ്രശ്നമാകുമോ?'), ('K', 'panel:warning', 'നിക്ഷേപകർ പരിശോധിക്കുമ്പോൾ ഇത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആകാം.'), ('K', 'panel:tick', 'എല്ലാ കണക്കുകളും കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.'), ('W', 'gag:shake', 'ഇത് ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടുമല്ലോ!'), ('K', 'wide', 'പരാതികൾ ഒഴിവാക്കാൻ കൃത്യമായ സൂക്ഷ്മത പാലിക്കുക.'), ('W', 'close', 'ശരി, ഞാൻ രേഖകൾ ഉടൻ പരിശോധിക്കാം.')],
 'കൃത്യമായ രേഖകൾ\nസുരക്ഷിതം', topics.CTAS['cap'][0], example='വീണ', theme='faq', opener='laptop',
 cap_ml='എക്സൽ ഷീറ്റിലെ കണക്കുകൾ മാത്രം പോരാ, കമ്പനിയുടെ രജിസ്റ്ററും ROC ഫയലിംഗും ക്യാപ് ടേബിളുമായി ഒത്തുപോകണം. കൂടുതൽ അറിയാൻ.',
 cap_en='An excel sheet alone is not enough; your cap table must match the register of members and ROC filings. Learn more here.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

