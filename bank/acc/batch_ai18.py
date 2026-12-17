# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd085', 'new_company_acc', 'A', 'metro', 'GSTR-1 ലെ തെറ്റ് 3B-യെ ബാധിക്കുമോ?', [('A', 'wide', 'കിരണേ, സെയിൽസ് ബില്ലുകൾ ചേർത്തപ്പോൾ ചെറിയൊരു തെറ്റ് വന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് GSTR-3B ഫയൽ ചെയ്യുമ്പോൾ പ്രശ്നമാകുമോ?'), ('A', 'A', 'GSTR-1 ലെ വിവരങ്ങൾ ഇപ്പോൾ 3B-യിൽ ലോക്ക് ആയി വരും.'), ('V', 'wide', 'അതുകൊണ്ട് GSTR-1A വഴി അത് തിരുത്തേണ്ടി വരും.')],
 'തെറ്റുകൾ തിരുത്താൻ\nGSTR-1A നോക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി സെയിൽസ് കണക്കുകൾ നൽകുന്ന GSTR-1 ലെ വിവരങ്ങൾ 3B-യിലേക്ക് ലോക്ക് ആയി വരുന്നുണ്ട്. തെറ്റുകൾ ഉണ്ടെങ്കിൽ ഉടൻ തിരുത്തുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Sales figures in GSTR-1 now lock into 3B. Fix any errors early using GSTR-1A. Send this to your business friends.',
 cap_mg='GST sales details GSTR-1-il ninnu 3B-yil lock aakum. thettukal undenkil pettennu thirutthuka. ithu ningalude business friends-kku ayachu kodukku.')
