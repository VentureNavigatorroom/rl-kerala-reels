# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lct125', 'no_staff_shop', 'A', 'rooftop', '3 കാര്യം: ജീവനക്കാർ ഇല്ലാത്ത കട', [('A', 'wide', 'ശ്യാമേ, ഞാൻ മാത്രമേ ഉള്ളൂ, പിന്നെ എന്തിന് ഷോപ്സ് ആക്ട്?'), ('V', 'V', 'ആര്യേ, ആളുകൾ ഇല്ലെങ്കിലും നിയമം ബാധകമാണോ?'), ('A', 'A', 'സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈനായി ചെയ്യണം.')],
 'സ്റ്റാഫ് ഇല്ലെങ്കിലും\nരജിസ്ട്രേഷൻ വേണം', topics.CTAS['kl'][0], theme='tip',
 cap_ml='ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. ഈ പ്രധാന വിവരം ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even without staff, Shops Act registration is needed. Send this important update to a friend.',
 cap_mg='Jeevanakkar illengilum Shops Act registration edukkanam. Ee pradhana vivaram oru koottukaranu ayachu kodukku.')

duo('lcd126', 'salaried_staff_kl', 'B', 'hospital', 'പ്രൊഫഷണൽ ടാക്സ് ശമ്പളത്തിൽ നിന്ന്\nപിടിക്കുന്നത്', [('A', 'wide', 'ജോസഫേ, എല്ലാ മാസവും ശമ്പളത്തിൽ പ്രൊഫഷണൽ ടാക്സ് പിടിക്കുന്നുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ആർക്കാണ് അടയ്ക്കുന്നത്?'), ('A', 'A', 'സ്ഥാപനം ഇത് പിടിച്ച് ലോക്കൽ ബോഡിക്ക് അടയ്ക്കണം.'), ('V', 'wide', 'വർഷം പരമാവധി ഈ തുക ഇരുപത്തിയയ്യൂർ നൂറ് രൂപയാണ്.')],
 'പ്രൊഫഷണൽ ടാക്സ്\nകൃത്യമായി അടയ്ക്കുക', topics.CTAS['kl'][1], theme='faq',
 cap_ml='തൊഴിലുടമ ശമ്പളത്തിൽ നിന്ന് പിടിക്കുന്ന പ്രൊഫഷണൽ ടാക്സ് ലോക്കൽ ബോഡിക്ക് അടയ്ക്കണം. ഇത് സുഹൃത്തുക്കൾക്കായി ഷെയർ ചെയ്യൂ.',
 cap_en='Professional tax deducted from salary must be paid to the local body. Share this with friends.',
 cap_mg='Thozhiludama sambalathil ninnu pidikkunna professional tax local bodykku adaykkanam. Ithu koottukarkkayi share cheyyoo.')

duo('lcd127', 'town_business', 'B', 'metro', 'ടൗണിൽ കട തുടങ്ങുമ്പോൾ കെസ്മാർട്ട്\nഅറിയണം', [('A', 'wide', 'കിരണേ, നഗരത്തിൽ പുതിയ കട തുടങ്ങുമ്പോൾ ലൈസൻസ് എവിടെ കിട്ടും?'), ('V', 'V', 'അഞ്ജലീ, പഞ്ചായത്തിൽ അല്ലേ അപേക്ഷിക്കേണ്ടത്?'), ('A', 'A', 'ടൗണുകളിൽ ലൈസൻസിനായി കെസ്മാർട്ട് പോർട്ടൽ ആണ് ഉപയോഗിക്കുന്നത്.'), ('V', 'wide', 'ഓൺലൈനായി എളുപ്പത്തിൽ ഇതിലൂടെ അപേക്ഷിക്കാം.')],
 'കെസ്മാർട്ട് വഴി\nലൈസൻസ് എടുക്കൂ', topics.CTAS['kl'][1], theme='new',
 cap_ml='നഗരങ്ങളിൽ പുതിയ ലൈസൻസുകൾക്കായി കെസ്മാർട്ട് പോർട്ടൽ ഉപയോഗിക്കാം. ഈ വിവരം പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Use K-SMART portal for licenses in towns. Send this to a friend starting a new business.',
 cap_mg='Nagarangalil puthiya licensukalkkayi K-SMART portal upayogikkam. Ee vivaram puthiya samrambham thudangunna koottukaranu ayachu kodukku.')
