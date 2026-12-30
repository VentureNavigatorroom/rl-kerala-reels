# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd147', 'new_shop', 'B', 'office', 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ഇല്ലാതെ കട\nനടത്താമോ?', [('A', 'wide', 'രാഹുലേ, ആളുകൾ ഇല്ലാത്ത കടയ്ക്കും ഷോപ്സ് ആക്ട് വേണോ?'), ('V', 'V', 'നേഹ, ജോലിക്കാർ ഇല്ലെങ്കിലും ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈനായി എടുക്കണം.'), ('V', 'wide', 'ലോക്കൽ ബോഡി ലൈസൻസ് കോപ്പിയും ഇതിന് വേണം.')],
 'കട തുടങ്ങി അറുപത് ദിവസം\nഓർമ്മയിൽ വെക്കുക.', topics.CTAS['kl'][0], theme='faq',
 cap_ml='സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. അറുപത് ദിവസത്തിനകം ഓൺലൈനായി ചെയ്യൂ.',
 cap_en='Shops Act registration is mandatory even without staff. Apply online within sixty days.',
 cap_mg='Staff illengilum shops act registration edukkanam. Sixty daysnu akam online ayi cheyyoo.')

duo('lcd148', 'town_business', 'A', 'library', 'GST ഉണ്ടെങ്കിൽ പിന്നെയും ലൈസൻസുകൾ\nവേണോ?', [('A', 'wide', 'അനൂപേ, ജിഎസ്ടി എടുത്ത സ്ഥിതിക്ക് വേറെ ലൈസൻസ് വേണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് കൊണ്ട് പഞ്ചായത്ത് ലൈസൻസ് ഒഴിവാകുമോ?'), ('A', 'A', 'ഇല്ല, ജിഎസ്ടി വേറെയാണ്, ലോക്കൽ ബോഡി ലൈസൻസ് വേറെയാണ്.'), ('V', 'wide', 'രണ്ടും പ്രത്യേകം തന്നെ എടുത്തു വെക്കണം.')],
 'ജിഎസ്ടി മാത്രം പോരാ\nമറ്റ് ലൈസൻസുകൾ വേണം.', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ജിഎസ്ടി എടുത്തതുകൊണ്ട് ലോക്കൽ ബോഡി ലൈസൻസ് ഒഴിവാകില്ല. രണ്ടും വേണം.',
 cap_en='GST does not replace local body licences. You need both.',
 cap_mg='GST eduthathukondu local body licence ozhivakilla. Randum venam.')

duo('lct149', 'home_office', 'A', 'rooftop', '3 കാര്യം: കട തുടങ്ങുമ്പോൾ ലൈസൻസ്\nക്രമം', [('A', 'wide', 'ശ്യാമേ, ആദ്യം ഏത് ലൈസൻസ് ആണ് എടുക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, പഞ്ചായത്ത് ലൈസൻസ് ആദ്യം എടുക്കണോ?'), ('A', 'A', 'ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ്, പിന്നെ ഷോപ്സ് ആക്ട്.'), ('V', 'wide', 'ഷോപ്സ് ആക്ടിന് ആദ്യ ലൈസൻസിന്റെ കോപ്പി വേണം.')],
 'ശരിയായ ക്രമത്തിൽ ചെയ്താൽ\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം.', topics.CTAS['kl'][0], theme='tip',
 cap_ml='ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് എടുക്കുക, പിന്നീട് അതിന്റെ കോപ്പിയുമായി ഷോപ്സ് ആക്ട് ചെയ്യുക.',
 cap_en='Get the local body licence first, then apply for the Shops Act using its copy.',
 cap_mg='First local body licence edukkuka, pinnadu athinte copyyumayi shops act cheyyuka.')

duo('lcd150', 'no_staff_shop', 'B', 'metro', 'ഷോപ്സ് ആക്ട് പുതുക്കാൻ എവിടെയാണ്\nഅപേക്ഷിക്കേണ്ടത്?', [('A', 'wide', 'കിരണേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരാറായോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് എന്ത് പോർട്ടൽ വഴിയാണ് പുതുക്കേണ്ടത്?'), ('A', 'A', 'എൽസിഎഎസ് പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കാം.'), ('V', 'wide', 'കാലവധി തീരുന്നതിന് മുമ്പ് തന്നെ അപേക്ഷിക്കൂ.')],
 'കൃത്യസമയത്ത് പുതുക്കിയാൽ\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം.', topics.CTAS['kl'][1], theme='new',
 cap_ml='എൽസിഎഎസ് പോർട്ടൽ വഴി ഓൺലൈനായി ഷോപ്സ് ആക്ട് പുതുക്കാം. കൃത്യസമയത്ത് അപേക്ഷിക്കൂ.',
 cap_en='Renew your Shops Act online through the LCAS portal before expiry.',
 cap_mg='LCAS portal vazhi online ayi shops act puthukkam. Kruthyasamyathu abeshikkoo.')

duo('lcd151', 'town_business', 'A', 'gym', 'ടൗണിലെ പുതിയ കടയ്ക്ക് എന്ത് ലൈസൻസ്\nവേണം?', [('A', 'wide', 'ജസ്റ്റിനേ, നഗരത്തിൽ പുതിയൊരു കട തുടങ്ങുകയാണോ?'), ('V', 'V', 'റിയാ, അതിന് ഏത് സംവിധാനമാണ് ഉപയോഗിക്കേണ്ടത്?'), ('A', 'A', 'കെസ്മാർട്ട് വഴി ഇതിനുള്ള ലൈസൻസ് എടുക്കാം.'), ('V', 'wide', 'നഗരസഭാ പരിധിയിലെ കടകൾക്ക് ഇത് ബാധകമാണ്.')],
 'നഗരത്തിലെ കടകൾക്കായി\nകെസ്മാർട്ട് ഉപയോഗിക്കൂ.', topics.CTAS['kl'][1], theme='crm',
 cap_ml='നഗരങ്ങളിലെ പുതിയ കടകൾക്ക് കെസ്മാർട്ട് വഴി ലൈസൻസ് എടുക്കാം.',
 cap_en='Get your licence for town shops through K-SMART.',
 cap_mg='Nagarangalile puthiya kadakkalukku K-SMART vazhi licence edukkuka.')
