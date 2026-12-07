# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('lcd023', 'home_office', 'B', 'library', 'ജിഎസ്ടി ഉണ്ടെങ്കിൽ പിന്നെ എന്തിനാണ്?', [('A', 'wide', 'അനൂപേ, ജിഎസ്ടി എടുത്ത സ്ഥിതിക്ക് ഷോപ്സ് ആക്ട് എന്തിനാ?'), ('V', 'V', 'ഗ്രീഷ്മേ, രണ്ടും രണ്ടാണോ അതോ ഒന്നു തന്നെയാണോ?'), ('A', 'A', 'ജിഎസ്ടി ഇതൊരിക്കലും പകരം വെക്കുന്നില്ല.'), ('V', 'wide', 'രണ്ടും الگ الگ കാര്യങ്ങളാണ്.')],
 'ജിഎസ്ടി മാത്രം പോരാ\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ജിഎസ്ടി എടുത്തതുകൊണ്ട് ഷോപ്സ് ആക്ട് ഒഴിവാക്കാൻ ആകില്ല. രണ്ടും വ്യത്യസ്ത ആവശ്യങ്ങൾക്കുള്ളതാണ്.',
 cap_en='Having GST does not replace the Shops Act. Both are required for different purposes.',
 cap_mg='GST eduthathukondu Shops Act ozhivaakkaan aakilla. Randum vyathyastha aavashyangalkkullaathaanu.')

duo('lcd024', 'no_staff_shop', 'B', 'gym', 'കട തുടങ്ങിയിട്ട് എത്ര ദിവസമായി?', [('A', 'wide', 'ജസ്റ്റിനേ, കട തുറന്നിട്ട് കുറെ ദിവസമായി, പേപ്പർ നോക്കിയില്ല.'), ('V', 'V', 'റിയാ, ഇനി വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('A', 'A', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം ആണ് രജിസ്ട്രേഷൻ വേണ്ടത്.'), ('V', 'wide', 'സമയം കളയാതെ ഉടൻ തന്നെ ചെയ്യുക.')],
 'സമയം കളയാതെ ചെയ്യൂ\nരജിസ്ട്രേഷൻ എളുപ്പമാണ്', topics.CTAS['kl'][0], theme='faq',
 cap_ml='കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുത്തിരിക്കണം.',
 cap_en='Shops Act registration must be completed within 60 days of starting the shop.',
 cap_mg='Kada thudangi arupathe ദിവസത്തിനകം Shops Act registration eduthirikkanam.')

duo('lcd025', 'salaried_staff_kl', 'A', 'metro', 'സർട്ടിഫിക്കറ്റ് കാലാവധി തീരാറായോ?', [('A', 'wide', 'കിരണേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരാൻ പോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇനി എപ്പോഴാണ് ഇത് പുതുക്കേണ്ടത്?'), ('A', 'A', 'കാലവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുൻപ് അപേക്ഷിക്കണം.'), ('V', 'wide', 'ഓൺലൈൻ പോർട്ടൽ വഴി ഇത് എളുപ്പം ചെയ്യാം.')],
 'കാലവധി തീരും മുൻപ്\nപുതുക്കാൻ അപേക്ഷിക്കൂ', topics.CTAS['kl'][1], theme='new',
 cap_ml='സർട്ടിഫിക്കറ്റ് കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുൻപ് ഓൺലൈനായി പുതുക്കാൻ അപേക്ഷിക്കണം.',
 cap_en='Apply for renewal online at least 30 days before the certificate expires.',
 cap_mg='Certificate kaalavadhi theerunathinu munpu 30 divasam munpu online aayi puthuppikkan আবেদন cheyyuka.')

duo('lcd026', 'new_shop', 'B', 'home', 'ശമ്പളത്തിൽ നിന്ന് പിടിച്ച തുക?', [('A', 'wide', 'അരുണേ, ശമ്പള സ്ലിപ്പിൽ ഒരു പുതിയ പിടുത്തം കാണുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് ഇൻകം ടാക്സ് ആണോ?'), ('A', 'A', 'അതല്ല, ഇത് പ്രൊഫഷണൽ ടാക്സ് ആണ്.'), ('V', 'wide', 'സ്ഥാപന ഉടമ പിടിച്ചു ലോക്കൽ ബോഡിക്ക് നൽകുന്നതാണ്.')],
 'പ്രൊഫഷണൽ ടാക്സ് പിടിക്കുന്നത്\nതദ്ദേശ സ്ഥാപനങ്ങൾക്ക് വേണ്ടിയാണ്', topics.CTAS['kl'][0], theme='crm',
 cap_ml='പ്രൊഫഷണൽ ടാക്സ് സ്ഥാപന ഉടമയാണ് ശമ്പളത്തിൽ നിന്ന് പിടിച്ച് തദ്ദേശ സ്ഥാപനങ്ങൾക്ക് നൽകുന്നത്.',
 cap_en='Professional tax is deducted by the employer and paid to the local body.',
 cap_mg='Professional tax sthapanavadama aanu sambalathil ninnu pidichu thadesha sthapanangalkku nalkunnathu.')

duo('lct027', 'town_business', 'A', 'beach', '3 കാര്യം: കട തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'നിഖിലേ, പുതിയ കട തുടങ്ങുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'ദിവ്യേ, എന്തൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'ലോക്കൽ ബോഡി ലൈസൻസ്, ഷോപ്സ് ആക്ട്, ടാക്സ്.'), ('V', 'wide', 'ഇവയെല്ലാം കൃത്യമായി ചെയ്തു തുടങ്ങുക.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['kl'][1], theme='tip',
 cap_ml='പുതിയ കട തുടങ്ങുമ്പോൾ ലൈസൻസും രജിസ്ട്രേഷനും നിർബന്ധമാണ്. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Licences and registrations are mandatory when starting a new shop. Send this to a friend starting a shop.',
 cap_mg='Puthiya kada thudangumbol licence-um registration-um nirbandhamaanu. Puthiya kada thudangunna suhruthinu ithu ayakku.')

