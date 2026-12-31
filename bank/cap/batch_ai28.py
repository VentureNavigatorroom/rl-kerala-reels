# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd248', 'pre_round', 'A', 'office', 'ഷെയർഹോൾഡേഴ്സ് ലിസ്റ്റ് എക്സൽ ഷീറ്റിൽ\nമാത്രമാണോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ഓഹരി വിവരങ്ങൾ എക്സൽ ഷീറ്റിൽ മാത്രമായി സൂക്ഷിക്കുന്നത് വലിയ തെറ്റാണ്.'), ('V', 'V', 'നേഹ, അതിന് എന്താണ് കുഴപ്പം? എല്ലാവരുടെയും പേര് അതിൽ ഉണ്ടല്ലോ.'), ('A', 'A', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ROC ഫയലിംഗും ക്യാപ് ടേബിളും തമ്മിൽ ഒത്തുപോകണം.'), ('V', 'wide', 'രേഖകൾ തമ്മിൽ മാറിയാൽ ഡ്യൂ ഡിലിജൻസിൽ ഇൻവെസ്റ്റർമാർക്ക് സംശയം തോന്നും.')],
 'കൃത്യമായ രേഖകൾ\nവിശ്വാസം തരും', topics.CTAS['cap'][1], theme='crm',
 cap_ml='കമ്പനിയുടെ ക്യാപ് ടേബിളും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും തമ്മിൽ കൃത്യമായി ഒത്തുപോകണം. അല്ലെങ്കിൽ നിക്ഷേപകർ പരിശോധിക്കുമ്പോൾ വലിയ പ്രശ്നമാകും.',
 cap_en='Your cap table must match your register of members and ROC filings perfectly. Mismatches are a major red flag for investors.',
 cap_mg='Kampaniyude cap table-um register of members-um thammil othupokanam. Investors പരിശോധിക്കുമ്പോൾ mismatched aanel pani kittum.')

duo('ctd250', 'share_transfer', 'B', 'library', 'ഓഹരി കൈമാറ്റം കഴിഞ്ഞു, പിന്നെ ROC\nഅറിയേണ്ടേ?', [('A', 'wide', 'അനൂപേ, ഓഹരികൾ കൈമാറിയ ശേഷം കൃത്യസമയത്ത് ROC യെ അറിയിക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, കമ്പനി രേഖകളിൽ മാറ്റിയാൽ പോരെ?'), ('A', 'A', 'പോരാ, റിട്ടേൺ ഓഫ് അലോട്ട്മെന്റ് പോലുള്ള ഫോമുകൾ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഡ്യൂ ഡിലിജൻസിൽ കമ്പനിക്ക് വലിയ തിരിച്ചടി ഉണ്ടാകും.')],
 'കൈമാറ്റം കഴിഞ്ഞാൽ\nഉടൻ ഫയൽ ചെയ്യുക', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഓഹരികൾ അലോട്ട് ചെയ്യുമ്പോഴും കൈമാറ്റം ചെയ്യുമ്പോഴും ROC യിൽ കൃത്യമായി രേഖകൾ ഫയൽ ചെയ്യണം.',
 cap_en='Every share issue and transfer must be properly filed with the ROC through the required returns.',
 cap_mg='Shares allot cheyyumbolum transfer cheyyumbolum ROC-yil forms file cheyyanam.')

duo('ctd251', 'demat_due', 'A', 'home', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ ക്യാപ് ടേബിൾ\nപരിശോധിക്കുമോ?', [('A', 'wide', 'അരുണേ, നിക്ഷേപകർ വരുമ്പോൾ കമ്പനിയുടെ ക്യാപ് ടേബിൾ പൂർണ്ണമായി പരിശോധിക്കും.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെയാണ് അവർ പ്രധാനമായും നോക്കുന്നത്?'), ('A', 'A', 'ഷെയർ സർട്ടിഫിക്കറ്റും ROC ഫയലിംഗും ക്യാപ് ടേബിളുമായി ഒത്തുപോകുന്നുണ്ടോ എന്ന്.'), ('V', 'wide', 'കണക്കുകളിൽ ചെറിയ വ്യത്യാസം കണ്ടാൽ പോലും അത് വലിയ റെഡ് ഫ്ലാഗ് ആണ്.')],
 'കണക്കുകൾ കൃത്യമായി\nസൂക്ഷിക്കുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലിജൻസി സമയത്ത് ക്യാപ് ടേബിൾ രേഖകളുമായി ഒത്തുനോക്കും. തെറ്റുകൾ കണ്ടെത്തിയാൽ നിക്ഷേപം മുടങ്ങാം.',
 cap_en='During due diligence, investors check if the cap table matches company records and filings.',
 cap_mg='Due diligence samayathu investors cap table records-umayi ottunokum. Mistakes irunnal pani kittum.')
