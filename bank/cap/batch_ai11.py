# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd158', 'pre_round', 'B', 'office', 'ഷെയർ കൊടുത്തു പക്ഷെ ഫോം നൽകിയില്ലേ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ഷെയർ നൽകിയ ശേഷം ROC പോർട്ടലിൽ PAS-3 ഫോം ഫയൽ ചെയ്യണം.'), ('V', 'V', 'നേഹ, അത് ഫയൽ ചെയ്തില്ലെങ്കിൽ പിന്നീട് വലിയ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'തീർച്ചയായും, ഇൻവെസ്റ്റർ വരുമ്പോൾ ഈ രേഖകൾ പരിശോധിക്കും.'), ('V', 'wide', 'ഓഹരി നൽകിയാൽ ഉടൻ തന്നെ കൃത്യമായ വിവരങ്ങൾ ഫയൽ ചെയ്യുക.')],
 'കൃത്യമായ രേഖകൾ\nവളർച്ചയ്ക്ക് അടിത്തറ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='കമ്പനിയിൽ പുതിയ ഓഹരി നൽകിയ ശേഷം PAS-3 ഫയൽ ചെയ്യാൻ മറക്കരുത്. ഇത് ഇൻവെസ്റ്റർ പരിശോധിക്കുമ്പോൾ പ്രധാനമാണ്. ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't forget to file PAS-3 after issuing new shares in the company. This is crucial during investor checks. Share this with your friends.",
 cap_mg='Kampaniyilo kootu share nalkiya sesham PAS-3 file cheyyan marakkaruth. Ith investor par പരിശോധikkumbol pradhanaman. Share this to your friend.')

duo('ctd159', 'messy_shares', 'B', 'library', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് ഇല്ലെങ്കിൽ\nഎന്ത്?', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ ഓഹരി ഉടമകളുടെ കൃത്യമായ ലിസ്റ്റ് ആണ് ഇത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് കമ്പനി സൂക്ഷിക്കേണ്ട നിർബന്ധിത രേഖയാണോ?'), ('A', 'A', 'അതെ, ക്യാപ് ടേബിൾ ഈ രേഖയുമായി ഒത്തുപോകണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമല്ലെങ്കിൽ ഡ്യൂ ഡിലിജൻസിൽ പണിയാകും.')],
 'കൃത്യമായ ലിസ്റ്റ്\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കമ്പനിയിൽ കൃത്യമായി സൂക്ഷിക്കേണ്ടതുണ്ട്. ക്യാപ് ടേബിൾ ഇതിലൂടെ പരിശോധിക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Register of members must be properly maintained in the company. Cap table is verified through this. What is your doubt on this?',
 cap_mg='Register of members companyyil kooti sookshikkanam. Cap table ithilekku check cheyyam. Ningalkku ithil enthu sanshayam undu?')

duo('ctd161', 'demat_due', 'A', 'metro', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ കണക്കുകൾ\nപരിശോധിക്കുമോ?', [('A', 'wide', 'കിരണേ, നിക്ഷേപകർ ഡ്യൂ ഡിലിജൻസിൽ രേഖകൾ പരിശോധിക്കും.'), ('V', 'V', 'അഞ്ജലീ, ക്യാപ് ടേബിളും സർട്ടിഫിക്കറ്റും തമ്മിൽ വ്യത്യാസം വന്നാലോ?'), ('A', 'A', 'അത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആയി മാറും.'), ('V', 'wide', 'എല്ലാ രേഖകളും കൃത്യമായി ഒപ്പിച്ചു വെക്കുക.')],
 'കൃത്യമായ കണക്കുകൾ\nവിശ്വാസ്യത നൽകും', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ പരിശോധനയിൽ രേഖകളിൽ വ്യത്യാസം ഉണ്ടായാൽ പ്രശ്നമാകും. ക്യാപ് ടേബിൾ കൃത്യമായി സൂക്ഷിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് ഷെയർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Discrepancies in records during investor check will cause issues. Keep the cap table accurate. Comment SHARES for more details.',
 cap_mg='Investor checkil recordsil vyathyasam undayal prashnamakum. Cap table kooti sookshikkuka. Kooduthal vivarangalkku SHARES ennu comment cheyoo.')

