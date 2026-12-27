# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd171', 'employee_nda', 'A', 'office', 'ജീവനക്കാരൻ ഒപ്പിട്ട NDA കമ്പനി\nവിട്ടാലും നിൽക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരൻ കമ്പനി വിട്ടുപോയാലും എൻഡിഎ ബാധകമാണോ?'), ('V', 'V', 'നേഹ, അത് കരാറിലെ വ്യവസ്ഥകളെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'വിവരങ്ങൾ രഹസ്യമായി സൂക്ഷിക്കാൻ കാലപരിധി വേണം.'), ('V', 'wide', 'രഹസ്യങ്ങൾ പുറത്തുപോകാതിരിക്കാൻ കൃത്യമായ വ്യവസ്ഥകൾ വേണം.')],
 'കരാർ വ്യവസ്ഥകൾ\nശ്രദ്ധിക്കുക', topics.CTAS['nda'][0], theme='crm',
 cap_ml='ജീവനക്കാരൻ കമ്പനി വിടുമ്പോൾ എൻഡിഎ കരാർ എങ്ങനെ ബാധകമാകുന്നു എന്ന് നോക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Understand how employee NDAs work even after leaving the company. Drop your thoughts below.',
 cap_mg='Jeevanakkaran company vidumbol NDA eppozhum valid aano? Comment your doubts.')

duo('ndd172', 'vendor_supplier', 'B', 'library', 'സപ്ലയർക്ക് നൽകുന്ന ഡാറ്റയ്ക്ക് NDA\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'അനൂപേ, സപ്ലയർക്ക് ഡിസൈൻ അയക്കുമ്പോൾ എൻഡിഎ വേണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ബിസിനസ് രഹസ്യങ്ങൾ കൈമാറുമ്പോൾ കരാർ നിർബന്ധമാണ്.'), ('A', 'A', 'എന്ത് വിവരമാണ് രഹസ്യമെന്ന് വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'രഹസ്യസ്വഭാവമുള്ള വിവരങ്ങൾ സുരക്ഷിതമായി സൂക്ഷിക്കുക.')],
 'വിവരങ്ങൾ സൂക്ഷിക്കുക\nസുരക്ഷിതമായി', topics.CTAS['nda'][1], theme='faq',
 cap_ml='സപ്ലയർമാരുമായി ഡാറ്റ പങ്കുവെക്കുമ്പോൾ എൻഡിഎ എത്രത്തോളം പ്രധാനം എന്ന് അറിയാമോ?',
 cap_en='Why sharing data with suppliers needs a proper NDA agreement. Let us know what you think.',
 cap_mg='Supplierkku data kodukkumbol NDA evvide okke venam? Comment SECRET.')

duo('ndd173', 'freelancer_nda', 'B', 'rooftop', 'ഫ്രീലാൻസർക്കായി കോഡ് അയക്കുമ്പോൾ NDA\nബാധകമോ?', [('A', 'wide', 'ശ്യാമേ, ഫ്രീലാൻസർക്ക് സോഴ്സ് കോഡ് അയക്കുന്നതിന് മുൻപ്?'), ('V', 'V', 'ആര്യേ, പരസ്പര വിശ്വാസത്തിനൊപ്പം നിയമപരമായ കരാറും വേണം.'), ('A', 'A', 'കോഡ് ദുരുപയോഗം ചെയ്യാതിരിക്കാൻ വ്യവസ്ഥകൾ ചേർക്കണം.'), ('V', 'wide', 'ഉടമസ്ഥാവകാശം വ്യക്തമാക്കുന്ന കരാർ ഒപ്പിടുക.')],
 'കോഡ് സുരക്ഷിതം\nകരാറിലൂടെ', topics.CTAS['nda'][0], theme='new',
 cap_ml='ഫ്രീലാൻസർമാർക്ക് കോഡ് അയക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Things to keep in mind when sharing code with freelance developers.',
 cap_mg='Freelancerkku code anachumbol NDA endhukondu venam? Comment your questions.')

duo('ndd174', 'agency_client', 'A', 'metro', 'ക്ലയന്റ് തന്ന പ്രോജക്റ്റിൽ NDA\nലംഘിച്ചാൽ എന്ത്?', [('A', 'wide', 'കിരണേ, ക്ലയന്റിന്റെ വിവരങ്ങൾ മറ്റൊരാൾക്ക് കൊടുത്താൽ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് വലിയ നിയമപ്രശ്നങ്ങൾക്ക് കാരണമാകും.'), ('A', 'A', 'കോടതി വഴി നഷ്ടപരിഹാരം തേടാൻ വ്യവസ്ഥയുണ്ട്.'), ('V', 'wide', 'കരാർ ലംഘനം ബിസിനസിനെ ഗുരുതരമായി ബാധിക്കും.')],
 'കരാർ ലംഘനം\nവലിയ പ്രശ്നം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ക്ലയന്റ് ഡാറ്റ സുരക്ഷിതമായി സൂക്ഷിക്കേണ്ടതിന്റെ പ്രാധാന്യം എന്താണ്?',
 cap_en='Why client data protection and NDA compliance are crucial for agencies.',
 cap_mg='Client data leak aayal undakunna prasrangal enthu? Comment SECRET.')

