# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd025', 'food_brand', 'B', 'home', 'ഫയൽ ചെയ്ത ഉടൻ\nR ചിഹ്നം ഇടാമോ?', [('A', 'wide', 'അരുണേ, ട്രേഡ്മാർക്ക് അപ്ലൈ ചെയ്തു, ഇനി പാക്കറ്റിൽ R ചിഹ്നം വെക്കാമല്ലോ?'), ('V', 'V', 'സ്നേഹേ, പാടില്ല, ഫയൽ ചെയ്തു കഴിഞ്ഞാൽ TM ചിഹ്നം മാത്രമേ വെക്കാൻ പറ്റൂ.'), ('A', 'A', 'R ചിഹ്നം എപ്പോഴാ ഇടാൻ പറ്റുക?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് പൂർണ്ണമായി ലഭിച്ച ശേഷം മാത്രം.')],
 'അപേക്ഷിച്ചാൽ TM\nരജിസ്റ്റർ ചെയ്താൽ R', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്താൽ TM ചിഹ്നം ഉപയോഗിക്കാം. രജിസ്ട്രേഷൻ പൂർത്തിയായ ശേഷം മാത്രമേ R ചിഹ്നം ഉപയോഗിക്കാൻ പാടുള്ളൂ. നിങ്ങളുടെ പാക്കിംഗിൽ ഏത് ചിഹ്നമാണ് ഉപയോഗിക്കുന്നത്?',
 cap_en='You can use the TM symbol right after filing a trademark. The R symbol can only be used after registration is complete. Which symbol are you using on your packs?',
 cap_mg='Trademark apply cheythal TM symbol upayogikkam. Registration kazhinje R symbol upayogikavu. Ningal ethical symbol aam upayogikkunnath?')

duo('tmd026', 'app_founder', 'A', 'metro', 'ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ\nമെയിൽ വന്നാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, ട്രേഡ്മാർക്ക് അപ്ലൈ ചെയ്തിട്ട് ഒബ്ജക്ഷൻ വന്നു എന്ന് കേട്ടു.'), ('V', 'V', 'അഞ്ജലീ, അതെ, നോട്ടീസ് വന്നാൽ കൃത്യമായി മറുപടി നൽകണം.'), ('A', 'A', 'എത്ര ദിവസത്തിനുള്ളിൽ മറുപടി കൊടുക്കണം?'), ('V', 'wide', 'നോട്ടീസ് ലഭിച്ച് 30 ദിവസത്തിനുള്ളിൽ റിപ്ലൈ സമർപ്പിക്കണം.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസത്തിൽ റിപ്ലൈ', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ കൃത്യമായ മറുപടി നൽകണം. വൈകിയാൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ ആപ്ലിക്കേഷൻ സ്റ്റാറ്റസ് ചെക്ക് ചെയ്യാറുണ്ടോ?',
 cap_en='If you get a trademark objection, you must file a reply within 30 days. Delaying it might reject your application. Do you check your application status regularly?',
 cap_mg='Trademark objection vannal 30 daysil reply nalkanam. Ortha samayath reply നൽകാറുണ്ടോ? Application status check cheyyaro?')