duo('ctd162', 'founder_split', 'B', 'home', 'വാക്കുകൊടുത്ത ഷെയർ രേഖകളിൽ വരുമോ?', [('A', 'wide', 'അരുണേ, ആദ്യകാല സഹായികൾക്ക് വാക്കാൽ നൽകിയ ഓഹരികൾ പ്രശ്നമാകും.'), ('V', 'V', 'സ്നേഹേ, അത് എഴുതി തയ്യാറാക്കി അനുമതി വാങ്ങേണ്ടേ?'), ('A', 'A', 'തീർച്ചയായും, എല്ലാ വാഗ്ദാനങ്ങളും കൃത്യമായ രേഖയാക്കണം.'), ('V', 'wide', 'അില്ലെങ്കിൽ പിന്നീട് വലിയ തർക്കങ്ങൾക്ക് വഴിയൊരുക്കും.')],
 'വാക്കുകൾ പോരാ\nരേഖകൾ വേണം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='വാക്കുകൊടുത്ത ഷെയറുകൾക്ക് നിയമസാധുത ഉണ്ടാകില്ല. അവ കൃത്യമായി രേഖകളിൽ ഉൾപ്പെടുത്തുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Verbal promises of shares have no legal validity. Include them properly in records. What is your doubt regarding this?',
 cap_mg='Vakkukodutha shareukalkku niyamasadhutha undakilla. Ava kooti recordsil ulppaduthuka. Ningalkku ithil enthu sanshayam undu?')

duo('ctt163', 'pre_round', 'A', 'office', '3 കാര്യം: ക്യാപ് ടേബിൾ കൃത്യമാക്കാൻ\nനോക്കൂ', [('A', 'wide', 'രാഹുലേ, ആദ്യം ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ കൃത്യമായി പരിശോധിക്കുക.'), ('V', 'V', 'നേഹ, രണ്ടാമത് രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് അപ്ഡേറ്റ് ചെയ്യുക.'), ('A', 'A', 'മൂന്നാമത് എല്ലാ ഫയലിംഗുകളും കൃത്യമായി പൂർത്തിയാക്കുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ വലിയ കുഴപ്പങ്ങൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ പടി\nസുരക്ഷിതമായ ബിസിനസ്', topics.CTAS['cap'][1], theme='tip',
 cap_ml='ക്യാപ് ടേബിൾ കൃത്യമാക്കാൻ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. രജിസ്റ്ററും രേഖകളും ഒത്തു നോക്കുക. ഈ ടിപ്സ് ഉപകാരപ്രദമെങ്കിൽ ഷെയർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Note three things to keep the cap table accurate. Verify the register and records. Comment SHARES if you find this useful.',
 cap_mg='Cap table kootiyakkan moonnu karyangal shraddhikkuka. Registerum recordukalum ottu nokkuka. Ee tips upakarapradamenkil SHARES ennu comment cheyoo.')

duo('ctd164', 'messy_shares', 'B', 'hospital', 'എക്സൽ ഷീറ്റ് മാത്രമാണോ നിങ്ങളുടെ\nക്യാപ് ടേബിൾ?', [('A', 'wide', 'ജോസഫേ, പലരും എക്സൽ ഷീറ്റ് മാത്രമാണ് കമ്പനിയുടെ കണക്കായി വെക്കുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, അത് മാത്രം പോരായോ രേഖകൾ വേറെ വേണോ?'), ('A', 'A', 'കമ്പനിയുടെ രജിസ്റ്ററുമായും ROC ഫയലിംഗുമായും അത് ഒക്കണം.'), ('V', 'wide', 'രേഖകളിൽ പൊരുത്തക്കേട് വന്നാൽ ഡീൽ മുടങ്ങും.')],
 'രേഖകൾ ഒക്കണം\nഡീൽ ഉറപ്പാക്കാം', topics.CTAS['cap'][1], theme='crm',
 cap_ml='എക്സൽ ഷീറ്റ് മാത്രം ക്യാപ് ടേബിൾ ആയി കാണാൻ പറ്റില്ല. അത് ഔദ്യോഗിക രേഖകളുമായി ഒത്തുപോകണം. കൂടുതൽ വിവരങ്ങൾക്ക് ഷെയർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Excel sheet alone cannot be considered as cap table. It must match official records. Comment SHARES for more information.',
 cap_mg='Excel sheet matram cap table aayi kaanan pattilla. Athu audyogika recordukalumayi ottupokanam. Kooduthal vivarangalkku SHARES ennu comment cheyoo.')

