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


