# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd127', 'new_company_acc', 'B', 'library', 'പുതിയ നിയമപ്രകാരം\nഇൻകം ടാക്സ് ആക്ട്\nമാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'അനൂപേ, പഴയ നിയമത്തിന് പകരം പുതിയ ഇൻകം ടാക്സ് ആക്ട് വന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് എപ്പോഴാണ് നിലവിൽ വന്നത്?'), ('A', 'A', 'രണ്ട് ആയിരത്തി ഇരുപത്തിയാറ് ഏപ്രിൽ ഒന്ന് മുതൽ ഇത് ബാധകമാണ്.'), ('V', 'wide', 'ഇനി മുതൽ പുതിയ സെക്ഷൻ നമ്പറുകൾ ആണ് ഉപയോഗിക്കേണ്ടത്.')],
 'പുതിയ നിയമം അറിയുക,\nതെറ്റുകൾ ഒഴിവാക്കുക.', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് ആക്ട് നിലവിൽ വന്നത് എങ്ങനെയെന്ന് അറിയാമോ? പുതിയ സെക്ഷൻ നമ്പറുകൾ ശ്രദ്ധിക്കുക. ഐ.ടി.ആർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The new Income-tax Act replaced the old one from April 2026 with new sections. Comment ITR to know more.',
 cap_mg='Puthiya income tax actnil chila mattangal vannittundu. ITR ennu comment cheyyu.')

duo('acd129', 'notice_holder', 'B', 'metro', 'ജി.എസ്.ടി GSTR-1-ഉം\nGSTR-3B-യും തമ്മിൽ\nഎന്താണ് ബന്ധം?', [('A', 'wide', 'കിരണേ, ജി.എസ്.ടി സെയിൽസ് കണക്കുകൾ GSTR-1-ൽ നൽകണം.'), ('V', 'V', 'അഞ്ജലീ, ഇത് 3B-യെ എങ്ങനെ ബാധിക്കുന്നു?'), ('A', 'A', 'ഇപ്പോൾ 3B-യിലെ സെയിൽസ് കണക്കുകൾ ലോക്ക് ചെയ്യപ്പെടും.'), ('V', 'wide', 'തെറ്റുകൾ ഉണ്ടെങ്കിൽ GSTR-1A വഴി തിരുത്തുക.')],
 'കണക്കുകൾ ഒത്തുനോക്കൂ,\nപിഴകൾ ഒഴിവാക്കൂ.', topics.CTAS['acc'][1], theme='crm',
 cap_ml='GSTR-1 ഉം GSTR-3B ഉം തമ്മിലുള്ള ബന്ധം കൃത്യമായി അറിയുക. തെറ്റുകൾ തിരുത്താൻ GSTR-1A ഉപയോഗിക്കുക. എന്ത് സംശയമാണ്?',
 cap_en='Understand how GSTR-1 locks your 3B sales figures and how to fix errors via 1A. Comment ACCOUNTS.',
 cap_mg='GSTR-1um 3Byum thammilulla bandham enthanu? ACCOUNTS ennu comment cheyyu.')

duo('acd130', 'small_trader_acc', 'B', 'rooftop', 'ജി.എസ്.ടി നിരക്കുകൾ\nഎപ്പോഴാണ് അവസാനമായി\nമാറ്റം വന്നത്?', [('A', 'wide', 'ശ്യാമേ, ചരക്ക് സേവന നികുതി നിരക്കുകളിൽ മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഏത് തീയതിയാണ് ഇത് മാറിയത്?'), ('A', 'A', 'രണ്ട് ആയിരത്തി ഇരുപത്തിയഞ്ച് സെപ്റ്റംബർ ഇരുപത്തിരണ്ടിന്.'), ('V', 'wide', 'അഞ്ച് ശതമാനവും പതിനെട്ട് ശതമാനവുമായാണ് നിരക്കുകൾ ഉള്ളത്.')],
 'പുതിയ നിരക്കുകൾ\nശ്രദ്ധയോടെ മനസ്സിലാക്കുക.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി നിരക്കുകൾ മാറിയത് എപ്പോഴാണെന്ന് അറിയാമോ? പുതിയ നിരക്കുകൾ ബിസിനസിൽ ബാധിക്കുക എങ്ങനെയെന്ന് നോക്കുക. എന്ത് സംശയമുണ്ട്?',
 cap_en='GST rates were reset on 22 September 2025 to 5% and 18%. Comment ACCOUNTS for doubts.',
 cap_mg='GST ratesariyathe munnottu pokaruthu. ACCOUNTS ennu comment cheyyu.')

duo('act131', 'new_company_acc', 'A', 'classroom', '3 കാര്യം:\nപ്രൊഫഷണലുകൾക്ക് ഉള്ള\nപ്രസംപ്റ്റീവ് ടാക്സ്', [('A', 'wide', 'ആദർശേ, പ്രൊഫഷണലുകൾക്കായി പ്രത്യേക നികുതി വ്യവസ്ഥകൾ ഉണ്ട്.'), ('V', 'V', 'നിമ്മീ, ഇത് എല്ലാവർക്കും ബാധകമാണോ?'), ('A', 'A', 'ചില പ്രത്യേക നിബന്ധനകൾക്ക് വിധേയമായാണ് ഇത് ലഭിക്കുന്നത്.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞ് മാത്രം തിരഞ്ഞെടുക്കുക.')],
 'വ്യവസ്ഥകൾ അറിയുക,\nനികുതി എളുപ്പമാക്കുക.', topics.CTAS['acc'][0], theme='tip',
 cap_ml='പ്രൊഫഷണലുകൾക്കുള്ള പ്രസംപ്റ്റീവ് ടാക്സ് രീതികളെക്കുറിച്ച് അറിയാമോ? നിബന്ധനകൾ മനസ്സിലാക്കി ചെയ്യുക. ഐ.ടി.ആർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Presumptive taxation for professionals exists under certain conditions. Comment ITR to know more.',
 cap_mg='Professionalsinulla presumptive taxation kurichariyu. ITR ennu comment cheyyu.')

