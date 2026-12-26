# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd073', 'apprentice_trade', 'A', 'rooftop', 'അപ്രന്റിസിനെ വെക്കുമ്പോൾ\nസർക്കാറിന്റെ സഹായം', [('A', 'wide', 'ശ്യാമേ, അപ്രന്റിസിനെ എടുത്തു, എന്നാൽ സർക്കാർ സഹായം കിട്ടുമോ?'), ('V', 'V', 'ആര്യേ, പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്താൽ സഹായം കിട്ടുമോ?'), ('A', 'A', 'സർക്കാർ സഹായം നേരിട്ട് അപ്രന്റിസിന് ലഭിക്കും.'), ('V', 'wide', 'പോർട്ടൽ വഴി കരാർ ഉണ്ടാക്കുക.')],
 'അപ്രന്റിസ് നിയമനം കൃത്യമായി\nചെയ്യുക. പോർട്ടൽ വഴി രജിസ്റ്റർ\nചെയ്യാം.', topics.CTAS['intern'][1], theme='new',
 cap_ml='അപ്രന്റിസ് നിയമനവും സർക്കാർ സഹായവും എങ്ങനെ ലഭിക്കും എന്ന് അറിയുക.',
 cap_en='How apprenticeship works and direct support details.',
 cap_mg='Apprentice niyamavum sahavum eppol labhikkum. APPRENTICE ennu comment cheyoo.')
