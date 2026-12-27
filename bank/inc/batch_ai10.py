# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibt069', 'lab_hardware', 'A', 'rooftop', '3 കാര്യം: ഫാബ് ലാബ് ആക്സസ് ലഭിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, പ്രോട്ടോടൈപ്പ് നിർമ്മിക്കാൻ എവിടെ പോകും?'), ('V', 'V', 'ആര്യേ, ഫാബ് ലാബ് സൗകര്യം ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഇൻകുബേറ്റർ വഴി ലാബ് ആക്സസ് നേടാം.'), ('V', 'wide', 'മെഷീനുകളും ഉപകരണങ്ങളും എളുപ്പത്തിൽ കിട്ടും.')],
 'ഫാബ് ലാബ് പ്രോട്ടോടൈപ്പിംഗ്\nഎളുപ്പമാക്കും.', topics.CTAS['inc'][0], theme='tip',
 cap_ml='ഫാബ് ലാബ് ആക്സസ് നേടാൻ ചെയ്യേണ്ടത്.',
 cap_en='How to get Fab Lab access.',
 cap_mg='Fab Lab access engane kittum.')

duo('ibd070', 'campus_founder', 'B', 'classroom', 'കോളേജിൽ സ്റ്റാർട്ടപ്പ് തുടങ്ങാമോ?', [('A', 'wide', 'ആദർശേ, പഠനത്തോടൊപ്പം സ്റ്റാർട്ടപ്പ് നടത്തിയാൽ പ്രശ്നമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, കോളേജിലെ ഐ ഇ ഡി സി സഹായിക്കുമോ?'), ('A', 'A', 'ക്യാമ്പസുകളിൽ ഐ ഇ ഡി സി പിന്തുണയുണ്ട്.'), ('V', 'wide', 'പഠനകാലത്ത് തന്നെ സംരംഭം തുടങ്ങാം.')],
 'കോളേജിൽ നിന്ന്\nതുടങ്ങാം സംരംഭം.', topics.CTAS['inc'][0], theme='crm',
 cap_ml='കോളേജിൽ പഠിക്കുമ്പോൾ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ.',
 cap_en='Starting a startup from college.',
 cap_mg='College padikkumbol startup thudangam.')

duo('ibd071', 'grant_received', 'B', 'metro', 'ഗ്രാന്റ് തുക മുഴുവൻ ഒരുമിച്ച്\nകിട്ടുമോ?', [('A', 'wide', 'കിരണേ, അനുവദിച്ച ഗ്രാന്റ് തുക ഒറ്റയടിക്ക് അക്കൗണ്ടിൽ വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എങ്ങനെയാണ് പണം ലഭിക്കുക?'), ('A', 'A', 'ഘട്ടംഘട്ടമായിട്ടാണ് ഗ്രാന്റ് തുക നൽകുക.'), ('V', 'wide', 'മൈൽസ്റ്റോണുകൾ പൂർത്തിയാക്കണം.')],
 'ഗ്രാന്റ് തുക\nഘട്ടങ്ങളായി കിട്ടും.', topics.CTAS['inc'][0], theme='faq',
 cap_ml='ഗ്രാന്റ് തുക ലഭിക്കുന്ന രീതി അറിഞ്ഞിരിക്കുക.',
 cap_en='How grant tranches are disbursed.',
 cap_mg='Grant thuka tranches aayi kittum.')

duo('ibd073', 'grant_hunt', 'B', 'office', 'ഗ്രാന്റ് തുക എന്തിനൊക്കെ\nഉപയോഗിക്കാം?', [('A', 'wide', 'രാഹുലേ, കിട്ടിയ ഗ്രാന്റ് തുക ശമ്പളത്തിന് കൊടുക്കാമോ?'), ('V', 'V', 'നേഹ, എല്ലാ ചെലവുകൾക്കും ഇത് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ചില ചെലവുകൾക്ക് ഗ്രാന്റ് തുക നൽകില്ല.'), ('V', 'wide', 'ഉപയോഗ നിബന്ധനകൾ കൃത്യമായി പാലിക്കണം.')],
 'ചെലവഴിക്കൽ നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കുക.', topics.CTAS['inc'][1], theme='crm',
 cap_ml='ഗ്രാന്റ് തുക ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടവ.',
 cap_en='Where grant money cannot be spent.',
 cap_mg='Grant money use rules.')