duo('ndt176', 'employee_nda', 'A', 'office', '3 കാര്യം: ജീവനക്കാരുടെ NDA-യിൽ\nഉണ്ടായിരിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, എൻഡിഎ കരാറിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('V', 'V', 'നേഹ, രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം വേണം.'), ('A', 'A', 'കരാർ ബാധകമാകുന്ന കാലപരിധി വ്യക്തമാക്കണം.'), ('V', 'wide', 'നിയമപരമായ പരിഹാര മാർഗ്ഗങ്ങൾ എഴുതിയിരിക്കണം.')],
 'വ്യക്തമായ കരാർ\nനല്ല സുരക്ഷ', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ജീവനക്കാരുടെ എൻഡിഎ കരാർ തയാറാക്കുമ്പോൾ പ്രധാനമായും ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.',
 cap_en='Three key things to include in every employee NDA contract.',
 cap_mg='3 karyangal employee NDA tharakkumbol sradhikkuka. Comment SECRET.')

duo('ndd177', 'founder_pitching', 'A', 'office', 'പൊതുവായി അറിയുന്ന കാര്യങ്ങൾക്ക് NDA\nബാധകമോ?', [('A', 'wide', 'രാഹുലേ, എല്ലാവർക്കും അറിയാവുന്ന വിവരങ്ങൾ രഹസ്യമാണെന്ന് പറയാമോ?'), ('V', 'V', 'നേഹ, പൊതുമണ്ഡലത്തിലുള്ള വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമല്ല.'), ('A', 'A', 'സ്വന്തമായി കണ്ടെത്തിയ വിവരങ്ങളും ഒഴിവാക്കപ്പെടും.'), ('V', 'wide', 'നിയമപരമായി സാധുവായ വിവരങ്ങൾ മാത്രം ഉൾപ്പെടുത്തുക.')],
 'പൊതു വിവരങ്ങൾ\nഒഴിവാക്കപ്പെടുന്നു', topics.CTAS['nda'][0], theme='new',
 cap_ml='എൻഡിഎ കരാറിൽ ഏതൊക്കെ വിവരങ്ങൾ ഉൾപ്പെടുത്താൻ കഴിയില്ല എന്ന് നോക്കൂ. ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What information cannot be protected under an NDA. Send this reel to a friend starting a business.',
 cap_mg='Public aaya karyangalkku NDA work aakumo? Send this reel to a friend starting a shop.')

desk('ndk011', 'employee_nda', 'A', 'ജീവനക്കാരൻ മാറുമ്പോൾ\nകസ്റ്റമർ ലിസ്റ്റ് കൊണ്ടുപോകുമോ?', [('W', 'wide', 'എന്റെ കസ്റ്റമർ ലിസ്റ്റുമായി ജീവനക്കാരൻ പുതിയ കട തുടങ്ങിയാൽ ഞാൻ എന്ത് ചെയ്യും?'), ('K', 'react:mouth', 'അതുകൊണ്ടാണ് ജോലിയിൽ കയറുമ്പോൾ തന്നെ കൃത്യമായ NDA ഒപ്പിടേണ്ടത്.'), ('W', 'close', 'ഉദയൻ തന്റെ സ്റ്റാഫിനെ കൊണ്ട് ഇത് ഒപ്പിടീച്ചിട്ടുണ്ടോ?'), ('K', 'panel:office', 'അവൻ കസ്റ്റമർ വിവരങ്ങൾ രഹസ്യമായി വെക്കുമെന്ന് കരാറിൽ വാങ്ങിയിട്ടുണ്ട്.'), ('K', 'panel:clock', 'ജോലി പോയാലും നിശ്ചിത കാലത്തേക്ക് ഈ വിവരങ്ങൾ ഉപയോഗിക്കാൻ പാടില്ല.'), ('W', 'think:search', 'സാധാരണ പേപ്പറിൽ എഴുതി വാങ്ങിയാൽ കോടതിയിൽ നിൽക്കുമോ?'), ('K', 'panel:scale', 'ഇല്ല. സംസ്ഥാന നിയമപ്രകാരം മുദ്രപ്പത്രം പതിച്ച് വേണം ഇത് തയ്യാറാക്കാൻ.'), ('K', 'panel:warning', 'പബ്ലിക്കായി കിട്ടുന്ന വിവരങ്ങൾ സംരക്ഷിക്കാൻ NDA കൊണ്ട് കഴിയില്ല.'), ('W', 'gag:shake', 'ഇതിപ്പോ വലിയ പണിയായല്ലോ! എല്ലാം നിയമപരമായി തന്നെ ചെയ്യണം.'), ('K', 'react:laugh', 'അതെ, ഡ്രാഫ്റ്റ് ചെയ്ത കരാർ ഉണ്ടെങ്കിൽ നിനക്ക് കോടതിയെ സമീപിക്കാം.'), ('W', 'close', 'ഇന്ന് തന്നെ ആ പേപ്പർ റെഡിയാക്കണം!')],
 'ബിസിനസ് രഹസ്യങ്ങൾക്കായി\nശരിയായ NDA തയ്യാറാക്കൂ', topics.CTAS['nda'][1], example='ഉദയൻ', theme='new', opener='team',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് രഹസ്യങ്ങളും കസ്റ്റമർ ലിസ്റ്റും സംരക്ഷിക്കാൻ NDA സഹായിക്കും. കൃത്യമായ നിയമസാധുതയുള്ള കരാറുകൾ എങ്ങനെ തയ്യാറാക്കാം? ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ SECRET എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Protect your business secrets and customer lists with a properly drafted NDA. Learn why stamping is important for legal validity in India. How do you handle employee confidentiality? Comment SECRET to know more.',
 cap_mg='Business secrets safe aano? Employee NDA sign cheyyunnathinte karyam ariyo? Learn about legal contracts and protection. SECRET ennu comment cheyyu.')

