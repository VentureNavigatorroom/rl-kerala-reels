# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd094', 'partnership_raise', 'A', 'office', 'പാർട്ണർഷിപ്പിൽ ഇൻവെസ്റ്ററെ\nചേർക്കാമോ?', [('A', 'wide', 'രാഹുലേ, പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയറുകൾ ഇല്ല.'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെ പണം വാങ്ങും?'), ('A', 'A', 'ഇൻവെസ്റ്ററെ പുതിയ പങ്കാളിയാക്കണം.'), ('V', 'wide', 'ബാധ്യതയും കൂടെ വരുമെന്നോർക്കുക.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nമാത്രം തീരുമാനം എടുക്കുക', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങളിൽ ഇൻവെസ്റ്ററെ ചേർക്കുമ്പോൾ ഉള്ള ബാധ്യതകളെക്കുറിച്ച് അറിയാം. ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the liabilities when adding an investor to a partnership firm. Send this to friends.',
 cap_mg='Partnership firm-il investor-ne cherkumbolulla liability-kalrikyum ariyan ithu ayachu kodukku.')

duo('ffd095', 'stock_credit', 'B', 'library', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nനഷ്ടമോ?', [('A', 'wide', 'അനൂപേ, സപ്ലയറുടെ കടം കൂടുമ്പോൾ.'), ('V', 'V', 'ഗ്രീഷ്മേ, ചെലവ് നോക്കിയിട്ടുണ്ടോ?'), ('A', 'A', 'നഷ്ടപ്പെടുന്ന കിഴിവുകൾ വലുതാണ്.'), ('V', 'wide', 'ലോൺ ചിലപ്പോൾ ലാഭകരമാകും.')],
 'കണക്കുകൾ കൃത്യമായി\nപരിശോധിക്കുക', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ നഷ്ടം വരുന്നത് എങ്ങനെയെന്ന് നോക്കാം. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="Let's see how taking stock on credit causes losses. Comment your thoughts.",
 cap_mg='Kadamayi stock edukumbol nashtam varunnathu enganeyennu nokkam. Ningalude abhiprayangal comment cheyyu.')

duo('ffd100', 'partnership_raise', 'B', 'classroom', 'ഇൻവെസ്റ്റർക്ക് ഷെയർ നൽകുമ്പോൾ', [('A', 'wide', 'ആദർശേ, പണത്തിനായി ഓഹരി നൽകുന്നു.'), ('V', 'V', 'നിമ്മീ, ഓഹരികൾ സ്ഥിരമായി കുറയും.'), ('A', 'A', 'ഭാവിയിലെ ലാഭവും പങ്കിടണം.'), ('V', 'wide', 'തീരുമാനം ആലോചിച്ച് എടുക്കുക.')],
 'ഓഹരികൾ നൽകും മുൻപ്\nകണക്കുകൾ നോക്കുക', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർക്ക് ഓഹരികൾ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയാം. ഈ വിവരങ്ങൾ മറ്റുള്ളവരിലേക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Know what to keep in mind when giving shares to investors. Share this info with others.',
 cap_mg='Investor-ku share nalkumbol shraddhikenda karyangal ariyanam. Ee vivarangal mattullavarilekku share cheyyu.')

