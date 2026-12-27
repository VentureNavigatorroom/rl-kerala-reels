# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd060', 'grant_hunt', 'A', 'library', 'ഗ്രാന്റ് കിട്ടും മുൻപ് അറിയേണ്ട\nകാര്യം', [('A', 'wide', 'അനൂപേ, ഗ്രാന്റ് തുക മുഴുവൻ ഇഷ്ടത്തിന് ചെലവാക്കാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ലല്ലോ, ബില്ലുകൾ കൃത്യമായി സൂക്ഷിക്കണം.'), ('A', 'A', 'ശമ്പളത്തിനോ വാടകയ്ക്കോ ഗ്രാന്റ് തുക നൽകില്ല.'), ('V', 'wide', 'ചെലവഴിക്കുന്നതിൽ കർശന നിബന്ധനകൾ ഉണ്ട്.')],
 'ചെലവുകളിൽ ശ്രദ്ധിക്കൂ\nഗ്രാന്റ് നഷ്ടപ്പെടാം', topics.CTAS['inc'][1], theme='new',
 cap_ml='ഗ്രാന്റ് തുക കിട്ടിയാൽ അത് എങ്ങനെയൊക്കെ ചെലവഴിക്കണം എന്നതിൽ കർശനമായ നിയമങ്ങളുണ്ട്. ഇത് കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='There are strict rules on how grant money can be spent. Send this video to a friend who needs to know this.',
 cap_mg='Grant thuka kittiyal athu enganeyokke chelavakkanam ennil karsanamaya niyamangal undu. Ithu kuttukarkku ayachukodukku.')

duo('ibd061', 'lab_hardware', 'B', 'rooftop', 'ബയോടെക് ഐഡിയക്ക് ലാബ് എവിടെ?', [('A', 'wide', 'ശ്യാമേ, ഹാർഡ്വെയർ ഉൽപ്പന്നങ്ങൾക്ക് ലാബ് കണ്ടെത്താൻ പ്രയാസമാണ്.'), ('V', 'V', 'ആര്യേ, ഫാബ് ലാബ് അല്ലെങ്കിൽ ബയോ നെസ്റ്റ് അറിയാമോ?'), ('A', 'A', 'അത്തരം ഇൻകുബേറ്ററുകൾ വഴി ലാബ് സൗകര്യം കിട്ടും.'), ('V', 'wide', 'ഐഡിയ യാഥാർത്ഥ്യമാക്കാൻ ലാബ് പിന്തുണ അത്യാവശ്യമാണ്.')],
 'ലാബ് സൗകര്യം\nഇൻകുബേറ്റർ വഴി', topics.CTAS['inc'][0], theme='crm',
 cap_ml='ഹാർഡ്വെയർ സ്റ്റാർട്ടപ്പുകൾക്ക് ലാബ് സൗകര്യം കണ്ടെത്താൻ ഇൻകുബേറ്ററുകൾ എങ്ങനെ സഹായിക്കും? INCUBATION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How do incubators help hardware startups find lab facilities? Comment INCUBATION.',
 cap_mg='Hardware startupsukku lab saukaryam kandethan incubators engane sahajikkum? Comment INCUBATION.')

duo('ibt062', 'campus_founder', 'A', 'classroom', '3 കാര്യം: കോളേജിലെ സ്റ്റാർട്ടപ്പ്\nപിന്തുണ', [('A', 'wide', 'ആദർശേ, പഠനത്തോടൊപ്പം സംരംഭം തുടങ്ങാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, കോളേജിലെ ഐ ഇ ഡി സി പിന്തുണ നൽകും.'), ('A', 'A', 'പ്രോട്ടോടൈപ്പ് നിർമ്മിക്കാൻ പ്രാരംഭ സഹായം ലഭിക്കും.'), ('V', 'wide', 'ക്യാമ്പസിൽ തന്നെ ബിസിനസ് ആശയങ്ങൾ വളർത്താം.')],
 'ക്യാമ്പസ് സ്റ്റാർട്ടപ്പ്\nവഴികൾ അറിയുക', topics.CTAS['inc'][1], theme='tip',
 cap_ml='കോളേജിൽ പഠിക്കുമ്പോൾ തന്നെ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഈ വിവരങ്ങൾ ഉപകരിക്കും. SCHEME എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='This information helps those who want to start a startup while studying in college. Comment SCHEME.',
 cap_mg='Collegeil padikkumbol thanne startup thudangan agrahikkunnavarkku ee vivarangal upakarikkum. Comment SCHEME.')

duo('ibd063', 'grant_received', 'A', 'home', 'ഗ്രാന്റ് തുക ഘട്ടങ്ങളായി കിട്ടുന്നത്\nഎപ്പോൾ?', [('A', 'wide', 'അരുണേ, ഗ്രാന്റ് അനുവദിച്ചാൽ ഉടൻ മുഴുവൻ തുകയും കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, ലക്ഷ്യങ്ങൾ പൂർത്തിയാക്കുമ്പോൾ ആണ് തുക കിട്ടുക.'), ('A', 'A', 'ഓരോ ഘട്ടത്തിലും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് വേണം.'), ('V', 'wide', 'കൃത്യമായ റിപ്പോർട്ട് സമർപ്പിച്ചാൽ മാത്രമേ അടുത്തത് കിട്ടൂ.')],
 'ഘട്ടങ്ങളായുള്ള ഫണ്ട്\nലക്ഷ്യങ്ങൾ പാലിക്കുക', topics.CTAS['inc'][0], theme='faq',
 cap_ml='ഗ്രാന്റ് തുക ഒറ്റയടിക്ക് കിട്ടാത്തത് എന്തുകൊണ്ടാണെന്ന് അറിയാമോ? ഘട്ടങ്ങളായുള്ള പരിശോധനകൾ ഇവിടെ പ്രധാനമാണ്.',
 cap_en="Do you know why grant money isn't given all at once? Stage-by-stage verification is key here.",
 cap_mg='Grant thuka ottayadukku kittathathu entukondanennu ariamo? Kattangalayulla parisodhanakal ivide pradhanamanu.')