duo('tmd027', 'salon_clinic', 'A', 'hospital', 'ഒരു ക്ലാസിൽ ഫയൽ ചെയ്താൽ\nഎല്ലാത്തിനും സംരക്ഷണമോ?', [('A', 'wide', 'ജോസഫേ, ഞാൻ സർവീസ് ക്ലാസിൽ ട്രേഡ്മാർക്ക് എടുത്തു, ഇനി പ്രോഡക്റ്റിനും കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, നിങ്ങൾ ബിസിനസ് ചെയ്യുന്ന പ്രോഡക്റ്റ് ക്ലാസിലും ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ആകെ എത്ര ക്ലാസുകൾ ഉണ്ട്?'), ('V', 'wide', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്, ആവശ്യമുള്ളവ തിരഞ്ഞെടുക്കണം.')],
 'പ്രവർത്തിക്കുന്ന ക്ലാസിൽ\nവേണം ട്രേഡ്മാർക്ക്', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷനിൽ ആകെ 45 ക്ലാസുകൾ ഉണ്ട്. നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്ന ഉൽപ്പന്നത്തിനോ സേവനത്തിനോ അനുയോജ്യമായ ക്ലാസുകളിൽ അപേക്ഷിക്കണം. നിങ്ങളുടെ ബ്രാൻഡ് ശരിയായ ക്ലാസിലാണോ?',
 cap_en='There are 45 classes in trademark registration. You must file under the exact classes you trade in. Is your brand filed in the right class?',
 cap_mg='Trademarkil 45 classes und. Ningal business cheyyunna classil thanne file cheytho? Correct class aano thiranjetuthath?')

duo('tmd028', 'copied_brand', 'A', 'rooftop', 'ജേണൽ പ്രസിദ്ധീകരിച്ചാൽ\nഎതിർക്കാൻ സമയം ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ പേരിനോട് സാമ്യമുള്ള ബ്രാൻഡ് ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നു.'), ('V', 'V', 'ആര്യേ, തീർച്ചയായും ഓപ്പോസിഷൻ കൊടുക്കാൻ അവസരമുണ്ട്.'), ('A', 'A', 'എത്ര നാൾ വരെ സമയം കിട്ടും?'), ('V', 'wide', 'പബ്ലിഷ് ചെയ്ത് 4 മാസത്തിനുള്ളിൽ ഓപ്പോസിഷൻ ഫയൽ ചെയ്യണം.')],
 'ജേണൽ പബ്ലിഷ് ചെയ്താൽ\n4 മാസം ഓപ്പോസിഷൻ', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പബ്ലിഷ് ചെയ്താൽ 4 മാസത്തിനുള്ളിൽ ഓപ്പോസിഷൻ ഫയൽ ചെയ്യാം. സമാനമായ ബ്രാൻഡുകൾ വരുന്നത് തടയാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ബ്രാൻഡ് പേര് മറ്റാരെങ്കിലും അപ്ലൈ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='You have 4 months from journal publication to file a trademark opposition. This helps prevent similar brands from registering. Are you monitoring new trademark applications?',
 cap_mg='Journal publication kazhinjal 4 months und opposition file cheyyaan. Ningalude brand name alrdy safe aano?')

duo('tmd029', 'd2c_brand', 'A', 'library', 'ട്രേഡ്മാർക്ക് കാലാവധി\nഎത്ര വർഷമാണ്?', [('A', 'wide', 'അനൂപേ, ഒരിക്കൽ ട്രേഡ്മാർക്ക് എടുത്താൽ ലൈഫ് ലോങ് വാലിഡിറ്റി ഉണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഒരു രജിസ്ട്രേഷന് 10 വർഷത്തെ വാലിഡിറ്റിയാണ് ഉള്ളത്.'), ('A', 'A', '10 വർഷം കഴിഞ്ഞാൽ പിന്നെ ബ്രാൻഡ് പോകുമോ?'), ('V', 'wide', 'ഇല്ല, 10 വർഷം കഴിയുമ്പോൾ പുതുക്കി നൽകിയാൽ മതി.')],
 '10 വർഷം വാലിഡിറ്റി\nതുടർന്ന് പുതുക്കാം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന്റെ കാലാവധി 10 വർഷമാണ്. അതിനുശേഷം റrenew ചെയ്ത് ബ്രാൻഡ് സംരക്ഷണം തുടരാവുന്നതാണ്. നിങ്ങളുടെ ട്രേഡ്മാർക്ക് വാലിഡിറ്റി ചെക്ക് ചെയ്യാറുണ്ടോ?',
 cap_en='A trademark registration is valid for 10 years and can be renewed indefinitely. Keep track of your renewal date. Have you checked your validity?',
 cap_mg='Trademark validity 10 years Und. Athukazhinjal renew cheyyaam. Ningalude trademark validity eppo therum?')

duo('tmt030', 'copied_brand', 'A', 'classroom', '3 കാര്യങ്ങൾ:\nട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ ഓർക്കുക', [('A', 'wide', 'ആദർശേ, ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, ആദ്യം നിങ്ങൾ ബിസിനസ്സ് ചെയ്യുന്ന ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ടാമത് ഫയൽ ചെയ്ത ഉടൻ TM ചിഹ്നം ഉപയോഗിക്കുക.'), ('V', 'wide', 'മൂന്നാമത് 10 വർഷം കൂടുമ്പോൾ കൃത്യമായി പുതുക്കുക.')],
 'ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കൂ\nബ്രാൻഡ് സുരക്ഷിതമാക്കൂ', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ബ്രാൻഡ് ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ അനുയോജ്യമായ ക്ലാസ് തിരഞ്ഞെടുക്കുക, അപേക്ഷിച്ച ശേഷം TM ചിഹ്നം ഉപയോഗിക്കുക, 10 വർഷത്തിൽ റrenew ചെയ്യുക. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാക്കിയോ?',
 cap_en='Choose the right class, use TM symbol after filing, and renew every 10 years to keep your brand safe. Is your brand legally protected?',
 cap_mg='Correct class select cheyyuka, TM symbol use cheyyuka, 10 yearsil renew cheyyuka. Ningalude brand secure aano?')