desk('ffk006', 'profitable_shop', 'A', 'ലാഭമുള്ള കടയ്ക്ക്\nഇൻവെസ്റ്റർ വേണോ?', [('W', 'wide', 'സത്യം പറ, ബിസിനസ് വളർത്താൻ ലോൺ ആണോ നല്ലത് അതോ ഇൻവെസ്റ്ററെ ചേർക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ആഷിക് ശ്രദ്ധಿಸാത്ത ഒരു കാര്യമുണ്ട്.'), ('W', 'close', 'എന്താ ആ വ്യത്യാസം?'), ('K', 'panel:bank', 'ലോൺ തിരിച്ചടച്ചാൽ തീർന്നു.'), ('K', 'panel:growth', 'എന്നാൽ ഇൻവെസ്റ്റർക്ക് ബിസിനസ് ലാഭത്തിന്റെ ഒരു പങ്ക് കൊടുക്കണം.'), ('W', 'think:scale', 'അപ്പൊ എത്രകാലം കൊടുക്കേണ്ടി വരും?'), ('K', 'panel:calendar', 'അയാൾ ആ ഷെയർ കൈവശം വെക്കുന്നിടത്തോളം കാലം ലാഭവിഹിതം നൽകേണ്ടി വരും.'), ('K', 'panel:shield', 'സ്ഥിരമായി ലാഭമുള്ള ഒരു കടയ്ക്ക് ലോൺ എടുക്കുന്നതാണ് പലപ്പോഴും ലാഭകരം.'), ('W', 'gag:papers', 'അതുകൊണ്ട് പലിശ നോക്കി മാത്രം തീരുമാനം എടുക്കരുത്!'), ('K', 'react:laugh', 'കൃത്യമായി കണക്ക് കൂട്ടി മാത്രം തീരുമാനം എടുക്കുക.')],
 'ലോണോ ഇൻവെസ്റ്ററോ?\nകണക്ക് നോക്കി തീരുമാനിക്ക്', topics.CTAS['fundfit'][0], example='ആഷിക്', theme='faq', opener='shop',
 cap_ml='ലാഭമുള്ള ബിസിനസ് വളർത്താൻ ലോൺ എടുക്കുന്നതാണോ അതോ ഇൻവെസ്റ്ററെ ചേർക്കുന്നതാണോ നല്ലത്? രണ്ട് രീതികളും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? ഇത് നിങ്ങൾ ആലോചിച്ചിട്ടുണ്ടോ?',
 cap_en='Is a loan or an investor better for a growing, profitable business? What are the key differences to consider? Have you thought about this?',
 cap_mg='ലാഭമുള്ള ബിസിനസ് വളർത്താൻ ലോൺ ആണോ ഇൻവെസ്റ്റർ ആണോ നല്ലത് എന്ന് അറിയാമോ?')

desk('ffk007', 'partnership_raise', 'A', 'പാർട്ണർഷിപ്പ് ഫേമിന്\nപണം വേണോ?', [('W', 'wide', 'സത്യം പറ, പാർട്ണർഷിപ്പ് ഫേമിലേക്ക് ഇൻവെസ്റ്ററെ ചേർക്കാൻ എളുപ്പമാണോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ രാഹുൽ അറിയാത്ത ഒരു നിയമമുണ്ട്.'), ('W', 'close', 'എന്താ ആ നിയമം?'), ('K', 'panel:certificate', 'പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിന് ഷെയറുകൾ ഇല്ല.'), ('K', 'panel:handshake', 'അതുകൊണ്ട് ഇൻവെസ്റ്റർക്ക് പണം നൽകി പങ്കാളിയായി ചേരേണ്ടി വരും.'), ('W', 'think:warning', 'അപ്പൊ ബാധ്യത വരുമോ?'), ('K', 'panel:shield', 'പങ്കാളിയാകുമ്പോൾ ബിസിനസിന്റെ ബാധ്യതയും ഒപ്പം പങ്കിടേണ്ടി വരും.'), ('K', 'panel:tick', 'എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം ഇതിന് തീർച്ചയായും ആവശ്യമാണ്.'), ('W', 'gag:shake', 'അല്ലെങ്കിൽ ആദ്യം കമ്പനിയാക്കി മാറ്റേണ്ടി വരും!'), ('K', 'wide', 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കി മാത്രം മുന്നോട്ട് പോവുക.')],
 'പാർട്ണർഷിപ്പ് ഫേം;\nനിയമങ്ങൾ അറിയുക', topics.CTAS['fundfit'][1], example='രാഹുൽ', theme='faq', opener='office',
 cap_ml='പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിലേക്ക് പുതിയ നിക്ഷേപകരെ ചേർക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഷെയറുകൾ ഇല്ലാത്ത ഈ സ്ഥാപനങ്ങളിൽ എങ്ങനെ പണം സമാഹരിക്കാം? ഇത് നിങ്ങൾക്കറിയാമോ?',
 cap_en='What should you keep in mind when adding new investors to a partnership firm? How do you raise funds in firms without shares? Do you know this?',
 cap_mg='പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങളിൽ നിക്ഷേപകരെ ചേർക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?')

