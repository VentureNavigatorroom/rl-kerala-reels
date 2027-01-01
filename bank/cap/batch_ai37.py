# cap: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd285', 'pre_round', 'B', 'office', 'ക്യാപ് ടേബിളും രേഖയും\nവ്യത്യാസം വന്നാൽ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ക്യാപ് ടേബിൾ കൃത്യമായി രജിസ്റ്ററുമായി ഒത്തുനോക്കാറുണ്ടോ?'), ('V', 'V', 'നേഹ, ലാപ്ടോപ്പിലെ എക്സൽ ഷീറ്റ് മാത്രം പോരേ?'), ('A', 'A', 'പോരാ, അത് കമ്പനിയുടെ മെമ്പേഴ്സ് രജിസ്റ്ററുമായി പൂർണ്ണമായി ചേരണം.'), ('V', 'wide', 'തെറ്റായ കണക്കുകൾ ഇൻവെസ്റ്റർ വരുമ്പോൾ പ്രശ്നമാകും.')],
 'കൃത്യമായ രേഖ\nസുരക്ഷിത ബിസിനസ്', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ക്യാപ് ടേബിൾ എപ്പോഴും മെമ്പേഴ്സ് രജിസ്റ്ററുമായി കൃത്യമായി ഒത്തുപോകണം. ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഇൻവെസ്റ്റർമാർ ഇത് പരിശോധിക്കാറുണ്ട്. നിങ്ങളുടെ കണക്കുകൾ കൃത്യമാണോ?',
 cap_en='A company cap table must always match the official register of members. Investors check this during due diligence. Are your share records accurate?',
 cap_mg='Company cap table eppozhum members register-umayi krithyamayi otthupoganam. Due diligence samayath investors ithu parishodhikaarundu. Ningalude share records krithyamaano?')

duo('ctd287', 'messy_shares', 'A', 'rooftop', 'പുതിയ ഫണ്ടിങ്\nഓഹരി വിഹിതം കുറയ്ക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ ഓഹരി വിഹിതം പുതിയ റൗണ്ടിൽ കുറയുന്നത് അറിഞ്ഞോ?'), ('V', 'V', 'ആര്യേ, പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ നമ്മുടെ ഷെയർ കുറയുമോ?'), ('A', 'A', 'അതേ, പുതിയ ഓഹരി ഇറക്കുമ്പോൾ പഴയ ആളുകളുടെ വിഹിതം ഡൈല്യൂട്ട് ആകും.'), ('V', 'wide', 'ഇത് ആദ്യമേ ക്യാപ് ടേബിളിൽ കണക്കുകൂട്ടി വെക്കണം.')],
 'ഡൈല്യൂഷൻ മനസ്സിലാക്കുക\nനേരത്തെ ആസൂത്രണം ചെയ്യുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഓരോ പുതിയ ഫണ്ടിങ് റൗണ്ടിലും പുതിയ ഓഹരികൾ ഇറക്കുമ്പോൾ നിലവിലുള്ള ഉടമകളുടെ വിഹിതം കുറയും. ഇതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്. നിങ്ങളുടെ ക്യാപ് ടേബിളിൽ ഇത് കണക്കാക്കിയിട്ടുണ്ടോ?',
 cap_en='Issuing new shares during funding rounds dilutes the percentage of existing shareholding. This must be tracked in the cap table. Have you calculated your dilution?',
 cap_mg='Oro puthiya funding round-ilum puthiya shares irakkumbol nilavilulla udamakalude vihitam kurayum. Ithineyanu dilution enn parayunnath. Ningalude cap table-il ithu kanakakkittundo?')

duo('ctd289', 'founder_split', 'B', 'classroom', 'വാക്കാൽ പറഞ്ഞ ഓഹരി\nഭാവിയിൽ തർക്കമാകുമോ?', [('A', 'wide', 'ആദർശേ, വാഗ്ദാനം ചെയ്ത ഓഹരി രേഖകൾ കൃത്യമായി എഴുതിവെച്ചിട്ടുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, വാക്കാൽ പറഞ്ഞാൽ പിന്നീട് തർക്കമാകുമോ?'), ('A', 'A', 'അതേ, എഴുതി ഒപ്പുവെച്ച് ബോർഡ് അംഗീകാരം വാങ്ങണം.'), ('V', 'wide', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.')],
 'വ്യക്തമായ കരാർ\nതർക്കമില്ലാത്ത ബിസിനസ്', topics.CTAS['cap'][0], theme='crm',
 cap_ml='തുടക്കത്തിൽ സഹായിക്കുന്നവർക്കോ ഉപദേശകർക്കോ നൽകുന്ന ഓഹരി വാഗ്ദാനങ്ങൾ കൃത്യമായ കരാറിലാക്കി ബോർഡ് അംഗീകാരം വാങ്ങണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Promises of shares to early supporters or advisers should be written down and approved properly by the board. What question do you have about this? Comment below!',
 cap_mg='Thudakkathil sahayikkunnavarkko upadeshakarkko nalkunna share vaagdhanaangal krithyamayi kararaakki board angeekaram vaanganam. Ningalkk ithil enth samshayamamu? Comment cheyyu!')

duo('ctd290', 'messy_shares', 'A', 'home', 'ഇൻവെസ്റ്റർ നോക്കും\nഅംഗങ്ങളുടെ രജിസ്റ്റർ', [('A', 'wide', 'അരുണേ, കമ്പനിയുടെ അംഗങ്ങളുടെ രജിസ്റ്റർ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്തിട്ടുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, എക്സൽ ഷീറ്റിൽ ഉള്ള വിവരങ്ങൾ മാത്രം പോരേ?'), ('A', 'A', 'പോരാ, രജിസ്റ്ററിലെ കണക്കുകളും ക്യാപ് ടേബിളും ഒന്നുതന്നെയാകണം.'), ('V', 'wide', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.')],
 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി\nതുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='കമ്പനിയുടെ ഔദ്യോഗിക രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് രേഖകളും ക്യാപ് ടേബിളും ഒരുപോലെയായിരിക്കണം. വിത്യാസങ്ങൾ ഉണ്ടെങ്കിൽ ഇൻവെസ്റ്റർമാർ വരാൻ മടിക്കും. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='The official register of members must perfectly match your cap table. Mismatches are a major red flag for investors. Send this to a friend starting a private limited company.',
 cap_mg='Company-yude official register of members rekhakalum cap table-um orupoleyaayirikkanam. Vithyasangal undengil investors varan madikkum. Private limited company thudangunna suhruthinn ithu ayakkoo.')
