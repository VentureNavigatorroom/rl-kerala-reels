# cap: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctt235', 'founder_split', 'B', 'rooftop', '3 കാര്യം:\nക്യാപ് ടേബിൾ രേഖപ്പെടുത്താൻ', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ ക്യാപ് ടേബിൾ രേഖകൾ സൂക്ഷിക്കുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, എക്സൽ ഷീറ്റ് മാത്രം പോരാ, മെമ്പർഷിപ്പ് രജിസ്റ്ററും വേണം.'), ('A', 'A', 'വാക്കാൽ കൊടുത്ത ഓഹരി വാഗ്ദാനങ്ങൾ എങ്ങനെ രേഖപ്പെടുത്തും?'), ('V', 'wide', 'ബോർഡ് അനുമതിയോടെ കൃത്യമായി എഴുതി തയ്യാറാക്കണം.')],
 'ഓഹരി രേഖകൾ\nവ്യക്തമായി വെക്കൂ', topics.CTAS['cap'][0], theme='tip',
 cap_ml='കമ്പനിയുടെ ഓഹരി വിവരങ്ങൾ വെറുമൊരു എക്സൽ ഷീറ്റിൽ മാത്രം പോരാ. കമ്പനി രജിസ്റ്ററുകളും ബോർഡ് അനുമതികളും കൃത്യമായി സൂക്ഷിക്കണം. നിങ്ങളുടെ കമ്പനിയിലെ ഓഹരി രേഖകൾ വ്യക്തമാണോ?',
 cap_en='Keeping cap table records only in an Excel sheet is not enough. Ensure statutory registers and board approvals are updated properly. Are your company share records accurate?',
 cap_mg='Company share vivarangal verum excel sheetil mathram pora. Registerukalum board approvalukalum krithyamayi sookshikkanam. Ningalude company share rekhakal vyakthamano?')

duo('ctd236', 'share_transfer', 'B', 'classroom', 'ഓഹരികൾ നൽകിയാൽ\nഅടുത്ത പടി?', [('A', 'wide', 'ആദർശേ, കമ്പനിയിൽ പുതിയ ഓഹരികൾ നൽകിയാൽ പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ROC യിൽ ഫോം PAS-3 ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ഇതിൽ കാലതാമസം വരുത്തിയാൽ പ്രശ്നമാണോ?'), ('V', 'wide', 'അതേ, കൃത്യമായ റിട്ടേൺ ഫയലിംഗ് നിയമപരമായി ആവശ്യമാണ്.')],
 'ഓഹരി വിഹിതം\nകൃത്യമായി നൽകൂ', topics.CTAS['cap'][1], theme='new',
 cap_ml='പുതിയ ഓഹരികൾ അനുവദിച്ചു കഴിഞ്ഞാൽ ROC യിൽ ഫോം PAS-3 വഴി റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. ഇത് ചെയ്യാതിരുന്നാൽ രേഖകൾ അപൂർണ്ണമായിരിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='After allotting new shares, companies must file the return of allotment in form PAS-3 with the ROC. Missing this filing leaves records incomplete. Comment SHARES for more info.',
 cap_mg='Puthiya shares anuvadichu kazhinjaal ROC yil form PAS-3 vazhi return file cheyyendathundu. Ithu cheyyathirunnaal rekhakal apoornamaayirikkum. Ithinakkurichu kooduthal ariyan comment cheyyu.')

