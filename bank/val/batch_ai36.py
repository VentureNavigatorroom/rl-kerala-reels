# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd173', 'share_transfer', 'B', 'metro', 'ഷെയർ കൈമാറ്റത്തിന് പുതിയ വാല്യുവേഷൻ\nറിപ്പോർട്ട് വേണോ?', [('A', 'wide', 'കിരണേ, പഴയ തീയതിയിലെ റിപ്പോർട്ട് വെച്ച് ഷെയർ മാറ്റാൻ പറ്റുമോ?'), ('V', 'V', 'അഞ്ജലീ, അത് നിയമപരമായി ശരിയാണോ?'), ('A', 'A', 'റിപ്പോർട്ടിന് നിശ്ചിത കാലാവധി മാത്രമേയുള്ളൂ.'), ('V', 'wide', 'പുതിയ ആവശ്യങ്ങൾക്ക് പുതിയ കണക്കുകൾ വേണം.')],
 'ഷെയർ മാറ്റം\nപുതിയ റിപ്പോർട്ട്', topics.CTAS['val'][1], theme='faq',
 cap_ml='പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് പുതിയ ഷെയർ കൈമാറ്റത്തിന് ഉപയോഗിക്കാമോ? കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Can you use an old valuation report for new share transfers? Comment to know more.',
 cap_mg='Pazhaya valyuation report puthiya share kaimattathinu upayogikkamo? Kooduthal ariyaan comment cheyu.')
