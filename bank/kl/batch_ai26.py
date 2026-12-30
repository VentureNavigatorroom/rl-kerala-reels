# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd135', 'town_business', 'A', 'library', 'നഗരത്തിലെ പുതിയ കടയ്ക്ക് കെസ്മാർട്ട്', [('A', 'wide', 'അനൂപേ, ടൗണിൽ പുതിയൊരു കട തുടങ്ങുകയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലൈസൻസിന് എവിടെയാണ് അപേക്ഷിക്കേണ്ടത്?'), ('A', 'A', 'നഗര പ്രദേശങ്ങളിൽ K-SMART പോർട്ടൽ വഴി വേണം.'), ('V', 'wide', 'ലോക്കൽ ബോഡി ലൈസൻസ് ആദ്യം തന്നെ എടുക്കണം.')],
 'ടൗണിൽ കട തുടങ്ങാൻ\nകെസ്മാർട്ട് വേണം', topics.CTAS['kl'][1], theme='faq',
 cap_ml='നഗരങ്ങളിൽ പുതിയ കട തുടങ്ങുമ്പോൾ ലൈസൻസ് എടുക്കാൻ ഏത് പോർട്ടൽ ആണ് ഉപയോഗിക്കേണ്ടത്? K-SMART വഴി ഇത് എങ്ങനെ ചെയ്യാം? KSMART എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Starting a new business in a town area in Kerala? Learn how to get your local body licence through the K-SMART portal. Comment KSMART to learn more.',
 cap_mg='nagarathil puthiya kada thudangumbol licence edukkan ethu portal aanu upayogikkendathu? K-SMART vazhi ithu engane cheyyam? KSMART ennu comment cheyyoo.')

duo('lcd138', 'town_business', 'A', 'classroom', 'എക്സ്പയറിക്ക് മുമ്പ് ഷോപ്സ് ആക്ട്\nപുതുക്കണം', [('A', 'wide', 'ആദർശേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റിന്റെ കാലാവധി കഴിഞ്ഞോ?'), ('V', 'V', 'നിമ്മീ, ഇത് പുതുക്കാൻ എപ്പോഴാണ് അപേക്ഷിക്കേണ്ടത്?'), ('A', 'A', 'കാലവധി തീരുന്നതിന് മുമ്പ് തന്നെ ഓൺലൈൻ വഴി കൊടുക്കണം.'), ('V', 'wide', 'LCAS പോർട്ടൽ വഴിയാണ് ഇത് ചെയ്യേണ്ടത്.')],
 'കാലവധി തീരും മുമ്പ്\nഷോപ്സ് ആക്ട് പുതുക്കൂ', topics.CTAS['kl'][1], theme='faq',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരുന്നതിന് മുമ്പ് എങ്ങനെ പുതുക്കാം? LCAS പോർട്ടൽ വഴി ഇത് ചെയ്യുന്നത് എങ്ങനെയെന്ന് അറിയാൻ KSMART എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How do you renew your Shops Act certificate before expiry in Kerala? Learn the simple online process. Comment KSMART to know more.',
 cap_mg='shops act certificate kalavadhi theerunnathu munpu engane puthukkam? LCAS portal vazhi ithu cheyyunnathu enganeyennu ariyan KSMART ennu comment cheyyoo.')

duo('lcd139', 'new_shop', 'A', 'metro', '60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് എടുക്കണം', [('A', 'wide', 'കിരണേ, പുതിയ കട തുടങ്ങി ദിവസങ്ങൾ കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, രജിസ്ട്രേഷൻ എപ്പോഴാണ് എടുക്കേണ്ടത്?'), ('A', 'A', 'കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഇത് ചെയ്തിരിക്കണം.'), ('V', 'wide', 'വൈകാതെ ഓൺലൈൻ വഴി അപേക്ഷിക്കുക.')],
 'അറുപത് ദിവസത്തിനകം\nഷോപ്സ് ആക്ട് എടുക്കുക', topics.CTAS['kl'][0], theme='new',
 cap_ml='പുതിയൊരു സ്ഥാപനം തുടങ്ങി എത്ര ദിവസത്തിനകം ആണ് ഷോപ്സ് ആക്ട് എടുക്കേണ്ടത്? ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Within how many days of starting a new shop should you get the Shops Act registration in Kerala? Send this reel to a friend starting a business.',
 cap_mg='puthiyoru sthapanam thudangi ethra divasathinakanam anu shops act edukkendathu? ee video ningalude suhruthinu ayachu kodukkuu.')

