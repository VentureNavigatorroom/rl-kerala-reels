# kl: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd110', 'no_staff_shop', 'A', 'metro', 'ഒരാൾ പോലും ജോലിക്ക്\nഇല്ലാത്ത കടയ്ക്ക്\nഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'കിരണേ, കടയിൽ ഞാൻ ഒറ്റയ്ക്കാണ്, എന്തിനാണ് ഈ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കുന്നത്?'), ('V', 'V', 'അഞ്ജലീ, ജോലിക്കാർ ഇല്ലെങ്കിലും കേരളത്തിൽ ഈ നിയമം ബാധകമാണോ?'), ('A', 'A', 'അതെ, ഒരാൾ പോലും ജോലിക്ക് ഇല്ലെങ്കിലും എല്ലാ കടകളും ഇത് ഓൺലൈനായി എടുക്കണം.'), ('V', 'wide', 'കട തുടങ്ങി അറുപത് ദിവസത്തിനുള്ളിൽ ഇത് ചെയ്തിരിക്കണം.')],
 'ജോലിക്കാർ ഇല്ലെങ്കിലും\nരജിസ്ട്രേഷൻ നിർബന്ധം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='കടയിൽ നിങ്ങൾ ഒറ്റയ്ക്കാണ് ജോലി ചെയ്യുന്നതെങ്കിലും കേരള ഷോപ്സ് ആൻഡ് കൊമേഴ്സ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് പ്രകാരം രജിസ്ട്രേഷൻ എടുക്കണം. ഇത് ഓൺലൈനായി ലളിതമായി ചെയ്യാവുന്നതാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Even if you are the only person working in your shop, registration under the Kerala Shops and Commercial Establishments Act is mandatory. This can be done online within 60 days of starting. What doubts do you have about this? Comment below and we will make a reel for good questions.',
 cap_mg='Kadayil ningal ottaykkannu joli cheyyunnathengilum Kerala Shops and Commercial Establishments Act prakaram registration edukkanam. Ithu online aayi cheyyam. Ningalkku ithil enthu samshayam aanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('lcd111', 'town_business', 'B', 'office', 'ടൗണിൽ പുതിയ കട?\nഎന്താണ് ഈ\nK-SMART?', [('A', 'wide', 'രാഹുലേ, മുനിസിപ്പാലിറ്റിയിൽ ലൈസൻസ് എടുക്കാൻ പോയപ്പോൾ എല്ലാവരും K-SMART എന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹ, അതെന്താണ് സംഭവം, പഴയതുപോലെ നേരിട്ട് പോയി അപേക്ഷിക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇപ്പോൾ നഗരസഭകളിലെ ലൈസൻസ് സേവനങ്ങൾ K-SMART പോർട്ടൽ വഴി ഓൺലൈനായാണ് ചെയ്യുന്നത്.'), ('V', 'wide', 'കടയുടെ ലൈസൻസ് എടുക്കാനും പുതുക്കാനും ഇനി ഈ സിസ്റ്റം ഉപയോഗിക്കാം.')],
 'നഗരസഭകളിലെ ലൈസൻസ്\nഇനി ഓൺലൈൻ', topics.CTAS['kl'][1], theme='new',
 cap_ml='കേരളത്തിലെ നഗരസഭകളിൽ ബിസിനസ് ലൈസൻസ് സേവനങ്ങൾ ഇപ്പോൾ K-SMART പോർട്ടൽ വഴിയാണ് നടക്കുന്നത്. ഇത് അപേക്ഷാ നടപടികൾ കൂടുതൽ വേഗത്തിലാക്കുന്നു. പുതിയ കട തുടങ്ങുന്നവർക്ക് ഇത് ഉപകാരപ്പെടും. കൂടുതൽ അറിയാൻ KSMART എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Business licence services in Kerala municipalities are now handled through the K-SMART portal. This makes the application process much faster. Useful for those starting new shops. Comment KSMART to know more.',
 cap_mg='Keralathile nagarasabhakalil business licence sevannangal ippol K-SMART portal vazhiyannu nadakkunnathu. Puthiya kada thudangunnavarkku ithu upakarappedum. Kooduthal ariyan KSMART ennu comment cheyyu.')

