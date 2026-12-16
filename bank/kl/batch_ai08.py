# kl: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd046', 'new_shop', 'B', 'office', 'ഏത് ലൈസൻസ് ആണ് ആദ്യം എടുക്കേണ്ടത്?', [('A', 'wide', 'രാഹുലേ, പഞ്ചായത്ത് ലൈസൻസും ഷോപ്സ് ആക്ടും ഏതാണ് ആദ്യം എടുക്കേണ്ടത്?'), ('V', 'V', 'നേഹ, രണ്ടും ഒന്നിച്ചു അപേക്ഷിച്ചാൽ പോരേ?'), ('A', 'A', 'ആദ്യം തദ്ദേശ ലൈസൻസ് കിട്ടണം, അത് വച്ചാണ് ഷോപ്സ് ആക്ട് കിട്ടുക.'), ('V', 'wide', 'ശരിയായ ക്രമത്തിൽ അപേക്ഷ നൽകിയാൽ വൈകില്ല.')],
 'ആദ്യം തദ്ദേശ ലൈസൻസ്\nപിന്നെ ഷോപ്സ് ആക്ട്', topics.CTAS['kl'][1], theme='crm',
 cap_ml='കേരളത്തിൽ കട തുടങ്ങുമ്പോൾ ആദ്യം പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റി ലൈസൻസ് നേടണം. അത് ലഭിച്ച ശേഷമാണ് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് അപേക്ഷിക്കേണ്ടത്. ഈ ലൈസൻസുകളെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='When starting a business in Kerala, get your local-body licence first and then attach its copy for Shops Act registration. Do you have questions about business licences?',
 cap_mg='Kerala-yil kada thudangumbol aadhyam panchayat allengil municipality licence nedanam. Athu labhicha sesham aanu Shops Act registrationu apekshikkendath. Ee licencukale kurichu samshayam undo?')

duo('lcd048', 'town_business', 'A', 'metro', 'കട தொடங்கி 60 ദിവസം കഴിഞ്ഞോ?', [('A', 'wide', 'കിരണേ, കടയുടെ ഷോപ്സ് ആക്ട് എടുക്കാൻ 60 ദിവസത്തെ പരിധിയുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, കട തുറന്ന് മാസങ്ങൾ കഴിഞ്ഞ ശേഷം എടുത്താൽ പോരേ?'), ('A', 'A', 'കട തുടങ്ങി 60 ദിവസത്തിനകം LCAS വഴി online ആയി അപേക്ഷിക്കണം.'), ('V', 'wide', 'സമയത്ത് രജിസ്റ്റർ ചെയ്ത് പേപ്പർ ശരിയാക്കാം.')],
 '60 ദിവസത്തിനുള്ളിൽ\nഷോപ്സ് ആക്ട് എടുക്കാം', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കട തുടങ്ങിയാൽ 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് അപേക്ഷിക്കണം. LCAS പോർട്ടൽ വഴി online ആയി ഇത് ചെയ്യാം. നിങ്ങളുടെ കടയുടെ രജിസ്ട്രേഷൻ പൂർത്തിയായതാണോ?',
 cap_en='Register under the Kerala Shops Act within 60 days of starting your business through the LCAS portal online. Is your shop registration complete?',
 cap_mg='Kada thudangiyaal 60 divasathinakam Shops Act registrationu apekshikkanam. LCAS portal vazhi online aayi ithu cheyyam. Ningalude kadayude registration poorthiyaayathaano?')

toon('lcx18', 'new_shop', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'ഷോപ്സ് ആക്ടിന് എൽസിഎഎസ്\nപോർട്ടൽ എന്തിനാണ്?', [('A', 'അപ്പൂപ്പാ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് എൽസിഎഎസ് പോർട്ടലാണോ ഉപയോഗിക്കേണ്ടത്?'), ('B', 'അതെ ബിനു, ലേബർ കമ്മീഷണറേറ്റിന്റെ LCAS പോർട്ടൽ വഴിയാണ് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പുതുക്കലും.'), ('C', 'തദ്ദേശ ലൈസൻസിന്റെ കോപ്പി ഈ പോർട്ടലിൽ സമർപ്പിക്കേണ്ടതുണ്ടോ?'), ('B', 'ഉണ്ട് സൽമേ, തദ്ദേശ ലൈസൻസ് കോപ്പി വെച്ച് വേണം LCAS പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കാൻ.')],
 {'title': 'LCAS പോർട്ടൽ വിവരങ്ങൾ', 'rows': [('ഉദ്ദേശ്യം', 'ഷോപ്സ് ആക്ട് സേവനങ്ങൾ'), ('വകുപ്പ്', 'ലേബർ കമ്മീഷണറേറ്റ്'), ('പ്രധാന രേഖ', 'തദ്ദേശ ലൈസൻസ് കോപ്പി')], 'total': ('സേവനം', 'രജിസ്ട്രേഷനും പുതുക്കലും')},
 ['ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പുതുക്കലിനും LCAS പോർട്ടൽ ഉപയോഗിക്കുക.', 'അപേക്ഷയോടൊപ്പം തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് കോപ്പി ചേർക്കുക.'],
 'ഷോപ്സ് ആക്ട് നടപടികൾ LCAS പോർട്ടൽ വഴി എളുപ്പമാക്കാം.\nകൃത്യസമയത്ത് അപേക്ഷിച്ച് ബിസിനസ് സുരക്ഷിതമാക്കൂ!', topics.CTAS['kl'][0], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=18, next='അടുത്ത എപ്പിസോഡിൽ കട തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മറ്റ് കാര്യങ്ങളുമായി വരാം!', scene='shop', theme='faq',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 18: കേരളത്തിൽ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പുതുക്കലിനും ലേബർ കമ്മീഷണറേറ്റിന്റെ LCAS പോർട്ടലാണ് ഉപയോഗിക്കുന്നത്. തദ്ദേശ ലൈസൻസ് ലഭിച്ച ശേഷം ഓൺലൈനായി അപേക്ഷിക്കാം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ!\n\nഅടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഇപ്പോൾ തന്നെ ഫോളോ ചെയ്യൂ!',
 cap_en="Binu's New Shop, episode 18: In Kerala, Shops and Commercial Establishments registration and renewal are done online through the LCAS portal. Attach your local body licence copy and apply. Have questions? Comment below!\n\nFollow us now so you do not miss the next episode!",
 cap_mg='Binuvinte Puthiya Kada, episode 18: Kerala-yil Shops Act registration-num renewal-num Labour Commissionerate-nte LCAS portal aane upayogikkendath. Sandhehangal comment cheyyu!\n\nAadutha episode nashtappadathirikkan ippol thanne follow cheyyu!')

