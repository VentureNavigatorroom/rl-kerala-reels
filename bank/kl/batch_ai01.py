# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('lcd017', 'home_office', 'B', 'home', 'ആദ്യം പഞ്ചായത്ത് ലൈസൻസ് എടുക്കണമോ?', [('A', 'wide', 'അരുണേ, ഷോപ്സ് ആക്ടിന് അപേക്ഷിക്കാൻ എന്ത് വേണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം തദ്ദേശ സ്വയംഭരണ സ്ഥാപനത്തിന്റെ ലൈസൻസ് എടുക്കണം.'), ('A', 'A', 'ശരി, ആ കോപ്പി വെച്ചാണോ മറ്റേത് ചെയ്യുന്നത്?'), ('V', 'wide', 'അതെ, ആ ലൈസൻസ് കോപ്പി കൂടെ വെച്ചേ ഷോപ്സ് ആക്ട് ചെയ്യാവൂ.')],
 'തദ്ദേശ ലൈസൻസ് കോപ്പി\nഷോപ്സ് ആക്ടിന് വേണം.', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ആദ്യം പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റി ലൈസൻസ് എടുക്കുക. ആ കോപ്പിയാണ് ഷോപ്സ് ആക്ടിന് വേണ്ടത്.',
 cap_en='Get the local body license first. That copy is required for the Shops Act registration.',
 cap_mg='Aadyam panchayat allel municipality license edukkukha. Aa copy aanu Shops Actinu vendathu.')

duo('lcd018', 'no_staff_shop', 'B', 'library', '60 ദിവസം കഴിഞ്ഞു ഷോപ്സ് ആക്ട്?', [('A', 'wide', 'അനൂപേ, കട തുറന്നിട്ട് രണ്ടു മാസം കഴിഞ്ഞു പോയി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി ഷോപ്സ് ആക്ട് എടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'പറ്റും, വൈകിയാണെങ്കിലും എത്രയും പെട്ടെന്ന് ഓൺലൈൻ വഴി ചെയ്യുക.'), ('V', 'wide', 'ലേബർ കമ്മീഷണറേറ്റ് പോർട്ടൽ വഴിയാണ് ഇത് ചെയ്യേണ്ടത്.')],
 'വൈകിയാലും ഉടൻ ചെയ്യുക\nഓൺലൈൻ പോർട്ടൽ വഴി.', topics.CTAS['kl'][0], theme='new',
 cap_ml='കട തുടങ്ങി അറുപത് ദിവസം കഴിഞ്ഞെങ്കിലും ഉടൻ തന്നെ ഓൺലൈൻ പോർട്ടൽ വഴി ഷോപ്സ് ആക്ട് ചെയ്യുക.',
 cap_en='Even if 60 days have passed, apply for the Shops Act online immediately.',
 cap_mg='Kada thudangi arupatu divasam kazhinjalum udan thanne online portal vazhi Shops Act cheyyuka.')

duo('lct019', 'town_business', 'A', 'metro', '3 കാര്യം: ഷോപ്സ് ആക്ട് പുതുക്കൽ', [('A', 'wide', 'കിരണേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി കഴിയാറായി.'), ('V', 'V', 'അഞ്ജലീ, എപ്പോഴാണ് പുതുക്കാൻ അപേക്ഷിക്കേണ്ടത്?'), ('A', 'A', 'കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുമ്പെങ്കിലും അപേക്ഷിക്കണം.'), ('V', 'wide', 'സമയത്ത് നൽകിയാൽ സർട്ടിഫിക്കറ്റ് സ്വയം പുതുക്കപ്പെടും.')],
 'മുപ്പത് ദിവസം മുമ്പ്\nഓൺലൈൻ വഴി പുതുക്കുക.', topics.CTAS['kl'][0], theme='tip',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി കഴിയുന്നതിന് മുപ്പത് ദിവസം മുമ്പ് ഓൺലൈൻ വഴി അപേക്ഷിക്കുക.',
 cap_en='Apply to renew your Shops Act certificate online at least 30 days before expiry.',
 cap_mg='Shops Act certificate kalavadhi kazhiyunathinu muppathu divasam mumbu online vazhi abhyarthikkuka.')

duo('lcd020', 'home_office', 'B', 'beach', 'GST ഉണ്ടെങ്കിലും ഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'നിഖിലേ, എന്റെ കടയ്ക്ക് ജിഎസ്ടി രജിസ്ട്രേഷൻ ഉണ്ടല്ലോ.'), ('V', 'V', 'ദിവ്യേ, പിന്നെയും എന്തിനാണ് ഷോപ്സ് ആക്ട്?'), ('A', 'A', 'ജിഎസ്ടി നികുതിക്കായി ഉള്ളതാണ്, ഇത് തൊഴിൽ നിയമത്തിനാണ്.'), ('V', 'wide', 'രണ്ടും തികച്ചും വ്യത്യസ്തമായ കാര്യങ്ങളാണ്.')],
 'ജിഎസ്ടി വന്നതുകൊണ്ട്\nഷോപ്സ് ആക്ട് ഒഴിവാകില്ല.', topics.CTAS['kl'][0], theme='new',
 cap_ml='ജിഎസ്ടി അല്ലെങ്കിൽ എഫ്എസ്എസ്എഐ ഉണ്ടെങ്കിലും കേരളത്തിലെ ഷോപ്സ് ആക്ട് ഒഴിവാകില്ല.',
 cap_en='Having GST or FSSAI does not exempt you from the Kerala Shops Act registration.',
 cap_mg='GST allel FSSAI undengilum Keralathile Shops Act ozhivakilla.')

duo('lcd021', 'town_business', 'B', 'hospital', 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന്', [('A', 'wide', 'ജോസഫേ, നാട്ടിൽ പുതിയ ഒരു കട തുടങ്ങുകയല്ലേ.'), ('V', 'V', 'ലക്ഷ്മീ, ആദ്യത്തെ ലൈസൻസ് എവിടെ നിന്നാണ് എടുക്കേണ്ടത്?'), ('A', 'A', 'സ്ഥാപനം നിൽക്കുന്ന സ്ഥലത്തെ പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റിയിൽ.'), ('V', 'wide', 'അതിന് ശേഷം അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ടും എടുക്കണം.')],
 'പുതിയതായി കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.', topics.CTAS['kl'][1], theme='crm',
 cap_ml='പുതിയതായി കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this information to your friend who is starting a new shop.',
 cap_mg='Puthiyayi kada thudangunna koottukaranu ee vivaram ayachu kodukku.')

