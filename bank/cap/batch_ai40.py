# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd298', 'pre_round', 'A', 'office', 'ഷെയർ സർട്ടിഫിക്കറ്റ് ഇല്ലാതെ\nനിക്ഷേപം സ്വീകരിക്കാമോ?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപം വാങ്ങിയ ശേഷം ഓഹരി രേഖകൾ നൽകിയില്ല.'), ('V', 'V', 'നേഹ, എക്സൽ ഷീറ്റിൽ എഴുതിയാൽ പോരെ?'), ('A', 'A', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിലും ROC ഫയലിംഗിലും ഇത് കാണിക്കണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമല്ലെങ്കിൽ ഡ്യൂ ഡിലിജൻസിൽ പണി കിട്ടും.')],
 'രേഖകൾ കൃത്യമാക്കൂ,\nപ്രശ്നങ്ങൾ ഒഴിവാക്കൂ.', topics.CTAS['cap'][1], theme='crm',
 cap_ml='കമ്പനിയുടെ ഓഹരി വിവരങ്ങളും രേഖകളും കൃത്യമായി സൂക്ഷിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഇതുപോലുള്ള വിവരങ്ങൾക്കായി പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en='Learn how to maintain company share records properly. Follow the page for more business tips.',
 cap_mg='Kompanyude share vivarangalum rekhakalum krishtamayi sookshikendathu enganeyennu nokkam. Ithupolaulla vivarangalkayi page follow cheyoo.')

duo('ctd299', 'messy_shares', 'A', 'library', 'ഓഹരി കൈമാറ്റം ചെയ്ത ശേഷം ഫോം\nനൽകിയില്ലേ?', [('A', 'wide', 'അനൂപേ, ഓഹരികൾ കൈമാറിയ കാര്യം ആർക്കെങ്കിലും അറിയാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, രേഖകളിൽ മാറ്റം വരുത്താൻ മറന്നുപോയോ?'), ('A', 'A', 'അലോട്ട്മെന്റിന് ശേഷം PAS-3 ഫയൽ ചെയ്യേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഇത് ചെയ്യാതിരുന്നാൽ പിന്നീട് വലിയ പ്രശ്നമാകും.')],
 'ഓഹരി മാറ്റങ്ങൾ,\nകൃത്യമായി ഫയൽ ചെയ്യൂ.', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ ചെയ്യേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='What are the key steps when transferring shares? Comment below.',
 cap_mg='Share kaimattam cheyumbol cheyenda pradhana karyangal entokkeyanu? Comment cheyoo.')

duo('ctd301', 'demat_due', 'A', 'home', 'ഡ്യൂ ഡിലിജൻസിൽ കണക്കുകൾ തമ്മിൽ\nപൊരുത്തപ്പെടുന്നില്ലേ?', [('A', 'wide', 'അരുണേ, ഇൻവെസ്റ്റർ പരിശോധിക്കുമ്പോൾ രേഖകൾ തമ്മിൽ വ്യത്യാസമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എക്സൽ ഷീറ്റും ROC ഫയലിംഗും രണ്ടാണ്.'), ('A', 'A', 'ക്യാപ് ടേബിളും കമ്പനിയുടെ രജിസ്റ്ററും ഒരേപോലെ ഇരിക്കണം.'), ('V', 'wide', 'ഈ പൊരുത്തക്കേടുകൾ വലിയ റെഡ് ഫ്ലാഗ് ആണ്.')],
 'കണക്കുകൾ ഒപ്പത്തിനൊപ്പം,\nസംശയങ്ങൾ തീർക്കൂ.', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഡ്യൂ ഡിലിജൻസിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What are the key things to check in due diligence? Comment CAPTABLE.',
 cap_mg='Due diligence-il shraddikkenda pradhana karyangal entokkeyanu? Comment CAPTABLE.')

duo('ctd303', 'pre_round', 'B', 'home', 'ഓരോ പുതിയ ഫണ്ട് വരുമ്പോഴും നിങ്ങളുടെ\nശതമാനം കുറയുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ നിക്ഷേപകർ വരുമ്പോൾ പഴയ ഷെയർ ശതമാനം കുറയും.'), ('V', 'V', 'സ്നേഹേ, ഇതിനെയാണ് ഡില്യൂഷൻ എന്ന് വിളിക്കുന്നത്.'), ('A', 'A', 'മുൻകൂട്ടി കണക്കുകൂട്ടാതെ ഇറങ്ങിയാൽ നഷ്ടം വരും.'), ('V', 'wide', 'ആകെ ഓഹരികളുടെ കണക്ക് കൃത്യമായി അറിയണം.')],
 'ഡില്യൂഷൻ മനസ്സിലാക്കൂ,\nകണക്കുകൾ സൂക്ഷിക്കൂ.', topics.CTAS['cap'][0], theme='new',
 cap_ml='നിക്ഷേപങ്ങൾ സ്വീകരിക്കുമ്പോൾ ഓഹരികളിൽ ഉണ്ടാകുന്ന മാറ്റങ്ങൾ എന്തൊക്കെയാണ്? CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What changes happen to shares when accepting investments? Comment CAPTABLE.',
 cap_mg='Nkshepangal swekarikkumbol share-kalil undakunna matrangal entokkeyanu? Comment CAPTABLE.')

