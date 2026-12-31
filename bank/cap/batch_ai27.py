# cap: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd243', 'pre_round', 'B', 'office', 'ക്യാപ് ടേബിളും രേഖയും\nതമ്മിൽ വ്യത്യാസമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ക്യാപ് ടേബിൾ ഡാറ്റ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായി മാറാൻ പാടില്ല.'), ('V', 'V', 'നേഹ, എക്സൽ ഷീറ്റിൽ ഉള്ളത് മാത്രം പോരേ?'), ('A', 'A', 'പോരാ, ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ കമ്പനി രേഖകളുമായി ഒത്തുനോക്കും.'), ('V', 'wide', 'എപ്പോഴും ക്യാപ് ടേബിൾ ഒഫീഷ്യൽ രേഖകളുമായി ചേർത്തു വെക്കുക.')],
 'ക്യാപ് ടേബിൾ\nകൃത്യമായി സൂക്ഷിക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ക്യാപ് ടേബിൾ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായി ഒത്തുപോകണം. ഇൻവെസ്റ്റർ പരിശോധിക്കുമ്പോൾ വ്യത്യാസം കണ്ടാൽ പ്രശ്നമാകും. നിങ്ങളുടെ ക്യാപ് ടേബിൾ കൃത്യമാണോ?',
 cap_en='Your company cap table must match official registers. Inconsistencies during investor due diligence create major issues. Have you audited your cap table records?',
 cap_mg='Company de cap table register of members ayi match aakanam. Investor check cheyyumpol mismatch vannal prashnam aakum. Ningalude cap table correct aano?')

duo('ctd245', 'messy_shares', 'A', 'classroom', 'ഓഹരി നൽകിയ ശേഷം\nPAS-3 നൽകിയോ?', [('A', 'wide', 'ആദർശേ, ഓഹരി അലോട്ട്മെന്റിന്റെ PAS-3 ഫയലിംഗ് ROC യിൽ സമർപ്പിക്കണം.'), ('V', 'V', 'നിമ്മീ, അത് ചെയ്യില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ക്യാപ് ടേബിളും ഒഫീഷ്യൽ രേഖയും തമ്മിൽ വ്യത്യാസം വരും.'), ('V', 'wide', 'പേപ്പർ ജോലികൾ കൃത്യ സമയത്ത് ചെയ്തുതീർക്കുക.')],
 'രേഖകൾ എപ്പോഴും\nകൃത്യമാക്കുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഓഹരികൾ അലോട്ട് ചെയ്ത ശേഷം PAS-3 ഫോം ROC യിൽ സമർപ്പിക്കണം. ഇല്ലെങ്കിൽ രേഖകളിൽ വ്യത്യാസം വരും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Filing Form PAS-3 with the ROC is required after allottment of shares. Mismatches create legal issues. What questions do you have on this? Comment below and we will make a reel.',
 cap_mg='Shares allot cheytha shesham PAS-3 form ROC yil file cheyyanam. Mismatches undayal legal issues varum. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('ctd246', 'founder_split', 'B', 'library', 'വാക്കാൽ പറഞ്ഞ ഓഹരികൾ\nരേഖകളിൽ വരുമോ?', [('A', 'wide', 'അനൂപേ, സഹസ്ഥാപകർക്കുള്ള വാക്കാൽ പറഞ്ഞ ഓഹരികൾ രേഖാമൂലം അംഗീകരിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, വെറുതെ പറഞ്ഞാൽ ഓഹരി ഉടമ ആകില്ലേ?'), ('A', 'A', 'ഇല്ല, കൃത്യമായ അപ്രൂവലും രേഖകളും ഇല്ലാതെ മാറ്റം വരില്ല.'), ('V', 'wide', 'വാഗ്ദാനങ്ങൾ ബോർഡ് തീരുമാനമാക്കി മാറ്റുക.')],
 'ഓഹരി വാഗ്ദാനം\nരേഖയിലാക്കുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='തുടക്കത്തിൽ സഹായികൾക്കോ സ്ഥാപകർക്കോ നൽകുന്ന ഓഹരി വാഗ്ദാനങ്ങൾ രേഖാമൂലം എഴുതി അംഗീകരിക്കണം. വെറും സംസാരം നിയമപരമായി നിൽക്കില്ല. നിങ്ങളുടെ കമ്പനിയിൽ ഓഹരി വിഹിതം രേഖാമൂലമാണോ?',
 cap_en='Promises of shares to early supporters must be properly written down and approved. Verbal promises have no legal standing. Are your share commitments documented?',
 cap_mg='Thudakkathil nalkunna share promise kal ezhuthi approve cheyyanam. Veruthe paranjal legal aakilla. Ningalude company yile share split ezhuthiyathano?')

duo('ctd247', 'share_transfer', 'B', 'metro', 'ഓഹരി കൈമാറ്റം\nരജിസ്റ്ററിൽ രേഖപ്പെടുത്തിയോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഓഹരി കൈമാറ്റം രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ ചേർക്കണം.'), ('V', 'V', 'അഞ്ജലീ, കൈമാറ്റ ആധാരം മാത്രം പോരേ?'), ('A', 'A', 'പോരാ, ROC ഫയലിംഗും രജിസ്റ്ററിലെ മാറ്റവും നിർബന്ധമാണ്.'), ('V', 'wide', 'ഓഹരി മാറ്റങ്ങൾ അപ്പപ്പോൾ രേഖപ്പെടുത്തുക.')],
 'ഓഹരി മാറ്റം\nകൃത്യമായി കുറിക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ഓഹരി കൈമാറ്റം ചെയ്യുമ്പോൾ കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ വിവരങ്ങൾ പുതുക്കണം. ആവശ്യമായ ROC ഫയലിംഗുകൾ പൂർത്തിയാക്കുക. നിങ്ങളുടെ ഷെയർ ട്രാൻസ്ഫർ രേഖകൾ കൃത്യമാണോ?',
 cap_en='Share transfers must be updated in the company register of members and filed with ROC. Outdated records cause disputes. Are your share transfers officially recorded?',
 cap_mg='Share transfer cheyyumpol register of members update cheyyanam. ROC filings purathiyakkaam. Ningalude share transfer records clear aano?')
