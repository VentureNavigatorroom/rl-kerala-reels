# kl: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd086', 'new_shop', 'B', 'office', 'പഞ്ചായത്ത് ലൈസൻസ് കിട്ടി. ഷോപ്സ്\nആക്ട് രജിസ്ട്രേഷൻ വേണമെന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പഞ്ചായത്ത് ലൈസൻസ് കിട്ടി, ഇനി ഷോപ്സ് ആക്ട് വേണോ?'), ('V', 'V', 'നേഹ, കടയിൽ എത്ര തൊഴിലാളികൾ ഉണ്ടെടാ?'), ('A', 'A', 'ഒരാളുമില്ല, ഞാൻ ഒറ്റയ്ക്കാണ് നടത്തുന്നതു്.'), ('V', 'wide', 'ആളില്ലെങ്കിലും 60 ദിവസത്തിനകം രജിസ്റ്റർ ചെയ്യണം.')],
 'തൊഴിലാളികൾ ഇല്ലെങ്കിലും\nഷോപ്സ് ആക്ട് നിർബന്ധമാണ്', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കടയിൽ തൊഴിലാളികൾ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. കട തുടങ്ങി 60 ദിവസത്തിനകം ഓൺലൈനായി അപേക്ഷിക്കണം. നിങ്ങളുടെ കടയുടെ ലൈസൻസ് ശരിയാണോ?',
 cap_en='Even if you have no employees, Shops Act registration is mandatory in Kerala. Apply online within 60 days of starting. Is your shop legal?',
 cap_mg='Kadayil thozhilalikal illengilum Shops Act registration edukanam. Kada thudangi 60 divasathinakam online aayi apekshikanam. Ningalude kadayude license shariyano?')

duo('lcd087', 'town_business', 'A', 'metro', 'മുനിസിപ്പാലിറ്റിയിലെ പുതിയ കടയ്ക്ക്\nകെസ്മാർട്ട് വഴി ലൈസൻസ് എടുക്കാമോ?', [('A', 'wide', 'കിരണേ, മുനിസിപ്പാലിറ്റിയിലെ കടയ്ക്ക് കെസ്മാർട്ട് വഴി ലൈസൻസ് എടുക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, കട തുടങ്ങിയത് എന്നാണെടാ?'), ('A', 'A', 'കഴിഞ്ഞ ആഴ്ചയാണ് ബിസിനസ്സ് തുടങ്ങിയത്.'), ('V', 'wide', 'കെസ്മാർട്ട് വഴി ലൈസൻസ് എടുത്ത ശേഷം ഷോപ്സ് ആക്ട് അപ്ലൈ ചെയ്യൂ.')],
 'തദ്ദേശ ലൈസൻസിന് ശേഷം\nഷോപ്സ് ആക്ട് എടുക്കുക', topics.CTAS['kl'][1], theme='new',
 cap_ml='നഗരസഭാ പരിധിയിലെ ലൈസൻസുകൾക്ക് കെസ്മാർട്ട് പോർട്ടൽ ഉപയോഗിക്കാം. ലൈസൻസ് കിട്ടിയ ശേഷം വേണം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് അപേക്ഷിക്കാൻ. ഈ ക്രമം നിങ്ങൾ പാലിച്ചോ?',
 cap_en='Use the K-SMART portal for municipal business licences in Kerala. Obtain the local licence before applying for Shops Act. Did you follow this order?',
 cap_mg='Nagarasabha paridhiyile licencukalkku K-SMART portal upayogikkam. Licence kittiya shesham venam Shops Act registrationu apekshikkan. Ee kramam ningal palicho?')

duo('lcd089', 'no_staff_shop', 'B', 'beach', 'GST ഉണ്ടെങ്കിൽ\nഷോപ്സ് ആക്ട് ഒഴിവാക്കാമോ?', [('A', 'wide', 'നിഖിലേ, GST ഉള്ളതുകൊണ്ട് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണ്ടല്ലേ?'), ('V', 'V', 'ദിവ്യേ, ആരു പറഞ്ഞു, GST എടുത്താൽ ഇത് ഒഴിവാകില്ല!'), ('A', 'A', 'രണ്ടും രണ്ടാണോ അളിയാ?'), ('V', 'wide', 'അതെ, തദ്ദേശ ലൈസൻസും ഷോപ്സ് ആക്ടും വേറെതന്നെ വേണം.')],
 'GST ഉണ്ടെങ്കിലും\nഷോപ്സ് ആക്ട് നിർബന്ധമാണ്', topics.CTAS['kl'][0], theme='faq',
 cap_ml='GST അല്ലെങ്കിൽ FSSAI ഉള്ളതുകൊണ്ട് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ഒഴിവാകില്ല. തദ്ദേശ സ്വയംഭരണ സ്ഥാപനത്തിന്റെ ലൈസൻസും ഷോപ്സ് ആക്ടും നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ SHOPS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='GST or FSSAI registration does not replace the Shops Act certificate or local body licence. Comment SHOPS to know more.',
 cap_mg='GST allenkil FSSAI ullathukondu Shops Act registration ozhivakilla. Thaddhesha swayambharana sthapanathinte licencum Shops Actum nirbandhamanu. Kooduthal ariyan SHOPS ennu comment cheyyu.')

duo('lcd090', 'home_office', 'B', 'rooftop', 'ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ്\nഎപ്പോഴാണ് പുതുക്കേണ്ടത്?', [('A', 'wide', 'ശ്യാമേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് എപ്പോഴാണ് പുതുക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, നിന്റെ സർട്ടിഫിക്കറ്റിലെ എക്സ്പയറി തീയതി നോക്കിയോ?'), ('A', 'A', 'ഇല്ല, എക്സ്പയറിക്ക് എത്ര ദിവസം മുമ്പ് അപ്ലൈ ചെയ്യണം?'), ('V', 'wide', 'തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും LCAS വഴി അപേക്ഷിക്കണം.')],
 'എക്സ്പയറിക്ക് 30 ദിവസം മുമ്പ്\nLCAS വഴി പുതുക്കുക', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ഷോപ്സ് ആക്ട് പുതുക്കാൻ സർട്ടിഫിക്കറ്റ് തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും LCAS പോർട്ടൽ വഴി അപേക്ഷിക്കണം. നിങ്ങളുടെ സർട്ടിഫിക്കറ്റിലെ തീയതി ചെക്ക് ചെയ്തോ? ഈ പോസ്റ്റ് നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Apply for Shops Act renewal via LCAS at least 30 days before the expiry date on your certificate. Share this with your business friends.',
 cap_mg='Shops Act puthukkan certificate theerunnathinu 30 divasam mumbenkilum LCAS portal vazhi apekshikanam. Ningalude certificatila theeyathi check cheytho? Ee post ningalude business koottukaranu ayachukodukkoo.')
