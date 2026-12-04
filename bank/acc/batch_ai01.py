# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('acd020', 'small_trader_acc', 'A', 'rooftop', 'GSTR-1 തെറ്റിയാൽ\n3B-യിൽ മാറ്റാൻ പറ്റില്ലേ?', [('A', 'wide', 'ശ്യാമേ, GSTR-1-ൽ കൊടുത്ത തുക 3B-യിൽ മാറ്റി എഴുതാൻ നോക്കിയിട്ട് പറ്റുന്നില്ല.'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ 1-ലെ തുക 3B-യിൽ ലോക്ക് ആയിട്ടാണ് വരുക.'), ('A', 'A', 'അപ്പോ അത് എങ്ങനെ ശരിയാക്കും?'), ('V', 'wide', '3B ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് GSTR-1A വഴി തിരുത്തണം.')],
 'GSTR-1A വഴി\nതെറ്റുകൾ തിരുത്തൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='GSTR-1-ൽ നൽകുന്ന സെയിൽസ് വിവരങ്ങൾ GSTR-3B-യിൽ ലോക്ക് ആയിട്ടാണ് വരുക. തെറ്റുകൾ ഉണ്ടെങ്കിൽ 3B-ക്ക് മുമ്പ് GSTR-1A ഉപയോഗിച്ച് തിരുത്താം. കൃത്യമായ അക്കൗണ്ടിംഗ് രീതികൾ പാലിക്കൂ. അടുത്തതായി എന്താണ് അറിയേണ്ടത്?',
 cap_en='Figures from GSTR-1 automatically lock inside GSTR-3B. If you need to make changes, use GSTR-1A before submitting 3B. Stay updated with tax rules. Have you checked your returns this month?',
 cap_mg='GSTR-1 figures 3B-il lock aakam. Thettukal ullathetrapol GSTR-1A vazhi thiruthukayenam. Clear all doubts now?')
