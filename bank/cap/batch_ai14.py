# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd173', 'pre_round', 'B', 'office', 'ആര്ക്ക് എത്ര ഷെയർ എന്ന്\nഎക്സൽ ഷീറ്റിൽ മാത്രമല്ലേ?', [('A', 'wide', 'രാഹുലേ, ക്യാപ് ടേബിളിൽ ആർക്ക് എത്ര ഷെയർ ഉണ്ടെന്ന് നോക്കണം.'), ('V', 'V', 'നേഹ, എക്സൽ ഷീറ്റ് തന്നെയല്ലേ കണക്ക്?'), ('A', 'A', 'അതല്ല, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായും ഒത്തുനോക്കണം.'), ('V', 'wide', 'രേഖകൾ തമ്മിൽ തെറ്റിയാൽ പ്രശ്നമാകും.')],
 'രേഖകൾ ഒപ്പത്തിനൊപ്പം\nസൂക്ഷിക്കുക.', topics.CTAS['cap'][0], theme='crm',
 cap_ml='കമ്പനിയുടെ ഷെയർ കണക്കുകൾ എക്സൽ ഷീറ്റിൽ മാത്രം നോക്കിയാൽ പോരാ. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായും ഒത്തുനോക്കണം.',
 cap_en='Checking share records only in an Excel sheet is not enough. It must match the register of members.',
 cap_mg='Kompaniyude share kanakukal excel sheetil mathram nokkiyal pora. Register of membersumayi othunonam.')

duo('ctt177', 'founder_split', 'B', 'gym', '3 കാര്യം: പുതിയ നിക്ഷേപം\nവരുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, ഓരോ പുതിയ റൗണ്ടിലും നിലവിലെ ഓഹരി കുറയും.'), ('V', 'V', 'റിയാ, ഇതിനെ ഡൈല്യൂഷൻ എന്ന് വിളിക്കുന്നുവല്ലോ?'), ('A', 'A', 'അതെ, ഇൻവെസ്റ്റർമാർ രേഖകൾ പരിശോധിക്കും.'), ('V', 'wide', 'മൊരുമനസ്സോടെ കണക്കുകൾ തയ്യാറാക്കുക.')],
 'കണക്കുകൾ കൃത്യമായി\nസൂക്ഷിക്കുക.', topics.CTAS['cap'][0], theme='tip',
 cap_ml='പുതിയ നിക്ഷേപം വരുമ്പോൾ ഓഹരികളിൽ ഉണ്ടാകുന്ന മാറ്റങ്ങളും ഡൈല്യൂഷനും ശ്രദ്ധിക്കുക.',
 cap_en='Notice the changes in shares and dilution when a new investment comes in.',
 cap_mg='Puthiya nikshepam varumbol oharikalil undakuna matangalum dilutionum shraddikkuka.')

duo('ctd179', 'messy_shares', 'A', 'office', 'ഡ്യൂ ഡിലിജൻസിൽ കണക്ക്\nതെറ്റിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർമാർ രേഖകൾ പരിശോധിക്കുമ്പോൾ പ്രശ്നം വരുമോ?'), ('V', 'V', 'നേഹ, ക്യാപ് ടേബിളും മറ്റ് രേഖകളും തമ്മിൽ മാറ്റമുണ്ടായാൽ?'), ('A', 'A', 'അത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആണ്.'), ('V', 'wide', 'രേഖകൾ തമ്മിൽ ഒത്തുപോകണം.')],
 'തുടക്കത്തിൽ തന്നെ\nകണക്ക് ശരിയാക്കുക.', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർ പരിശോധിക്കുമ്പോൾ ക്യാപ് ടേബിളും മറ്റ് രേഖകളും തമ്മിൽ വ്യത്യാസം ഉണ്ടാകരുത്.',
 cap_en='When investors check, the cap table and other records must not have mismatches.',
 cap_mg='Investors parishikumbol cap tableum matre rekhakalum tammil vyatyasam undakaruth.')

toon('ctx15', 'messy_shares', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'ഡ്യൂ ഡിലിജൻസ് പരിശോധനയിൽ\nകണക്ക് പിഴച്ചാൽ?', [('A', 'അമ്മാവൻ, നിക്ഷേപകർ ഡ്യൂ ഡിലിജൻസ് നടത്തുമ്പോൾ എന്തൊക്കെയാണ് പരിശോധിക്കുന്നത്?'), ('B', 'ഫാത്തിമ, നിക്ഷേപകർ ക്യാപ് ടേബിൾ കമ്പനിയുടെ രേഖകളുമായി ഒത്തു നോക്കും. പൊരുത്തക്കേടുകൾ വലിയൊരു പ്രശ്നമാണ്.'), ('A', 'അതെങ്ങനെയാണ് ശരിയാക്കേണ്ടത്?'), ('B', 'രേഖകൾ താരതമ്യം ചെയ്യുക, വിട്ടുപോയവ ഫയൽ ചെയ്യുക, പുതിയ റൗണ്ടിന് മുൻപ് രജിസ്റ്റർ അപ്ഡേറ്റ് ചെയ്യുക.')],
 {'title': 'ഡ്യൂ ഡിലിജൻസ് പരിശോധന', 'rows': [('ക്യാപ് ടേബിൾ', 'രേഖകളുമായി ഒത്തുനോക്കണം'), ('പൊരുത്തക്കേടുകൾ', 'പ്രധാന പ്രശ്നം'), ('പരിഹാരം', 'രേഖകൾ അപ്ഡേറ്റ് ചെയ്യുക')], 'total': ('പ്രധാന ലക്ഷ്യം', 'കൃത്യത ഉറപ്പാക്കുക')},
 ["['നിക്ഷേപകർ ക്യാപ് ടേബിൾ കമ്പനിയുടെ സ്വന്തം രേഖകളുമായി ഒത്തുനോക്കും.', 'പൊരുത്തക്കേടുകൾ വലിയൊരു പ്രശ്നമായി കാണും.']", "['പുതിയ റൗണ്ടിന് മുൻപ് രേഖകൾ താരതമ്യം ചെയ്ത് അപ്ഡേറ്റ് ചെയ്യുക.']"],
 'കണക്കുകൾ തമ്മിൽ പൊരുത്തം\nഉണ്ടായിരിക്കണം രേഖകൾ കൃത്യമായി\nസൂക്ഷിക്കുക', topics.CTAS['cap'][1], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=15, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 15: നിക്ഷേപകർ പരിശോധന നടത്തുമ്പോൾ ക്യാപ് ടേബിളും കമ്പനി രേഖകളും തമ്മിൽ പൊരുത്തക്കേടുകൾ ഉണ്ടായാൽ പ്രശ്നമാകും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. തുടർന്നും ഇത്തരം അറിവുകൾക്കായി പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en="Fatima's Share Math, episode 15: During due diligence, investors check the cap table against company records. Comment your questions below and follow for more updates.",
 cap_mg="Fatima's Share Math, episode 15: Investors due diligence cheyyumbol cap table records aayi match aavanam. Doubt undo? Comment cheyyoo, follow cheyyoo.")

