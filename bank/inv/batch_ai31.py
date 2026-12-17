# inv: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vt175', 'angel', 'B', 'classroom', '3 കാര്യം: ടേം ഷീറ്റ് ഒപ്പിട്ട ശേഷം', [('A', 'wide', 'ആദർശേ, ടേം ഷീറ്റ് ഒപ്പിട്ട് തുടങ്ങി. അടുത്ത ഘട്ടം എന്താണ്?'), ('V', 'V', 'നിമ്മീ, കൃത്യമായ ക്രമം തെറ്റിയാൽ പണം വരുമോ?'), ('A', 'A', 'ടേം ഷീറ്റിന് ശേഷം ഷെയർ സബ്\u200cസ്\u200cക്രിപ്\u200cഷൻ അഗ്രിമെന്റ് (SSA) ഒപ്പിക്കണം. അതിനു ശേഷം പണം. 60 ദിവസത്തിനുള്ളിൽ ഓഹരി അലോട്ട് ചെയ്യാം.'), ('V', 'wide', 'ക്രമം തെറ്റിയാൽ, നിക്ഷേപം റദ്ദാക്കാനും പറ്റും.')],
 'ടേം ഷീറ്റ് -> SSA ->\nഅലോട്ട്മെന്റ്', topics.CTAS['inv'][1], theme='tip',
 cap_ml='Term sheet signing is just the start. Next is SSA, then allotment within 60 days. Get the sequence right. What stage are you at?',
 cap_en='Term sheet signing is just the start. Next is SSA, then allotment within 60 days. Get the sequence right. What stage are you at?',
 cap_mg='Term sheet signing is just the start. Next is SSA, then allotment within 60 days. Get the sequence right. What stage are you at?')
