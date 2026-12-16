# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd160', 'nri_investor', 'B', 'rooftop', 'ദുബായിൽ നിന്ന് പണം അയച്ചാൽ ആർ ബി ഐ?', [('A', 'wide', 'ശ്യാമേ, ദുബായിലുള്ള കസിൻ കമ്പനിയിലേക്ക് പണം അയച്ചു തന്നു.'), ('V', 'V', 'ആര്യേ, ഇനി ആർ ബി ഐക്ക് എന്തെങ്കിലും റിപ്പോർട്ട് ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'റിപ്പേറ്റ്രിയേഷൻ അടിസ്ഥാനത്തിലുള്ള നിക്ഷേപത്തിന് FC-GPR ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'മുപ്പത് ദിവസത്തിനുള്ളിൽ റിസർവ് ബാങ്കിനെ വിവരം അറിയിക്കണം.')],
 'വിദേശ നിക്ഷേപങ്ങളിൽ,\nസമയപരിധി പാലിക്കുക.', topics.CTAS['inv'][1], theme='new',
 cap_ml='വിദേശത്തുനിന്നും നിക്ഷേപം വരുമ്പോൾ നിശ്ചിത സമയത്തിനുള്ളിൽ ആർ ബി ഐയെ അറിയിക്കേണ്ടതുണ്ട്.\nനിങ്ങളുടെ സംശയങ്ങൾ താഴെ എഴുതൂ.',
 cap_en='Foreign investments require reporting to RBI within the stipulated time.\nWrite your doubts below.',
 cap_mg='വിദേശ നിക്ഷേപത്തിന് ആർ ബി ഐ റിപ്പോർട്ട് വേണം.\nനിങ്ങളുടെ സംശയങ്ങൾ താഴെ എഴുതൂ.')
