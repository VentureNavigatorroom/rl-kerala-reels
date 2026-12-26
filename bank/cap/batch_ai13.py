# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd172', 'pre_round', 'B', 'office', 'ഷെയർഹോൾഡേഴ്സ് ലിസ്റ്റ് എക്സലിൽ\nമാത്രം മതിയോ?', [('A', 'wide', 'രാഹുലേ, എക്സൽ ഷീറ്റിൽ മാത്രമാണ് ഞങ്ങളുടെ ക്യാപ് ടേബിൾ.'), ('V', 'V', 'നേഹ, രേഖകൾ ഒത്തുനോക്കാതെ ഇത് എങ്ങനെ ശരിയാകും?'), ('A', 'A', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് രേഖകളും ക്യാപ് ടേബിളും ഒന്നുതന്നെയാകണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർ പിൻവാങ്ങും.')],
 'കണക്കുകൾ സൂക്ഷിക്കൂ\nഇൻവെസ്റ്ററെ നേടൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='കമ്പനിയുടെ ഷെയർ ഉടമകളുടെ വിവരങ്ങൾ എക്സലിൽ മാത്രം പോരാ. രേഖകൾ കൃത്യമായി സൂക്ഷിക്കണം.',
 cap_en='Managing your share table only in an Excel sheet is risky. Keep official records updated.',
 cap_mg='Share table exel mathram mathyo? official records eduthu nokku.')

toon('ctx13', 'messy_shares', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് ഇല്ലെങ്കിൽ\nകമ്പനിക്ക് പണി കിട്ടുമോ?', [('A', 'അമ്മാമ്മേ, ക്യാപ് ടേബിൾ ശരിയാണോ എന്ന് നോക്കാൻ കമ്പനിയുടെ സ്വന്തം രേഖകൾ എന്തൊക്കെയാണ്?'), ('B', 'ഫാത്തിമേ, ഷെയർ സർട്ടിഫിക്കറ്റുകൾ, ഡീമാറ്റ് രേഖകൾ, പിന്നെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് എന്നിവയാണ് പ്രധാന രേഖകൾ.'), ('A', 'ഇവയെല്ലാം ക്യാപ് ടേബിളുമായി ഒത്തു നോക്കേണ്ടതുണ്ടോ?'), ('B', 'തീർച്ചയായും! ക്യാപ് ടേബിൾ ഈ ഔദ്യോഗിക രേഖകളുമായി കൃത്യമായി ഒത്തുപോകണം.')],
 {'title': 'രജിസ്റ്റർ പരിശോധന', 'rows': [('രേഖ', 'ഷെയർ സർട്ടിഫിക്കറ്റ്'), ('പട്ടിക', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്'), ('ഒത്തുനോക്കൽ', 'ക്യാപ് ടേബിൾ')], 'total': ('ലക്ഷ്യം', 'രേഖകൾ ഒപ്പത്തിനൊപ്പം')},
 ['ക്യാപ് ടേബിളും കമ്പനി രേഖകളും ഒത്തു നോക്കുക.', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കൃത്യമായി സൂക്ഷിക്കുക.'],
 'കമ്പനി രേഖകൾ കൃത്യമല്ലെങ്കിൽ\nഇൻവെസ്റ്റർമാർക്ക് സംശയം\nതോന്നും.', topics.CTAS['cap'][1], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=13, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 13: ക്യാപ് ടേബിളും കമ്പനിയുടെ സ്വന്തം രേഖകളും തമ്മിൽ എങ്ങനെ ബന്ധപ്പെട്ടിരിക്കുന്നു എന്ന് ഈ എപ്പിസോഡിൽ പറയുന്നു. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് എത്രത്തോളം പ്രധാനമാണെന്ന് അറിയൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ഇത്തരം വിവരങ്ങൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en="Fathimayude Share Kanakku, episode 13: Learn how the cap table must match the company's own records like the register of members and share certificates. Comment your doubts below. Follow for more business tips.",
 cap_mg='Fathimayude Share Kanakku episode 13: Cap tableum companyude recordsum thammilulla bandham nokku. Comment cheythu doubt chodichu padikku.')
