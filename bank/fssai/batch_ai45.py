# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd256', 'cafe_owner', 'B', 'rooftop', 'രണ്ടാമത്തെ കിച്ചൺ തുടങ്ങിയാൽ\nലൈസൻസ് വേണോ?', [('A', 'wide', 'ശ്യാമേ, ഒരു യൂണിറ്റിൽ നിന്ന് അടുത്ത യൂണിറ്റിലേക്ക് മാറുന്നു.'), ('V', 'V', 'ആര്യേ, പഴയ ലൈസൻസ് മതിയോ?'), ('A', 'A', 'ഓരോ പ്രിമിസിസിനും الگ الگ ലൈസൻസ് വേണം.'), ('V', 'wide', 'വ്യത്യസ്ത യൂണിറ്റുകൾക്ക് പ്രത്യേക അനുമതി നിർബന്ധമാണ്.')],
 'ഓരോ യൂണിറ്റിനും\nവേണം അനുമതി', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='വ്യത്യസ്ത യൂണിറ്റുകളിൽ ഫുഡ് ബിസിനസ് നടത്തുമ്പോൾ ലൈസൻസ് എടുക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയുക.',
 cap_en='Understand licensing rules for multiple food production units.',
 cap_mg='ഒന്നിൽ കൂടുതൽ കിച്ചണുകൾ ഉണ്ടെങ്കിൽ ലൈസൻസ് എങ്ങനെ എടുക്കണം.')