duo('lcd115', 'town_business', 'A', 'rooftop', 'ഷോപ്സ് ആക്ട്\nപുതുക്കാൻ മറന്നാൽ\nപണി കിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരാറായി, എപ്പോഴാണ് പുതുക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുമ്പെങ്കിലും ഓൺലൈനായി അപേക്ഷിക്കണം.'), ('A', 'A', 'LCAS പോർട്ടൽ വഴി കൃത്യസമയത്ത് അപേക്ഷിച്ചാൽ ഓട്ടോമാറ്റിക്കായി പുതുക്കി കിട്ടും.'), ('V', 'wide', 'സർട്ടിഫിക്കറ്റിലെ തീയതി നോക്കി നേരത്തെ തന്നെ അപേക്ഷ നൽകാൻ ശ്രദ്ധിക്കുക.')],
 '30 ദിവസം മുമ്പ്\nപുതുക്കാൻ അപേക്ഷിക്കാം', topics.CTAS['kl'][0], theme='new',
 cap_ml='ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ കൃത്യസമയത്ത് പുതുക്കേണ്ടത് അത്യാവശ്യമാണ്. കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുമ്പെങ്കിലും LCAS പോർട്ടൽ വഴി അപേക്ഷിക്കുക. ഗൾഫിലുള്ള നിങ്ങളുടെ സഹോദരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='It is essential to renew your Shops Act registration on time. Apply through the LCAS portal at least 30 days before expiry. Send this to your brother in the Gulf.',
 cap_mg='Shops Act registration krithyamayittu puthukkendathu athyavashyamannu. Kalavadhi theerunnathinu muppathu divasam mumbengilum LCAS portal vazhi apekshikkuka. Gulfillulla ningalude sahodaranu ithu ayachu kodukkoo.')

desk('lck003', 'town_business', 'A', 'നഗരത്തിൽ പുതിയ ഷോപ്പ് തുടങ്ങുകയാണോ?\nകെസ്മാർട്ട് ലൈസൻസ് വേണം!', [('W', 'wide', 'സത്യം പറ, നഗരത്തിൽ പുതിയ കട തുടങ്ങാൻ കെസ്മാർട്ട് ലൈസൻസ് നിർബന്ധമാണോ?'), ('K', 'react:mouth', 'അതെ, നഗരസഭകളിൽ കട തുടങ്ങാൻ കെസ്മാർട്ട് പോർട്ടൽ വഴി ലൈസൻസ് എടുക്കണം.'), ('W', 'close', 'ഈ ഓൺലൈൻ സിസ്റ്റം വഴി എളുപ്പത്തിൽ പെർമിറ്റ് കിട്ടുമോ?'), ('K', 'panel:laptop', 'ഷമീർ ചെയ്തത് പോലെ കെസ്മാർട്ട് വഴി നഗരസഭയുടെ ലൈസൻസ് എടുക്കാം.'), ('K', 'panel:certificate', 'ആ ലൈസൻസ് കിട്ടിയ ശേഷം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പൂർത്തിയാക്കണം.'), ('W', 'think:search', 'എല്ലാ മുനിസിപ്പാലിറ്റികളിലും ഈ പോർട്ടൽ തന്നെയാണോ ഉപയോഗിക്കുന്നത്?'), ('K', 'panel:phone', 'അതെ, കേരളത്തിലെ കോർപ്പറേഷനുകളിലും മുനിസിപ്പാലിറ്റികളിലും ഇത് ബാധകമാണ്.'), ('W', 'gag:shake', 'ഓഫീസുകൾ കയറി ഇറങ്ങേണ്ടി വരുമെന്ന് കരുതി പേടിച്ചിരിക്കുകയായിരുന്നു!'), ('K', 'react:laugh', 'ഇപ്പോൾ ലൈസൻസ് നടപടികൾ വളരെ എളുപ്പമായി മാറി.')],
 'നഗരസഭയിലെ ബിസിനസ് ലൈസൻസ്\nകെസ്മാർട്ട് വഴി നേടൂ', topics.CTAS['kl'][1], example='ഷമീർ', theme='faq', opener='shop',
 cap_ml='കേരളത്തിലെ മുനിസിപ്പാലിറ്റികളിലും കോർപ്പറേഷനുകളിലും ബിസിനസ് ലൈസൻസ് എടുക്കുന്ന നടപടികൾ ഇപ്പോൾ കെസ്മാർട്ട് പോർട്ടൽ വഴി ഓൺലൈനായി ചെയ്യാം. നിങ്ങളുടെ നഗരസഭയിൽ ഇത് തുടങ്ങിയോ?',
 cap_en="Business licensing in Kerala's municipalities and corporations is now handled through the K-SMART portal. Have you tried using it for your business?",
 cap_mg='നഗരസഭകളിൽ കട തുടങ്ങാൻ ലൈസൻസ് എടുക്കുന്നതിനെ കുറിച്ച് അറിയണോ? KSMART എന്ന് കമന്റ് ചെയ്യൂ')

