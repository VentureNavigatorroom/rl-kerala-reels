# cap: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd119', 'demat_due', 'A', 'metro', 'പേപ്പർ സർട്ടിഫിക്കറ്റ്\nപുതിയ റൗണ്ട്.\nപണം ഇല്ല.', [('A', 'wide', 'കിരണേ, എന്റെ ഷെയറുകൾ പേപ്പറിൽ മാത്രം.'), ('V', 'V', 'അഞ്ജലീ, പുതിയ ഷെയർ ഇറക്കുമ്പോൾ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'എംസികെ രീതികൾ പ്രകാരം, ചെറു കമ്പനികൾ ഒഴികെ എല്ലാം ഡീമാറ്റ് മാത്രം.'), ('V', 'wide', 'ഡിജിറ്റൽ രേഖ ഇല്ലാതെ പുതിയ ഇൻവെസ്റ്റ്മെന്റ് പ്രയാസം.')],
 'പേപ്പർ മാറ്റൂ\nഡിജിറ്റലിലേക്ക്', topics.CTAS['cap'][0], theme='crm',
 cap_ml='പേപ്പർ ഷെയർ സർട്ടിഫിക്കറ്റുകൾ മാത്രമുള്ളവർക്ക് പുതിയ റൗണ്ടിൽ പ്രശ്നം. ചെറു കമ്പനികളെ ഒഴിവാക്കി, മറ്റുള്ളവർ ഡീമാറ്റ് മാത്രം ഉപയോഗിക്കണം. നിങ്ങളുടെ ഷെയറുകൾ ഡിജിറ്റലാണോ?',
 cap_en='If you only have paper share certificates, you face issues in new rounds. Except small companies, others must use demat form. Are your shares in digital form?',
 cap_mg='Paper share certificates mariyum allavarku puthiya round-il prashnam. Cheru kumpanikal-e ozhivakki, mattullavar demat tharum upayogikkunam. Nijinga sharayugal digitalaano?')

duo('ctd120', 'messy_shares', 'B', 'classroom', 'വീട്ടുകാരൻ ഷെയർ\nരേഖയിൽ കാണാതിരിക്കുന്നു.\nഇൻവെസ്റ്റർ ചോദിക്കും.', [('A', 'wide', 'ആദർശേ, വീട്ടുകാരൻ പണം തന്നു. ഷെയർ എന്റെ പേരിലാണ്.'), ('V', 'V', 'നിമ്മീ, രേഖയിൽ അവൻ ഓണറാണോ?'), ('A', 'A', 'രേഖയിൽ ഓണർഷിപ്പ് ശരിയായി കാണിക്കണം. ഇൻവെസ്റ്റർ ഇത് പരിശോധിക്കും.'), ('V', 'wide', 'വീട്ടുകാരുടെ സംഭാവന രേഖയിൽ ഉറപ്പിക്കണം.')],
 'പണം രേഖയിൽ\nഓണർഷിപ്പ് ശുദ്ധം', topics.CTAS['cap'][1], theme='crm',
 cap_ml='വീട്ടുകാരൻ പണം നൽകി. ഷെയർ നിങ്ങളുടെ പേരിലാണെങ്കിലും, രേഖയിൽ അവൻ ഓണറായി കാണണം. ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ ഇത് പരിശോധിക്കും. നിങ്ങളുടെ വീട്ടുകാരന്റെ ഷെയർ രേഖയിലാണോ?',
 cap_en="Your relative gave money. Even if shares are in your name, they must show as an owner in records. Investors check this in due diligence. Is your relative's share in the records?",
 cap_mg='Veetukaranu panam nalaki. Share ninganin perialayamaneenilum, rekhyile avan onaraayi kanam. Investor due diligence-il idhu parishodikkum. Nijinga veetukaranude share rekhyilaano?')

toon('ctx10', 'founder_split', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'ഡ്യൂ ഡിലിജൻസ്.\nഇൻവെസ്റ്റർ ചോദിക്കും രേഖകൾ!', [('A', 'ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഇൻവെസ്റ്റർ എന്തൊക്കെയാണ് നോക്കുന്നത്?'), ('B', 'ക്യാപ് ടേബിളും കമ്പനിയുടെ രേഖകളും തമ്മിൽ പൊരുത്തപ്പെടുന്നുണ്ടോ എന്ന് അവർ പരിശോധിക്കും.'), ('A', 'രേഖകളിൽ വ്യത്യാസം വന്നാൽ എന്താണ് കുഴപ്പം?'), ('B', 'അത് വലിയൊരു റെഡ് ഫ്ലാഗ് ആണ്; ക്യാപ് ടേബിളും രജിസ്റ്ററും ആർഒസി ഫയലിംഗും ഒരേപോലെ ആയിരിക്കണം.')],
 {'title': 'ഡ്യൂ ഡിലിജൻസ് ചെക്ക്', 'rows': [('ക്യാപ് ടേബിൾ', 'രേഖകളുമായി ഒത്തുനോക്കണം'), ('റെഡ് ഫ്ലാഗ്', 'പൊരുത്തക്കേടുകൾ ഉണ്ടാവരുത്'), ('ആർഒസി ഫയലിംഗ്', 'കൃത്യമായി സൂക്ഷിക്കുക')], 'total': ('പൂർണ്ണ പരിശോധന', 'ഇൻവെസ്റ്റർ നോക്കും')},
 ['ഇൻവെസ്റ്റർമാർ ക്യാപ് ടേബിൾ കമ്പനിയുടെ രേഖകളുമായി ഒത്തുനോക്കും.', 'രേഖകളിലെ പൊരുത്തക്കേടുകൾ ഇൻവെസ്റ്റർ പരിശോധനയിൽ വലിയ റെഡ് ഫ്ലാഗ് ആകും.'],
 'രേഖകൾ കൃത്യമായി സൂക്ഷിക്കൂ,\nറെഡ് ഫ്ലാഗുകൾ ഒഴിവാക്കൂ.', topics.CTAS['cap'][1], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=10, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 10: ഡ്യൂ ഡിലിജൻസ് പരിശോധനയിലെ പ്രധാന വിവരങ്ങൾ.\nഇൻവെസ്റ്റർമാർ ക്യാപ് ടേബിൾ എങ്ങനെ പരിശോധിക്കുന്നു?\nരേഖകൾ കൃത്യമാക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാൻ ഈ പോസ്റ്റ് വായിക്കൂ.\nകൂടുതൽ വിവരങ്ങൾക്ക് SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Fatimayude Share Kanakku, episode 10: Due diligence and cap table verification by investors.\nLearn why record mismatches are a red flag.\nComment SHARES for more details.',
 cap_mg='Fatimayude Share Kanakku, ep 10: Due diligence and cap table checks. Comment SHARES to learn more.')
