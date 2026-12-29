# kl: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd116', 'new_shop', 'A', 'metro', 'കടയുടെ രേഖകൾ:\nGST മാത്രം മതിയോ?', [('A', 'wide', 'കിരണേ, ജിഎസ്ടി എടുത്തല്ലോ, ഇനി കടയ്ക്ക് വേറെ ലൈസൻസ് ഒന്നും വേണ്ടല്ലോ അല്ലേ?'), ('V', 'V', 'അഞ്ജലീ, അത് മാത്രം പോരാ, കേരള ഷോപ്സ് ആൻഡ് കൊമേഴ്സ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് പ്രകാരം രജിസ്റ്റർ ചെയ്യണം.'), ('A', 'A', 'ജീവനക്കാർ ആരും ഇല്ലാത്ത ചെറിയ കടയാണെങ്കിലും ഇത് നിർബന്ധമാണോ?'), ('V', 'wide', 'അതെ, ആളില്ലെങ്കിലും ഓൺലൈനായി രജിസ്റ്റർ ചെയ്യണം. തദ്ദേശ സ്വയംഭരണ ലൈസൻസും കൂടെ വേണം.')],
 'ജിഎസ്ടി മാത്രം പോരാ\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ജിഎസ്ടി രജിസ്ട്രേഷൻ ഉണ്ടെന്ന് കരുതി കടയുടെ ലൈസൻസ് നടപടികൾ പൂർത്തിയായി എന്ന് കരുതരുത്. കേരളത്തിലെ എല്ലാ വ്യാപാര സ്ഥാപനങ്ങളും ഷോപ്സ് ആക്ട് പ്രകാരം രജിസ്റ്റർ ചെയ്യേണ്ടതുണ്ട്. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ വീഡിയോ ചെയ്യും.',
 cap_en='GST registration alone is not enough for a business in Kerala. Every shop must register under the Kerala Shops and Commercial Establishments Act. What questions do you have about this? Comment below and we will answer.',
 cap_mg='GST registration mathram pora. Keralathile ella shopukalum Shops Act prakaram register cheyyanam. Ningalkku enthu samshayam aanu? Comment cheyyu.')

duo('lcd117', 'town_business', 'B', 'office', 'നഗരത്തിൽ പുതിയ ഷോപ്പ്?\nK-SMART ലൈസൻസ് അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, നഗരസഭ പരിധിയിൽ പുതിയ ഷോപ്പ് തുടങ്ങാൻ പഴയ പോലെ ഓടി നടക്കണോ?'), ('V', 'V', 'നേഹ, ഇപ്പോൾ അതിന്റെ ആവശ്യമില്ല, കെസ്മാർട്ട് പോർട്ടൽ വഴി ഓൺലൈനായി ലൈസൻസ് എടുക്കാം.'), ('A', 'A', 'പിന്നെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ഇതിന് ശേഷമാണോ ചെയ്യേണ്ടത്?'), ('V', 'wide', 'അതെ, ഈ ലൈസൻസ് കിട്ടി കഴിഞ്ഞാൽ ഉടനെ ലേബർ പോർട്ടൽ വഴി അതും അപേക്ഷിക്കണം.')],
 'നഗരത്തിലെ ലൈസൻസ്\nഇനി കെസ്മാർട്ട് വഴി', topics.CTAS['kl'][1], theme='new',
 cap_ml='മുനിസിപ്പാലിറ്റി അല്ലെങ്കിൽ കോർപ്പറേഷൻ പരിധിയിൽ ബിസിനസ് തുടങ്ങുന്നവർ കെസ്മാർട്ട് വഴിയാണ് ലൈസൻസ് എടുക്കേണ്ടത്. ഇതിന് ശേഷം ലേബർ ഡിപ്പാർട്ട്മെന്റ് രജിസ്ട്രേഷനും മറക്കരുത്. കൂടുതൽ അറിയാൻ KSMART എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Businesses starting in municipalities or corporations must use K-SMART for their local body licence. Don't forget the Labour department registration afterwards. Comment KSMART to learn more.",
 cap_mg='Municipality athava corporation paridhiyil business thudangunnavar K-SMART vazhi aanu licence edukendath. Kooduthal ariyan KSMART ennu comment cheyyu.')

duo('lcd120', 'town_business', 'B', 'library', 'ഷോപ്സ് ആക്ട് പുതുക്കാൻ\nLCAS പോർട്ടൽ മതി!', [('A', 'wide', 'അനൂപേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരാറായി, ഇനി എവിടെ പോകണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്ങും പോകണ്ട, ലേബർ കമ്മീഷണറേറ്റ് ഓട്ടോമേഷൻ സിസ്റ്റം അഥവാ LCAS വഴി പുതുക്കാം.'), ('A', 'A', 'കാലാവധി കഴിയുന്നതിന് എത്ര ദിവസം മുമ്പ് അപേക്ഷിക്കണം?'), ('V', 'wide', 'മുപ്പത് ദിവസം മുമ്പെങ്കിലും അപേക്ഷിച്ചാൽ ഓട്ടോമാറ്റിക്കായി പുതുക്കി കിട്ടും.')],
 'മുപ്പത് ദിവസം മുമ്പ്\nഓൺലൈനായി പുതുക്കാം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് പുതുക്കാൻ ലേബർ ഡിപ്പാർട്ട്മെന്റിന്റെ LCAS പോർട്ടൽ ഉപയോഗിക്കാം. കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുമ്പ് അപേക്ഷിക്കാൻ ശ്രദ്ധിക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Use the LCAS portal to renew your Shops Act certificate. Apply at least 30 days before expiry for automatic renewal. Ask your questions in the comments.',
 cap_mg='Shops Act renew cheyyan LCAS portal upayogikkam. Expire aakunnathinu 30 divasam munbe apekshikkuka. Samshyangal comment cheyyu.')
