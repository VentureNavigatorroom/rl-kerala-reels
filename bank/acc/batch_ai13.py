# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd066', 'small_trader_acc', 'A', 'library', 'ജി.എസ്.ടി 1-ഉം 3ബി-യും ഒന്നല്ലേ', [('A', 'wide', 'അനൂപേ, ജി.എസ്.ടി വയ്ക്കുമ്പോൾ സെയിൽസ് ഡാറ്റ മാറിപ്പോയി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി 3ബി ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'ജി.എസ്.ടി 1-ലെ വിവരങ്ങളാണ് 3ബി-യിൽ വരുന്നത്.'), ('V', 'wide', 'തെറ്റുകൾ തിരുത്താൻ ജി.എസ്.ടി 1എ ഉപയോഗിക്കാം.')],
 'തെറ്റുകൾ തിരുത്താൻ\nശരിയായ വഴി നോക്കൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ സെയിൽസ് വിവരങ്ങൾ കൃത്യമായി പരിശോധിക്കുക.',
 cap_en='Ensure sales figures match between GSTR-1 and GSTR-3B.',
 cap_mg='GSTR-1 um 3B um sheriyayittu check cheyyuka.')
