# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd064', 'proprietor_pg', 'B', 'office', 'കടയുടെ പാനും ബാങ്കും വേറെ പേരിൽ', [('A', 'wide', 'രാഹുലേ, പേര് മാറിപ്പോയാൽ പണം കുടുങ്ങും.'), ('V', 'V', 'നേഹ, എന്റെ പേരിൽ തന്നെയല്ലേ അക്കൗണ്ട്?'), ('A', 'A', 'പാനും ബാങ്കും ഒരേ പേരിൽ വേണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ തടസ്സമില്ല.')],
 'പേര് ഒന്നുതന്നെയാകണം\nപണമിടപാട് സുരക്ഷിതം', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്വേയ്ക്കായി അപേക്ഷിക്കുമ്പോൾ പേര് ഒരേപോലെ ആയിരിക്കണം. അല്ലെങ്കിൽ അനുമതി വൈകും. നിങ്ങളുടെ രേഖകൾ പരിശോധിക്കൂ.',
 cap_en='Keep the name matching across your PAN, bank account, and registration to avoid payment gateway delays. Check your records today.',
 cap_mg='Online payment gateway-kku application kodukkumbol per orupole ayirikanam. Enkil anumathi vayikum. Ningalude rekhakal parisodhikuu.')
