# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnt076', 'pivot_point', 'A', 'rooftop', '3 കാര്യം:\nടെസ്റ്റ് പാളിയാൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ശ്യാമേ, ടെസ്റ്റ് പാളിയാൽ ബിസിനസ് പൂട്ടണോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, മാറ്റങ്ങൾ വരുത്താം.'), ('A', 'A', 'തുടരുക, ഒരു കാര്യം മാറ്റുക, അല്ലെങ്കിൽ പിവറ്റ് ചെയ്യുക.'), ('V', 'wide', 'പിവറ്റ് എന്നാൽ കസ്റ്റമറെയോ പ്രശ്നത്തെയോ മാറ്റുകയാണ്.')],
 'ടെസ്റ്റ് പാളിയാൽ\nഎല്ലാം മാറ്റേണ്ടതില്ല', topics.CTAS['lean'][0], theme='tip',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ബിസിനസ് മാറ്റേണ്ട രീതികൾ അറിയാം.',
 cap_en='What to do when a test fails: continue, change one thing, or pivot.',
 cap_mg='Test parajayappettal business mathenda reethikal ariyam.')