duo('ctd237', 'messy_shares', 'A', 'home', 'എക്സൽ ഷീറ്റ്\nമതിയാകുമോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് മാത്രം സൂക്ഷിച്ചാൽ പോരേ?'), ('V', 'V', 'സ്നേഹേ, എക്സൽ സൂക്ഷിച്ചാൽ പോരാ, ഔദ്യോഗിക രജിസ്റ്ററുമായി ഒത്തുനോക്കണം.'), ('A', 'A', 'രണ്ട് രേഖകളിലും മാറ്റങ്ങൾ ഉണ്ടായാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ഒത്തുനോക്കി വ്യത്യാസങ്ങൾ ഉടൻ തന്നെ തിരുത്തണം.')],
 'രേഖകൾ എപ്പോഴും\nകൃത്യമായി മാറ്റൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='എക്സൽ ഷീറ്റിലെ ക്യാപ് ടേബിളും കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഒരേപോലെ ആയിരിക്കണം. വ്യത്യാസങ്ങൾ കണ്ടാൽ ഭാവിയിൽ നിയമപരമായ തടസ്സങ്ങൾ ഉണ്ടാകാം. നിങ്ങളുടെ രേഖകൾ പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en="The cap table in Excel must always match the company's register of members. Mismatches can cause serious legal hurdles later. Have you checked your company registers recently?",
 cap_mg='Excel sheetile cap tableum company register of membersum orepole aayirikkanam. Vyathyasangalkal kandaal bhaviyil niyamaparamaya thadassangal undakam. Ningalude rekhakal parishodhichitto?')

duo('ctd238', 'pre_round', 'A', 'metro', 'പുതിയ ഫണ്ട് വരുമ്പോൾ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'കിരണേ, കമ്പനിയിലേക്ക് പുതിയ നിക്ഷേപം വരുമ്പോൾ ഡൈല്യൂഷൻ ഉണ്ടാകുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഉണ്ടാകും, പുതിയ ഓഹരി ഇറക്കുമ്പോൾ നിങ്ങളുടെ ശതമാനം കുറയും.'), ('A', 'A', 'ഇത് ഒഴിവാക്കാൻ സാധിക്കുമോ?'), ('V', 'wide', 'പുതിയ ആളുകൾക്ക് ഓഹരി കൊടുക്കുമ്പോൾ ഡൈല്യൂഷൻ സ്വാഭാവികമാണ്.')],
 'ഓഹരി മാറ്റങ്ങൾ\nമനസ്സിലാക്കി ചെയ്യൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='പുതിയ ഫണ്ടിംഗ് റൗണ്ടുകളിൽ പുതിയ ഓഹരികൾ ഇറക്കുമ്പോൾ നിലവിലെ ഷെയർഹോൾഡർമാരുടെ ഓഹരി ശതമാനം കുറയുന്നു. ഇതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്. ഇതിനെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Issuing new shares in investment rounds dilutes the percentage held by existing shareholders. Understanding equity dilution is crucial for founders. Comment SHARES for details.',
 cap_mg='Puthiya funding roundukalil puthiya shares irakkumbol nilavile shareholdersinte share percentage kurayunnu. Ithinane dilution ennuparayunnath. Ithinakkurichu kooduthal ariyan comment cheyyu.')

