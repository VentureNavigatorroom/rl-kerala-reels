# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd063', 'new_shop', 'A', 'office', 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ\nആളുകൾ വരുത്തുന്ന\nപ്രധാന തെറ്റ്', [('A', 'wide', 'രാഹുലേ, കട തുടങ്ങി അറുപത് ദിവസം കഴിഞ്ഞിട്ടും ഷോപ്സ് ആക്ട് എടുത്തോ?'), ('V', 'V', 'നേഹ, ആളില്ലാത്ത കടയ്ക്ക് ഇതെന്തിനാണെന്ന് ചോദിക്കുന്നവരുണ്ട്.'), ('A', 'A', 'ആളുകൾ ഇല്ലെങ്കിലും കേരള ഷോപ്സ് ആക്ട് പ്രകാരം ഇത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഓൺലൈൻ പോർട്ടൽ വഴി കൃത്യസമയത്ത് തന്നെ ഇത് രജിസ്റ്റർ ചെയ്യണം.')],
 'കട തുടങ്ങുമ്പോൾ\nരേഖകൾ ശരിയാക്കൂ', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ആളുകൾ ഇല്ലാത്ത കടയ്ക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ആവശ്യമാണ്. ഓൺലൈൻ വഴി ഇത് ചെയ്യാവുന്നതാണ്. ഷോപ്പുകൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Shops Act registration is mandatory even without staff. Do it online. Comment SHOPS.',
 cap_mg='Aalillatha kadakkum Shops Act registration venam. Online vazhi cheyyuka. Comment SHOPS.')

duo('lcd065', 'no_staff_shop', 'B', 'rooftop', 'ഏത് ലൈസൻസ്\nആദ്യം എടുക്കണം?', [('A', 'wide', 'ശ്യാമേ, കട തുടങ്ങുമ്പോൾ ആദ്യം ഏത് ലൈസൻസ് ആണ് എടുക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റി ലൈസൻസ് ആദ്യം വേണം.'), ('A', 'A', 'അത് കിട്ടിയ ശേഷം അതിന്റെ കോപ്പി വെച്ചാണ് ഷോപ്സ് ആക്ട് എടുക്കേണ്ടത്.'), ('V', 'wide', 'ഈ ക്രമം തെറ്റിയാൽ നടപടികൾ വൈകും.')],
 'ശരിയായ ക്രമത്തിൽ\nരേഖകൾ ശരിയാക്കൂ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് എടുക്കുക, പിന്നെ ഷോപ്സ് ആക്ട്. ഷോപ്പുകൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Take local body licence first, then Shops Act. Comment SHOPS.',
 cap_mg='Aadyam local body licence edukka, pinne Shops Act. Comment SHOPS.')

duo('lct066', 'salaried_staff_kl', 'A', 'metro', '3 കാര്യം:\nപ്രൊഫഷണൽ ടാക്സ്\nഅറിയേണ്ടത്', [('A', 'wide', 'കിരണേ, പ്രൊഫഷണൽ ടാക്സ് ശമ്പളത്തിൽ നിന്ന് പിടിക്കുമ്പോൾ ശ്രദ്ധിക്കൂ.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ഇൻകം ടാക്സ് അല്ലെന്ന് പലർക്കും അറിയാം.'), ('A', 'A', 'തൊഴിലുടമ പിടിച്ചു നൽകുന്ന ഈ തുക ലോക്കൽ ബോഡിയാണ് ശേഖരിക്കുന്നത്.'), ('V', 'wide', 'വർഷം പരമാവധി നിശ്ചിത തുക മാത്രമേ ഇതിനായി ഈടാക്കാൻ പാടൂള്ളൂ.')],
 'ശരിയായ കണക്കുകൾ\nകൃത്യമായി പാലിക്കുക', topics.CTAS['kl'][1], theme='tip',
 cap_ml='പ്രൊഫഷണൽ ടാക്സ് വിവരങ്ങൾ അറിയാൻ കെസ്മാർട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know professional tax rules. Comment KSMART.',
 cap_mg='Professional tax vivarangal ariyaan KSMART ennu comment cheyyuka.')

duo('lcd067', 'town_business', 'A', 'gym', 'ഷോപ്സ് ആക്ട്\nപുതുക്കാൻ മറക്കല്ലേ', [('A', 'wide', 'ജസ്റ്റിനേ, കാലാവധി തീരുന്നതിന് മുമ്പ് ഷോപ്സ് ആക്ട് പുതുക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'റിയാ, എക്സ്പയറി തീയതി നോക്കാതെ പലരും അവസാന നിമിഷം വരെ കാത്തിരിക്കും.'), ('A', 'A', 'മുപ്പത് ദിവസത്തിന് മുമ്പ് ഓൺലൈൻ വഴി അപേക്ഷിച്ചാൽ എളുപ്പമാണ്.'), ('V', 'wide', 'സർക്കാർ പോർട്ടൽ ആയ എൽസിഎസിലൂടെയാണ് ഇത് പുതുക്കേണ്ടത്.')],
 'സമയബന്ധിതമായി\nലൈസൻസ് പുതുക്കൂ', topics.CTAS['kl'][0], theme='faq',
 cap_ml='കാലാവധി കഴിയുന്നതിന് മുമ്പ് ലൈസൻസ് പുതുക്കുക. ഷോപ്പുകൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Renew licence before expiry. Comment SHOPS.',
 cap_mg='Kaalavadhi kazhiyunnathinu munpu licence puthukkuka. Comment SHOPS.')

duo('lcd068', 'new_shop', 'B', 'hospital', 'കെസ്മാർട്ട് വഴി\nലൈസൻസ് എടുക്കാം', [('A', 'wide', 'ജോസഫേ, ടൗണുകളിൽ കട നടത്തുന്നവർക്ക് അറിയേണ്ട പ്രധാന സംവിധാനമാണിത്.'), ('V', 'V', 'ലക്ഷ്മീ, തദ്ദേശ സ്വയംഭരണ സ്ഥാപനങ്ങളുടെ സേവനങ്ങൾ ഓൺലൈനായി ലഭിക്കും.'), ('A', 'A', 'സ്ഥാപനത്തിന്റെ ലൈസൻസ് അപേക്ഷകൾ ഇതിലൂടെ എളുപ്പത്തിൽ നൽകാം.'), ('V', 'wide', 'കട സ്ഥിതി ചെയ്യുന്ന സ്ഥലത്തെ ലോക്കൽ ബോഡിയാണ് തിരഞ്ഞെടുക്കേണ്ടത്.')],
 'ഡിജിറ്റൽ സേവനങ്ങൾ\nപ്രയോജനപ്പെടുത്തൂ', topics.CTAS['kl'][1], theme='new',
 cap_ml='കെസ്മാർട്ട് പോർട്ടൽ വഴി ലൈസൻസുകൾ എടുക്കാം. കെസ്മാർട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Use K-SMART portal for licences. Comment KSMART.',
 cap_mg='K-SMART portal vazhi licencukal edukkam. Comment KSMART.')
