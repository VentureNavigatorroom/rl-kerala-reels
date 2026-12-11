# cap: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd134', 'pre_round', 'B', 'office', 'ഇൻവെസ്റ്റർ വരുന്നതിന് മുമ്പ്\nഈ കണക്ക് നോക്കിയോ?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ക്യാപ് ടേബിൾ ചോദിച്ചു, എന്റെ കയ്യിൽ എക്സൽ ഷീറ്റ് ഉണ്ട്.'), ('V', 'V', 'നേഹ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായി അത് ഒത്തുനോക്കിയോ?'), ('A', 'A', 'ക്യാപ് ടേബിളും കമ്പനിയുടെ മെമ്പർഷിപ്പ് രജിസ്റ്ററും കൃത്യമായി ഒത്തുപോകണം.'), ('V', 'wide', 'കണക്കുകൾ തെറ്റിയാൽ ഡ്യൂ ഡിലിജൻസിൽ പണി കിട്ടും.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nപ്രശ്നം ഒഴിവാക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ക്യാപ് ടേബിളും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഒത്തുപോകേണ്ടത് വളരെ പ്രധാനമാണ്. ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലിജൻസ് ചെയ്യുമ്പോൾ ഇത് പരിശോധിക്കും. നിങ്ങളുടെ കമ്പനി രേഖകൾ കൃത്യമാണോ?',
 cap_en='Your cap table must match the register of members during investor due diligence. Discrepancies can delay funding. Are your company share records up to date?',
 cap_mg='Company cap table-um register of members-um thammil othupokan strictly nokkanam. Investors due diligence cheyyumbol ithu pradhanamaaney. Ningalude share records okke clear aano?')

duo('ctd135', 'share_transfer', 'B', 'home', 'കൂട്ടുകാരന് ഷെയർ നൽകാൻ\nവാക്ക് കൊടുത്തോ?', [('A', 'wide', 'അരുണേ, ബിസിനസ് തുടങ്ങിയപ്പോൾ കൂട്ടുകാരന് വാക്കാൽ ഷെയർ വാഗ്ദാനം ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, അത് ക്യാപ് ടേബിളിൽ രേഖപ്പെടുത്തിയിട്ടുണ്ടോ?'), ('A', 'A', 'വാഗ്ദാനം ചെയ്ത ഷെയറുകൾ എഴുതി തയ്യാറാക്കി കൃത്യമായി അംഗീകരിക്കണം.'), ('V', 'wide', 'രേഖയില്ലെങ്കിൽ പിന്നീട് തർക്കത്തിന് വഴിവെക്കും.')],
 'ഇത് ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='തുടക്കത്തിൽ സഹായിക്കുന്നവർക്കോ ഉപദേശകർക്കോ നൽകുന്ന ഷെയർ വാഗ്ദാനങ്ങൾ എഴുതി തയ്യാറാക്കി അംഗീകരിക്കണം. രേഖകൾ ഇല്ലാത്ത വാഗ്ദാനങ്ങൾ പിന്നീട് പ്രശ്നങ്ങളുണ്ടാക്കാം. ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Promises of shares to early helpers or advisers should be written down and approved properly. Verbal promises create red flags later. Send this to a friend who is starting a business.',
 cap_mg='Aadhyam sahayeekkunna aalkarkku share kodukkam ennu paranjittundengil athu ezhuthi tayarakanam. Verbal promises baadhyatha aakum. Ithu business thudangunna koottukaranu ayachu kodukkoo.')

duo('ctd138', 'founder_split', 'A', 'library', 'പുതിയ ഇൻവെസ്റ്റർ വന്നപ്പോൾ\nഎന്റെ ഓഹരി കുറഞ്ഞോ?', [('A', 'wide', 'അനൂപേ, പുതിയ റൗണ്ട് ഫണ്ടിങ് വന്നപ്പോൾ എന്റെ ഷെയർ ശതമാനം കുറഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പുതിയ ഷെയറുകൾ ഇറക്കുമ്പോൾ ഡൈല്യൂഷൻ നടക്കില്ലേ?'), ('A', 'A', 'ഓരോ പുതിയ റൗണ്ടിലും നിലവിലുള്ള ഓഹരി ഉടമകളുടെ ശതമാനം കുറയും.'), ('V', 'wide', 'ഇതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്.')],
 'ഡൈല്യൂഷൻ മനസ്സിലാക്കൂ\nകൃത്യമായി പദ്ധതിയിടൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='പുതിയ നിക്ഷേപകർ വരുമ്പോൾ കമ്പനി പുതിയ ഷെയറുകൾ നൽകുന്നതിനാൽ നിലവിലുള്ളവരുടെ ഓഹരി ശതമാനം കുറയുന്നു. ഇതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് വിളിക്കുന്നത്. നിങ്ങളുടെ കമ്പനിയുടെ ഡൈല്യൂഷൻ കണക്കുകൾ മനസ്സിലാക്കിയിട്ടുണ്ടോ?',
 cap_en="Issuing new shares in investment rounds dilutes existing shareholders' ownership percentages. Understanding dilution is essential before taking capital. Do you track your fully diluted view?",
 cap_mg='Puthiya investment varumbol puthiya shares issue cheyyunnathinaal pazhaya shareholders percentage kurayum. Ithanu dilution. Ningalude dilution calculation clear aano?')

duo('ctt139', 'pre_round', 'B', 'classroom', '3 കാര്യം:\nക്യാപ് ടേബിൾ ശരിയാക്കാൻ!', [('A', 'wide', 'ആദർശേ, ക്യാപ് ടേബിൾ കൃത്യമായി സൂക്ഷിക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ഏതൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'മെമ്പർഷിപ്പ് രജിസ്റ്റർ ഒത്തുനോക്കുക, ROC ഫയലിങ് ഉറപ്പാക്കുക, വാഗ്ദാനങ്ങൾ എഴുതിവെക്കുക.'), ('V', 'wide', 'ഇത് മൂന്നും ചെയ്താൽ ക്യാപ് ടേബിൾ കൃത്യമായിരിക്കും.')],
 'കൃത്യത പാലിക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['cap'][0], theme='tip',
 cap_ml='ക്യാപ് ടേബിൾ കൃത്യമാക്കാൻ മൂന്ന് കാര്യങ്ങൾ ചെയ്യുക: രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായി ഒത്തുനോക്കുക, PAS-3 ഫയലിങ് പൂർത്തിയാക്കുക, ഷെയർ വാഗ്ദാനങ്ങൾ എഴുതി സൂക്ഷിക്കുക. നിങ്ങളുടെ ക്യാപ് ടേബിൾ കൃത്യമാണോ?',
 cap_en='3 steps to a clean cap table: match with the register of members, ensure all ROC filings like PAS-3 are done, and document share promises properly. Is your cap table organized?',
 cap_mg='Cap table clean aakaan 3 karyangal: register of members match cheyyuka, PAS-3 file cheyyuka, share promises ezhuthi vekkuka. Ningalude cap table accurate aano?')
