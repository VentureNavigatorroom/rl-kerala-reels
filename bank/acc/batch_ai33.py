# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd162', 'small_trader_acc', 'A', 'rooftop', 'GSTR-1 തെറ്റിയാൽ\n3B ഫയൽ\nചെയ്യുമ്പോൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ശ്യാമേ, സെയിൽസ് ഫിഗർ ജി.എസ്.ടി വണ്ണിൽ തെറ്റിപ്പോയി.'), ('V', 'V', 'ആര്യേ, ഇനി നേരെ 3B ഫയൽ ചെയ്യാൻ നോക്കുകയാണോ?'), ('A', 'A', 'വണ്ണിലെ കണക്കുകൾ ഇപ്പോൾ ലോക്ക് ആയിവരും.'), ('V', 'wide', 'ആദ്യം GSTR-1A തിരുത്തി ശരിയാക്കുക.')],
 'വൺ ശരിയാക്കി\nമാത്രം 3B ചെയ്യുക', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി വണ്ണിലെ കണക്കുകൾ ലോക്ക് ആകും മുൻപ് വൺ എ തിരുത്തുക.',
 cap_en='Fix figures in GSTR-1A before filing GSTR-3B as sales data gets locked.',
 cap_mg='GSTR-1 thettiyal 3B-kku munpu 1A thiruthi shariyakkuka.')
