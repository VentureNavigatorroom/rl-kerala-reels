# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd121', 'new_shop', 'A', 'office', 'ജിഎസ്ടി ഉണ്ടെങ്കിലും ലോക്കൽ ബോഡി\nലൈസൻസ് വേണം', [('A', 'wide', 'രാഹുലേ, ജിഎസ്ടി എടുത്തതുകൊണ്ട് പഞ്ചായത്ത് ലൈസൻസ് ഒഴിവാകില്ല.'), ('V', 'V', 'നേഹ, അപ്പോൾ ജിഎസ്ടി എന്തിനാണ് പിന്നെ?'), ('A', 'A', 'അത് ടാക്സിന് മാത്രമാണ്, കട നടത്താൻ ലൈസൻസ് വേണം.'), ('V', 'wide', 'രണ്ടും രെജിസ്ട്രേഷൻ ആണ്, മാറ്റി വെക്കരുത്.')],
 'രണ്ട് രേഖയും വേണം\nകട സുരക്ഷിതമാക്കാം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ജിഎസ്ടി എടുത്തതുകൊണ്ട് ലോക്കൽ ബോഡി ലൈസൻസ് ഒഴിവാകില്ല. കട നടത്താൻ രണ്ടും നിർബന്ധമാണ്. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST does not replace local body licence. Both are mandatory to run a shop. Send this to a friend starting a new shop.',
 cap_mg='GST eduthathukondu local body licence ozhivakilla. Kada nadathan randum nirbandamanu. Puthiya kada thudangunna suhruthin ithu ayachu kodukkoo.')

duo('lcd122', 'town_business', 'B', 'library', 'ടൗണിൽ പുതിയ കട തുടങ്ങുമ്പോൾ\nകെസ്മാർട്ട് നോക്കണം', [('A', 'wide', 'അനൂപേ, നഗരങ്ങളിൽ ലൈസൻസിനായി എവിടെയാണ് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, പഞ്ചായത്ത് ഓഫീസിൽ അല്ലേ?'), ('A', 'A', 'ടൗണുകളിൽ ഇപ്പോൾ K-SMART പോർട്ടൽ വഴി ആണ്.'), ('V', 'wide', 'കൃത്യമായ പോർട്ടൽ വഴി തന്നെ അപേക്ഷിക്കുക.')],
 'കെസ്മാർട്ട് വഴി ചെയ്യാം\nഎളുപ്പത്തിൽ ലൈസൻസ് നേടാം', topics.CTAS['kl'][1], theme='new',
 cap_ml='നഗരങ്ങളിൽ പുതിയ കട തുടങ്ങുമ്പോൾ K-SMART വഴി ആണ് ലൈസൻസ് എടുക്കേണ്ടത്. ടൗണിൽ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='In towns, licences are obtained through K-SMART. Send this to a friend doing business in a town.',
 cap_mg='Nagarangalil puthiya kada thudangumbol K-SMART vazhi aanu licence edukendathu. Townil business cheyyunna suhruthin ithu ayachu kodukkoo.')

duo('lcd123', 'no_staff_shop', 'A', 'hospital', 'ആളുകൾ ഇല്ലാത്ത കടയ്ക്കും ഷോപ്സ്\nആക്ട് വേണം', [('A', 'wide', 'ജോസഫേ, ഞാൻ മാത്രമാണ് കടയിൽ ഉള്ളത്, പിന്നെന്തിനാണ്?'), ('V', 'V', 'ലക്ഷ്മീ, ആളുകൾ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് നിർബന്ധമാണ്.'), ('A', 'A', 'എത്ര ദിവസത്തിനകം എടുക്കണം?'), ('V', 'wide', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം ചെയ്യണം.')],
 'സ്റ്റാഫ് ഇല്ലെങ്കിലും\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ഒരാൾ പോലും ജോലിക്ക് ഇല്ലാത്ത കടയ്ക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. കട നടത്തുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Shops Act registration is mandatory even for a shop with no staff. Send this to your friend running a shop.',
 cap_mg='Oraal polum jolikku illatha kadayum Shops Act registration nirbandamanu. Kada nadathunna suhruthin ithu ayachu kodukkoo.')

duo('lct124', 'salaried_staff_kl', 'A', 'metro', '3 കാര്യം: പ്രൊഫഷണൽ ടാക്സ് നിയമങ്ങൾ\nഅറിയാമോ', [('A', 'wide', 'കിരണേ, ശമ്പളത്തിൽ നിന്നും പ്രൊഫഷണൽ ടാക്സ് പിടിക്കാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, അത് തൊഴിലുടമയാണ് അടക്കേണ്ടത് അല്ലേ?'), ('A', 'A', 'തൊഴിലുടമ പിടിച്ചു ലോക്കൽ ബോഡിക്ക് നൽകണം.'), ('V', 'wide', 'പരമാവധി തുക വർഷം രണ്ടായിരത്തി അഞ്ഞൂറ് ആണ്.')],
 'പ്രൊഫഷണൽ ടാക്സ്\nകൃത്യമായി അടയ്ക്കുക', topics.CTAS['kl'][0], theme='tip',
 cap_ml='പ്രൊഫഷണൽ ടാക്സ് തൊഴിലുടമ ശമ്പളത്തിൽ നിന്ന് പിടിച്ച് ലോക്കൽ ബോഡിക്ക് നൽകണം. ജോലിക്കാർ ഉള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Professional tax must be deducted by the employer and paid to the local body. Send this to a friend with staff.',
 cap_mg='Professional tax thozhiludama sambalathil ninnu pidichu local bodykku nalkanam. Jolikaar ulla suhruthin ithu ayachu kodukkoo.')
