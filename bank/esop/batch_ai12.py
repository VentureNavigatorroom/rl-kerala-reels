# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd147', 'key_hire', 'A', 'rooftop', 'കമ്പനി ബോർഡ് മീറ്റിംഗിൽ മാത്രം\nപാസാക്കിയാൽ പോരേ', [('A', 'wide', 'ശ്യാമേ, കമ്പനി ബോർഡ് മീറ്റിംഗിൽ തീരുമാനിച്ചാൽ ഓപ്ഷൻ കൊടുക്കാമോ?'), ('V', 'V', 'ആര്യേ, ബോർഡ് തീരുമാനം മാത്രം പോരല്ലോ?'), ('A', 'A', 'കമ്പനി നിയമപ്രകാരം പ്രത്യേക റെസല്യൂഷൻ വേണം.'), ('V', 'wide', 'ഷെയർഹോൾഡേഴ്സിന്റെ പ്രത്യേക റെസല്യൂഷൻ നിർബന്ധമാണ്.')],
 'നിയമം പാലിക്കൂ\nതീരുമാനം ഉറപ്പാക്കൂ', topics.CTAS['esop'][0], theme='faq',
 cap_ml='കമ്പനി ബോർഡ് മീറ്റിംഗിൽ മാത്രം പാസാക്കിയാൽ ഓപ്ഷൻ കൊടുക്കാൻ ആകുമോ? കമ്പനി നിയമപ്രകാരം ഷെയർഹോൾഡേഴ്സിന്റെ പ്രത്യേക റെസല്യൂഷൻ നിർബന്ധമാണ്.',
 cap_en='Just a board meeting decision is not enough to issue options under the Companies Act.',
 cap_mg='Company board meeting-il mathram paasakkiyaal option kodukkan aakumo? Shareholders-ude special resolution nirbandhamaan.')
