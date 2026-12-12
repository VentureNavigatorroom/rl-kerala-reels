# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd108', 'packaged_food', 'A', 'classroom', 'പഴയ ലൈസൻസ്. പുതുക്കൽ തീരുമോ?', [('A', 'wide', 'ആദർശേ, പഴയ ലൈസൻസ് കാലാവധി നോക്കിയോ?'), ('V', 'V', 'നിമ്മീ, പുതിയ നിയമം വന്നതുകൊണ്ട് വിട്ട കളയരുത്.'), ('A', 'A', 'കാലാവധി ഫോസ്കോസിൽ പരിശോധിക്കണം.'), ('V', 'wide', 'തീയതി തീരും മുൻപ് നടപടികൾ ചെയ്യുക.')],
 'പഴയ ലൈസൻസുകൾക്ക്\nകാലാവധി പരിശോധിക്കുക.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പഴയ ലൈസൻസ് ഉള്ളവർ കാലാവധി ശ്രദ്ധിക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Check your old licence expiry date on FoSCoS to avoid issues. Comment for details.',
 cap_mg='Palaya licence ullavar expiry date check cheyyanam. Details ariyan comment cheyyoo.')
