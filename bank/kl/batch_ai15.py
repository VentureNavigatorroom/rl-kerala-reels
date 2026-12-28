# kl: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd074', 'new_shop', 'A', 'metro', 'കട തുടങ്ങാൻ \nലൈസൻസ് ഓർഡർ \nതെറ്റിക്കല്ലേ', [('A', 'wide', 'കിരണേ, പുതിയ കട തുടങ്ങുമ്പോൾ ഏത് ലൈസൻസ് ആണ് ആദ്യം എടുക്കേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, അത് പഞ്ചായത്ത് ലൈസൻസ് എടുത്താൽ ഉടനെ ബാക്കിയെല്ലാം തുടങ്ങാമല്ലോ.'), ('A', 'A', 'ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് എടുക്കണം, അത് വെച്ച് വേണം ഷോപ്സ് ആക്ട് എടുക്കാൻ.'), ('V', 'wide', 'ലൈസൻസ് കിട്ടിയാൽ 60 ദിവസത്തിനുള്ളിൽ ഷോപ്സ് ആക്ട് രജിസ്റ്റർ ചെയ്യണം.')],
 'ക്രമം തെറ്റിക്കാതെ \nലൈസൻസ് എടുക്കാം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='പുതിയ കട തുടങ്ങുമ്പോൾ ലൈസൻസുകൾ എടുക്കുന്നതിന് കൃത്യമായ ഒരു ക്രമമുണ്ട്. ആദ്യം പഞ്ചായത്ത് അല്ലെങ്കിൽ മുൻസിപ്പാലിറ്റി ലൈസൻസ് കരസ്ഥമാക്കുക. അതിനുശേഷം മാത്രം ലേബർ ഡിപ്പാർട്ട്മെന്റിന്റെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പൂർത്തിയാക്കാം. ഈ ക്രമം നിങ്ങൾ പാലിക്കാറുണ്ടോ?',
 cap_en='There is a specific order for obtaining licenses when starting a new shop. First, get the local body license from your panchayat or municipality. After that, complete the Shops Act registration with the Labour Department. Do you follow this sequence?',
 cap_mg='Puthiya kada thudangumbol licenses edukunnathinu krithyamaya oru kramamundu. Aadyam panchayat allethil municipality license swanthamakkuka. Athinu shesham mathram Labour Departmentinte Shops Act registration poorthiyakkam. Ee kramam ningal palikkarundo?')

duo('lcd076', 'town_business', 'A', 'library', 'എന്താണ് ഈ \nകെസ്മാർട്ട് പോർട്ടൽ?', [('A', 'wide', 'അനൂപേ, നഗരസഭകളിൽ ലൈസൻസ് എടുക്കാൻ കെസ്മാർട്ട് വഴി വേണമെന്ന് കേട്ടു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്താണ് ഈ K-SMART കൊണ്ട് ഉദ്ദേശിക്കുന്നത്?'), ('A', 'A', 'കേരളത്തിലെ നഗരസഭകളിലെ സേവനങ്ങൾ ഓൺലൈനായി നൽകുന്ന പോർട്ടലാണിത്.'), ('V', 'wide', 'ട്രേഡ് ലൈസൻസിനും കെട്ടിട നികുതിക്കും എല്ലാം ഇനി ഇത് മതി.')],
 'നഗരസഭകളിലെ സേവനങ്ങൾക്ക് \nഇനി കെസ്മാർട്ട്', topics.CTAS['kl'][1], theme='new',
 cap_ml='നഗരസഭകളിലും കോർപ്പറേഷനുകളിലും ബിസിനസ് ചെയ്യുന്നവർക്ക് ലൈസൻസ് നടപടികൾ ഇപ്പോൾ K-SMART വഴി എളുപ്പമാണ്. മുനിസിപ്പാലിറ്റി സേവനങ്ങൾ ഡിജിറ്റലാക്കുന്ന സംവിധാനമാണിത്. നിങ്ങളുടെ കട നഗരത്തിലാണോ?',
 cap_en='For those doing business in municipalities and corporations, license procedures are now easy through K-SMART. This system digitizes municipality services. Is your shop located in a town?',
 cap_mg='Nagarasabhakalilum corporationsilum business cheyyunnavarkku license nadapadikal ippol K-SMART vazhi eluppamanu. Municipality sevannangal digitalakkunna samvidhanamannithu. Ningalude kada nagarathilano?')

duo('lcd080', 'town_business', 'B', 'classroom', 'എന്താണ് ഈ \nLCAS പോർട്ടൽ?', [('A', 'wide', 'ആദർശേ, ഷോപ്സ് ആക്ട് എടുക്കാൻ ഏത് വെബ്സൈറ്റ് ആണ് ഉപയോഗിക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ലേബർ ഡിപ്പാർട്ട്മെന്റിന്റെ സൈറ്റ് തന്നെയാണോ?'), ('A', 'A', 'അതെ, ലേബർ കമ്മീഷണറേറ്റിന്റെ LCAS പോർട്ടൽ വഴിയാണ് അപേക്ഷിക്കേണ്ടത്.'), ('V', 'wide', 'രജിസ്ട്രേഷനും പുതുക്കലും എല്ലാം ഇപ്പോൾ ഓൺലൈനായി ഇതിൽ ചെയ്യാം.')],
 'ലേബർ രജിസ്ട്രേഷന് \nഇനി LCAS പോർട്ടൽ', topics.CTAS['kl'][0], theme='new',
 cap_ml='കേരളത്തിലെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നടപടികൾ ലളിതമാക്കുന്ന പോർട്ടലാണ് LCAS. ലേബർ ഡിപ്പാർട്ട്മെന്റിന്റെ എല്ലാ പ്രധാന സേവനങ്ങളും ഇതിലൂടെ ലഭ്യമാണ്. നിങ്ങൾ ഇത് ഉപയോഗിച്ചിട്ടുണ്ടോ?',
 cap_en='LCAS is the portal that simplifies Shops Act registration procedures in Kerala. All major services of the Labour Department are available through this. Have you used this?',
 cap_mg='Keralathile Shops Act registration nadapadikal lalithamakkunna portalannu LCAS. Labour Departmentinte ella pradhana sevannangalum ithiloode labhyamanu. Ningal ithu upayogichittundo?')
