# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd291', 'messy_shares', 'B', 'library', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും\nക്യാപ് ടേബിളും\nതമ്മിൽ ഒത്തുപോകുമോ?', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ സ്വന്തം ഷെയർ ഹോൾഡേഴ്സ് ലിസ്റ്റാണിത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ക്യാപ് ടേബിൾ ഇതിനോട് കൃത്യമായി ഒത്തുപോകണം.'), ('A', 'A', 'ഇവ തമ്മിൽ വ്യത്യാസം വന്നാൽ വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'രേഖകൾ തമ്മിൽ തെറ്റില്ലാതെ നോക്കേണ്ടത് ആവശ്യമാണ്.')],
 'രേഖകൾ തമ്മിൽ\nപൊരുത്തം വേണം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ക്യാപ് ടേബിളും തമ്മിൽ കൃത്യമായി ഒത്തുപോകണം. ക്യാപ്ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The cap table must match the register of members exactly. Comment CAPTABLE.',
 cap_mg='Kampaniyude register of members-um cap table-um thammil kuthamaayi othupokanam. Comment CAPTABLE.')

duo('ctd293', 'demat_due', 'A', 'hospital', 'പിഎഎസ്-3 ഫോം\nആർഒസിയിൽ നൽകിയത്\nമറന്നുപോയോ?', [('A', 'wide', 'ജോസഫേ, ഓഹരികൾ അനുവദിച്ച ശേഷം ആർഒസിയിൽ ഫയൽ ചെയ്യണം.'), ('V', 'V', 'ലക്ഷ്മീ, അതിന്റെ റിട്ടേൺ ഓഫ് അലോട്ട്മെന്റാണിത്.'), ('A', 'A', 'സമയബന്ധിതമായി ഇത് നൽകിയില്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.'), ('V', 'wide', 'ഓരോ അലോട്ട്മെന്റിനു ശേഷവും ഇത് ചെയ്യണം.')],
 'കൃത്യസമയത്ത്\nഫയലിംഗ് നടത്തുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഓഹരികൾ നൽകിയ ശേഷം പിഎഎസ്-3 ഫോം ആർഒസിയിൽ ഫയൽ ചെയ്യാൻ മറക്കരുത്. ക്യാപ്ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='File form PAS-3 with the ROC after shares are allotted. Comment CAPTABLE.',
 cap_mg='Share-ukal nalkiya sesham PAS-3 form ROC-il file cheyyan marakkaruth. Comment CAPTABLE.')

duo('ctd295', 'pre_round', 'A', 'classroom', 'ഡ്യൂ ഡിലിജൻസ് സമയത്ത്\nകണക്കുകൾ തെറ്റിയാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്റർമാർ രേഖകൾ പരിശോധിക്കുന്ന സമയമാണിത്.'), ('V', 'V', 'നിമ്മീ, ക്യാപ് ടേബിളും മറ്റ് കണക്കുകളും ഒത്തുനോക്കും.'), ('A', 'A', 'രേഖകളിൽ വ്യത്യാസം കണ്ടാടോ വലിയ തടസ്സമാകും.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ എല്ലാം കൃത്യമായി സൂക്ഷിക്കുക.')],
 'രേഖകളുടെ കൃത്യത\nവളരെ പ്രധാനമാണ്', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ പരിശോധനയിൽ കണക്കുകൾ തമ്മിൽ വ്യത്യാസം ഉണ്ടാകാൻ പാടില്ല. ക്യാപ്ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Investors check cap tables during due diligence so mismatches cause issues. Comment CAPTABLE.',
 cap_mg='Investor-ുകളുടെ parisodhanayil kanakukal thammil vyathyasam undakkan padilla. Comment CAPTABLE.')

desk('ctk010', 'demat_due', 'A', 'ഡീമാറ്റ് നിർബന്ധമോ?\nകാര്യങ്ങൾ അറിയുക', [('W', 'wide', 'സത്യം പറ, ഡീമാറ്റ് ഫോമിൽ ആക്കിയില്ലെങ്കിൽ ഞാൻ കമ്പനി പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ രേഷ്മ നിയമം എന്താണെന്ന് അറിയണം.'), ('W', 'close', 'എല്ലാ കമ്പനികൾക്കും ഇത് ബാധകമാണോ?'), ('K', 'panel:docs', 'ചെറിയ കമ്പനികൾ ഒഴികെയുള്ള സ്വകാര്യ കമ്പനികൾ ഇത് ചെയ്യണം.'), ('K', 'panel:notice', 'റൂൾ ഒൻപത് ബി പ്രകാരം സെക്യൂരിറ്റികൾ ഡീമാറ്റിൽ വേണം.'), ('W', 'think:calendar', 'പുതിയ ഓഹരികൾ ഇറക്കുന്നതിന് മുൻപ് എന്താണ് ചെയ്യേണ്ടത്?'), ('K', 'panel:shield', 'പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഓഹരികൾ ആദ്യം ഡീമാറ്റ് ചെയ്യണം.'), ('K', 'panel:tick', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ ഈ രേഖകൾ വളരെ പ്രധാനമാണ്.'), ('W', 'gag:shake', 'ഇതൊക്കെ നേരത്തെ അറിഞ്ഞിരുന്നെങ്കിൽ വലിയ ടെൻഷൻ ഒഴിവാക്കാമായിരുന്നു.'), ('K', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാം.')],
 'ഡീമാറ്റ് നിയമങ്ങൾ അറിയുക\nരേഖകൾ കൃത്യമാക്കുക', topics.CTAS['cap'][1], example='രേഷ്മ', theme='faq', opener='bank',
 cap_ml='സ്വകാര്യ കമ്പനികൾക്ക് ഡീമാറ്റ് നിർബന്ധമായ നിയമങ്ങൾ എന്തൊക്കെയാണ്? വിശദമായി അറിയുക.',
 cap_en='Is demat mandatory for private companies? Understand the rules and compliance.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

