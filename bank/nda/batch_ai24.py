# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd154', 'employee_nda', 'A', 'home', 'ജീവനക്കാരൻ കമ്പനി വിട്ടു പോയാൽ?', [('A', 'wide', 'അരുണേ, പുതിയ ജോലിക്ക് പോകുന്ന മുൻ ജീവനക്കാരൻ വിവരങ്ങൾ പങ്കുവെച്ചു.'), ('V', 'V', 'സ്നേഹേ, കരാറിലെ കാലാവധി കഴിഞ്ഞാൽ പിന്നെ എന്ത് ചെയ്യും?'), ('A', 'A', 'NDA-യിൽ വ്യക്തമായ കാലയളവും നിയമപരമായ പരിഹാരങ്ങളും ഉണ്ടാകണം.'), ('V', 'wide', 'കൃത്യമായ വ്യവസ്ഥകൾ ഇല്ലെങ്കിൽ പിന്നീട് നടപടി എടുക്കാൻ ബുദ്ധിമുട്ടാണ്.')],
 'കാലാവധി വ്യക്തമാക്കാത്ത കരാർ\nനടപ്പിലാക്കാൻ പ്രയാസമാണ്', topics.CTAS['nda'][1], theme='faq',
 cap_ml='ജീവനക്കാർ കമ്പനി വിടുമ്പോൾ രഹസ്യസ്വഭാവം സൂക്ഷിക്കാൻ വ്യക്തമായ വ്യവസ്ഥകൾ അത്യാവശ്യമാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Clear duration clauses are essential when employees handle sensitive company information.',
 cap_mg='Employee exit cheythu kazhinjal NDA working ആകുമോ? ഇത് സ്റ്റാർട്ടപ്പ് നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
