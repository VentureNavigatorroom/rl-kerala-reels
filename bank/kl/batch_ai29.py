# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd152', 'new_shop', 'A', 'office', 'ആളുകൾ വരുത്തുന്ന വലിയൊരു ലൈസൻസ്\nതെറ്റ്', [('A', 'wide', 'രാഹുലേ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ മറക്കുന്നവരുണ്ട്.'), ('V', 'V', 'നേഹ, കട തുടങ്ങി എത്ര ദിവസത്തിനകം വേണം?'), ('A', 'A', 'അറുപത് ദിവസത്തിനകം ഓൺലൈൻ വഴി ചെയ്യണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് തന്നെ ഇത് എടുക്കുക.')],
 'വൈകിയാൽ പണി കിട്ടും\nകൃത്യമായി ചെയ്യുക', topics.CTAS['kl'][0], theme='faq',
 cap_ml='പുതിയ കട തുടങ്ങിയാൽ അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ട് എടുക്കണം. ഇത് ഓൺലൈൻ വഴിയാണ് ചെയ്യേണ്ടത്. നിങ്ങളുടെ കടയ്ക്കായി ഇത് ചെയ്യാറുണ്ടോ?',
 cap_en='Got a new shop? Complete your Shops Act registration within sixty days online. Do you follow this rule?',
 cap_mg='Puthiya kada thudangiyal arupathe divasathinakam Shops Act edukkanam. Ithu online vazhiyaanu cheyyendathu. Ningal ithu cheyyarundo?')

duo('lcd153', 'no_staff_shop', 'A', 'rooftop', 'സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട്\nവേണം', [('A', 'wide', 'ശ്യാമേ, കടയിൽ വേറെ ആരും ജോലിക്ക് ഇല്ല.'), ('V', 'V', 'ആര്യേ, എന്നിട്ടും ഷോപ്സ് ആക്ട് എടുക്കണോ?'), ('A', 'A', 'ആളുകൾ ഇല്ലെങ്കിലും ഈ നിയമം ബാധകമാണ്.'), ('V', 'wide', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം ചെയ്യണം.')],
 'ആളുകൾ ഇല്ലെങ്കിലും\nരജിസ്ട്രേഷൻ വേണം', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കടയിൽ ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. ഇത് നിർബന്ധമായ നിയമമാണ്. നിങ്ങൾക്ക് ഈ സംശയം ഉണ്ടായിരുന്നോ?',
 cap_en='Even with zero staff, Shops Act registration is mandatory. Did you have this doubt too?',
 cap_mg='Kadayil jeevanakkar illengilum Shops Act registration edukkanam. Ithu nirbandhamaaya niyamamanu. Ningalukku ee samshayam undayirunno?')

duo('lcd154', 'salaried_staff_kl', 'A', 'hospital', 'പ്രൊഫഷണൽ ടാക്സ് പിടിക്കുന്നത് ആര്?', [('A', 'wide', 'ജോസഫേ, ശമ്പളത്തിൽ നിന്നും പ്രൊഫഷണൽ ടാക്സ് കുറയ്ക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ആരുടെ അക്കൗണ്ടിലേക്കാണ് പോകുന്നത്?'), ('A', 'A', 'സ്ഥാപനം ഇത് പിടിച്ച് ലോക്കൽ ബോഡിക്ക് നൽകും.'), ('V', 'wide', 'പരമാവധി തുക പരിധിയുമുണ്ട്.')],
 'തൊഴിലുടമ പിടിക്കും\nസ്ഥലത്ത് അടയ്ക്കും', topics.CTAS['kl'][1], theme='faq',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് പ്രൊഫഷണൽ ടാക്സ് കുറച്ച് ലോക്കൽ ബോഡിക്ക് അടയ്ക്കുന്നത് സ്ഥാപനമാണ്. ഇതിന്റെ പരമാവധി പരിധി അറിയാമോ?',
 cap_en='Professional tax is deducted by the employer and paid to the local body. Do you know its maximum limit?',
 cap_mg='Sambalathil ninnu professional tax kurachu local bodykku adaykkunnathu sthapanamanu. Ithinte paramavadhi paridhi ariyamo?')

duo('lct157', 'home_office', 'B', 'home', '3 കാര്യം: ലൈസൻസുകൾ മാറ്റി വെക്കരുത്', [('A', 'wide', 'അരുണേ, കട തുടങ്ങിയാൽ ലൈസൻസുകൾ വേണം.'), ('V', 'V', 'സ്നേഹേ, ഏതാണ് ആദ്യം എടുക്കേണ്ടത്?'), ('A', 'A', 'ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് എടുക്കണം.'), ('V', 'wide', 'പിന്നീട് ഷോപ്സ് ആക്ട് ചെയ്യാം.')],
 'ശരിയായ ക്രമത്തിൽ\nലൈസൻസുകൾ എടുക്കുക', topics.CTAS['kl'][0], theme='tip',
 cap_ml='ലോക്കൽ ബോഡി ലൈസൻസ് എടുത്ത ശേഷമാണ് ഷോപ്സ് ആക്ട് എടുക്കേണ്ടത്. ഈ ക്രമം തെറ്റിക്കരുത്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en="Get the local body licence first, then the Shops Act. Don't mix up the order. Share this useful info.",
 cap_mg='Local body licence edutha seshamanu Shops Act edukkendathu. Ee kramam thettikkathu. Ee vivaram mattullavarilekku ethikkoo.')

desk('lck004', 'new_shop', 'A', 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ മറന്നോ?', [('W', 'wide', 'കട തുടങ്ങി ദിവസങ്ങൾ കഴിഞ്ഞു, ഷോപ്സ് ആക്ട് വേണോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. അറുപത് ദിവസത്തിനകം എടുക്കണം.'), ('W', 'close', 'സ്റ്റാഫ് ഇല്ലെങ്കിലും ഇത് എടുക്കണോ?'), ('K', 'panel:docs', 'ഫിദ സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്കും ഇത് എടുത്തു.'), ('K', 'panel:phone', 'തൊഴിൽ വകുപ്പിന്റെ ഓൺലൈൻ പോർട്ടൽ വഴി അപേക്ഷിക്കാം.'), ('W', 'think:calendar', 'എപ്പോഴാണ് ഇത് പുതുക്കേണ്ടത്?'), ('K', 'panel:tick', 'ഓരോ വർഷവും ഇത് കൃത്യമായി പുതുക്കണം.'), ('K', 'panel:shield', 'ലോക്കൽ ബോഡി ലൈസൻസ് കോപ്പിയും ഇതിനൊപ്പം വേണം.'), ('W', 'gag:papers', 'ഇത്രയധികം രേഖകൾ ആവശ്യമുണ്ടോ!'), ('K', 'wide', 'എല്ലാം ഓൺലൈൻ വഴി എളുപ്പത്തിൽ ചെയ്യാം.'), ('W', 'close', 'ഇത് വളരെ ഉപകാരപ്രദമായി.')],
 'ഷോപ്സ് ആക്ട്\nകൃത്യമായി എടുക്കൂ', topics.CTAS['kl'][0], example='ഫിദ', theme='faq', opener='notice',
 cap_ml='കേരളത്തിൽ കട തുടങ്ങുമ്പോൾ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എങ്ങനെ ചെയ്യണം എന്ന് നോക്കാം.',
 cap_en='Understand the requirements for Shops Act registration within sixty days of starting a business in Kerala.',
 cap_mg='ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനുമായി ബന്ധപ്പെട്ട് എന്തെങ്കിലും സംശയങ്ങളുണ്ടോ? കമന്റ് ചെയ്യൂ.')

