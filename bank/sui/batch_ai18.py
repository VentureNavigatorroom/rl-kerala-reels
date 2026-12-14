# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud149', 'investor_ready', 'B', 'office', 'ടേൺഓവർ കൂടിയാൽ ഡി.പി.ഐ.ഐ.ടി പോകുമോ?', [('A', 'wide', 'രാഹുലേ, ഈ വർഷം നമ്മുടെ ടേൺഓവർ ഇരട്ടിയായി.'), ('V', 'V', 'നേഹ, വിൽപ്പന കൂടിയാൽ അംഗീകാരം റദ്ദാകുമോ?'), ('A', 'A', 'ഇരുനൂറ് കോടി കടന്നാൽ അംഗീകാരം പോകും.'), ('V', 'wide', 'പരിധി പാലിച്ചില്ലെങ്കിൽ നഷ്ടമാകും.')],
 'വരുമാന പരിധി\nശ്രദ്ധിക്കണം എപ്പോഴും', topics.CTAS['sui'][0], theme='faq',
 cap_ml='ഏതെങ്കിലും വർഷം ടേൺഓവർ നിശ്ചിത കോടി പരിധി കടന്നാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരം നഷ്ടമാകും.',
 cap_en='If your annual turnover crosses the maximum limit, your startup recognition will be affected.',
 cap_mg='Turnover limit cross ആയാൽ DPIIT recognition cancel ஆகும்.')