duo('ctd239', 'founder_split', 'B', 'beach', 'വാക്കാൽ പറഞ്ഞ\nഓഹരി വിഹിതം', [('A', 'wide', 'നിഖിലേ, കമ്പനി തുടക്കത്തിൽ സഹായിച്ചയാൾക്ക് നൽകുന്ന ഓഹരികൾ വാക്കാൽ പറഞ്ഞാൽ മതിയോ?'), ('V', 'V', 'ദിവ്യേ, പോരാ, വ്യക്തമായ കരാറും ബോർഡ് അനുമതിയും വേണം.'), ('A', 'A', 'രേഖകൾ ഇല്ലാതെ ഓഹരി വാഗ്ദാനം ചെയ്താൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'ഭാവിയിൽ നിക്ഷേപം വരുമ്പോൾ തർക്കങ്ങൾക്ക് കാരണമാകും.')],
 'കരാറുകൾ എഴുതി\nസുരക്ഷിതമാക്കൂ', topics.CTAS['cap'][0], theme='new',
 cap_ml='തുടക്കത്തിൽ കമ്പനിയെ സഹായിച്ചവർക്ക് നൽകുന്ന ഓഹരി വാഗ്ദാനങ്ങൾ രേഖാമൂലം ബോർഡ് അനുമതിയോടെ ആയിരിക്കണം. വാക്കാൽ പറയുന്ന വാഗ്ദാനങ്ങൾ ഭാവിയിൽ വലിയ പ്രശ്നങ്ങൾ ഉണ്ടാക്കാം. ഓഹരി കൈമാറ്റങ്ങളെക്കുറിച്ച് അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Promises of equity to early supporters must be properly written down and approved by the board. Verbal promises often lead to co-founder or legal disputes later. Comment CAPTABLE for details.',
 cap_mg='Thudakkathil companyeye sahayichavarkku nalkunna share vagdanangal rekhamoolam board approvalode aayirikkanam. Vakkal parayunna vagdanangal bhaviyil valiya prashangal undakam. Comment cheyyu.')

desk('ctk007', 'messy_shares', 'A', 'കമ്പനിയുടെ ROC ഫയലിംഗ്\nചെയ്തില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?', [('W', 'wide', 'കമ്പനിയുടെ ROC ഫയലിംഗ് വിട്ടുപോയാൽ ഇൻവെസ്റ്റർ പിന്മാറുമോ?'), ('K', 'react:mouth', 'ഇല്ല. രേഖകളും ക്യാപ് ടേബിളും ഒത്തുപോയില്ലെങ്കിൽ അവർ പിന്മാറും.'), ('W', 'close', 'നമ്മുടെ സ്വന്തം പേപ്പർ കണക്ക് മാത്രം പോരെ?'), ('K', 'panel:docs', 'പോരാ. റോസ്മേരി ഓഹരി നൽകിയപ്പോൾ ഫോം PAS-3 നൽകാൻ മറന്നു.'), ('K', 'panel:rejected', 'പരിശോധനയിൽ ക്യാപ് ടേബിളും ROC രേഖകളും തമ്മിൽ മാച്ചായില്ല.'), ('W', 'think:office', 'അപ്പോൾ നമ്മൾ ഉണ്ടാക്കിയ കണക്ക് മാത്രം വെച്ച് പോകാൻ പറ്റില്ലേ?'), ('K', 'panel:tick', 'പറ്റില്ല. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കൃത്യമായി സൂക്ഷിക്കണം.'), ('K', 'panel:signature', 'ഓഹരി നൽകുമ്പോൾ ROC റിക്കോർഡ്സിലും അത് ഉണ്ടാകണം.'), ('W', 'gag:papers', 'എന്റെ ദൈവമേ, ഇനി പഴയ പേപ്പറുകൾ എല്ലാം പരിശോധിക്കണം!'), ('K', 'wide', 'സാരമില്ല. എല്ലാം ഒത്തുനോക്കി ഫയൽ ചെയ്താൽ മതി.')],
 'ഓഹരി രേഖകൾ\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['cap'][0], example='റോസ്മേരി', theme='faq', opener='docs',
 cap_ml='കമ്പനിയിൽ പുതിയ ഓഹരികൾ അനുവദിച്ചാൽ ഫോം PAS-3 വഴി ROC അറിയിക്കണം. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഫയലിംഗുകളും ക്യാപ് ടേബിളുമായി ഒത്തുപോകണം. ഡ്യു ഡി ലിജൻസിൽ തെറ്റുകൾ കണ്ടാൽ ഇൻവെസ്റ്റർമാർ പിന്മാറാൻ സാധ്യതയുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. കൂടുതൽ അറിയാൻ CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When new shares are issued, Form PAS-3 must be filed with the ROC. The cap table must match the register of members and official filings. Discrepancies during due diligence can delay funding. Drop your questions in the comments; we will make reels on good ones. Comment CAPTABLE for more.',
 cap_mg='Kampaniyil puthiya oharikal anuvadichal Form PAS-3 vazhi ROC ariyikkanam. Register of membersum filingsum cap table-umaayi otthupokanam. Due diligence samayathu thettukal kandal investors pinmaaran saadhyathayundu. Ningalkku ithil enthane samshayam? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum. Kooduthal ariyaan CAPTABLE ennu comment cheyyoo.')
