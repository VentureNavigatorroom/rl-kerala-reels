# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud154', 'investor_ready', 'A', 'metro', 'പത്ത് വർഷം കഴിഞ്ഞാൽ DPIIT തുടരുമോ?', [('A', 'wide', 'കിരണേ, കമ്പനിക്ക് പത്ത് വർഷം തികഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ഇനി അംഗീകാരം ഉണ്ടാകുമോ?'), ('A', 'A', 'ഇല്ല, പത്ത് വർഷമാണ് കാലാവധി.'), ('V', 'wide', 'ഡീപ് ടെക് ആണെങ്കിൽ ഇരുപത്.')],
 'കാലാവധി നോക്കി\nപ്രവർത്തിക്കുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='രജിസ്ട്രേഷൻ കഴിഞ്ഞ് പത്ത് വർഷം വരെയാണ് സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിന്റെ കാലാവധി. ഡീപ് ടെക് മേഖലയ്ക്ക് ഇരുപത് വർഷമാണ്.',
 cap_en='Startup recognition is valid for up to ten years from incorporation. Deep tech gets twenty years.',
 cap_mg='Registration kazhinju 10 years vareyanu recognition validity. Deep tech-inu 20 years aanu.')

duo('ud155', 'tech_founder', 'B', 'home', 'പാർട്ണർഷിപ്പിന് DPIIT കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ ഒരു രജിസ്റ്റർ ചെയ്ത പാർട്ണർഷിപ്പാണ്.'), ('V', 'V', 'സ്നേഹേ, ഞങ്ങൾക്ക് സ്റ്റാർട്ടപ്പ് അംഗീകാരം കിട്ടുമോ?'), ('A', 'A', 'തീർച്ചയായും, രജിസ്റ്റർ ചെയ്തതാണെങ്കിൽ കിട്ടും.'), ('V', 'wide', 'മറ്റ് നിബന്ധനകൾ പാലിക്കണം എന്ന് മാത്രം.')],
 'ശരിയായ രേഖകൾ\nഉറപ്പാക്കുക', topics.CTAS['sui'][1], theme='crm',
 cap_ml='രജിസ്റ്റർ ചെയ്ത പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്കും സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിന് അപേക്ഷിക്കാം. വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Registered partnerships are also eligible to apply for startup recognition. Comment to know more details.',
 cap_mg='Registered partnership firm-nulum startup recognition-nu apply cheyyam. Details ariyan comment cheyyu.')
