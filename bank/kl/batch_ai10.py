# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd059', 'home_office', 'A', 'metro', 'ആദ്യം ഏത് ലൈസൻസ് ആണ് എടുക്കേണ്ടത്?', [('A', 'wide', 'കിരണേ, ഏത് ലൈസൻസ് ആണ് ആദ്യം എടുക്കേണ്ടതെന്ന് അറിയാമോ?'), ('V', 'V', 'അഞ്ജലീ, പഞ്ചായത്ത് അല്ലെങ്കിൽ മുൻസിപ്പാലിറ്റി ലൈസൻസ് ആണ് ആദ്യം.'), ('A', 'A', 'ആ കോപ്പി വെച്ചാണ് അടുത്ത രജിസ്ട്രേഷൻ ചെയ്യേണ്ടത്.'), ('V', 'wide', 'ശരിയായ ക്രമത്തിൽ ചെയ്താൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം.')],
 'ക്രമം തെറ്റിയാൽ പിന്നെ\nഓഫീസ് കയറി ഇറങ്ങേണ്ടി വരും', topics.CTAS['kl'][1], theme='faq',
 cap_ml='ഏത് ലൈസൻസ് ആണ് ആദ്യം എടുക്കേണ്ടത് എന്ന സംശയം പലർക്കുമുണ്ട്. ശരിയായ ക്രമത്തിൽ രേഖകൾ ശരിയാക്കൂ.',
 cap_en='Confused about which licence to apply for first? Always get the local body licence before moving to the next step.',
 cap_mg='ആദ്യം ഏത് ലൈസൻസ് എടുക്കണം? പഞ്ചായത്ത് അല്ലെങ്കിൽ മുൻസിപ്പാലിറ്റി ലൈസൻസ് ആണ് ആദ്യം എടുക്കേണ്ടത്.')
