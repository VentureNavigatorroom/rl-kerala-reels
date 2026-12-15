# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmt089', 'local_shop_gtm', 'A', 'home', '3 കാര്യം: ആദ്യ കസ്റ്റമറെ കണ്ടെത്താൻ', [('A', 'wide', 'അരുണേ, ആദ്യം ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'സ്നേഹേ, രണ്ടാമത് ഒരു ചാനൽ മാത്രം പരീക്ഷിക്കുക.'), ('A', 'A', 'മൂന്നാമത് കസ്റ്റമറുടെ ചെലവ് ട്രാക്ക് ചെയ്യുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി പാലിക്കൂ.')],
 'ചെറുതായി തുടങ്ങൂ\nവലിയ വിജയം നേടൂ', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='ആദ്യ കസ്റ്റമറെ കണ്ടെത്താൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഒരു നിഷ്, ഒരു ചാനൽ, കസ്റ്റമർ ചെലവ് ട്രാക്ക് ചെയ്യൽ.',
 cap_en='Follow these 3 simple rules to find your first customer and test your market effectively.',
 cap_mg='Aadhya customere kandethan ee moonu karyangal shraddikkuka. Oru niche, oru channel.')

