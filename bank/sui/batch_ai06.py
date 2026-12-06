# sui: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud092', 'investor_ready', 'B', 'metro', 'ടാക്സ് ഹോളിഡേ ഓട്ടോമാറ്റിക്കല്ല.\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'കിരണേ, DPIIT കിട്ടി. ടാക്സ് ഹോളിഡേ കിട്ടണമെന്ന് വിചാരിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, മൂന്ന് വർഷം 100% ലാഭം ടാക്സ് കിട്ടില്ലല്ലോ?'), ('A', 'A', 'അല്ല, അത് വേറേ അപേക്ഷയാണ്. ബോർഡ് നോക്കണം.'), ('V', 'wide', 'DPIIT മാത്രം മതിയല്ല, വേറേ ഫോം അടയ്ക്കണം.')],
 'DPIIT മാത്രം മതിയല്ല,\nവേറേ ഫോം.', topics.CTAS['sui'][1], theme='faq',
 cap_ml='DPIIT അംഗീകാരത്തിൽ നിന്ന് ടാക്സ് ഹോളിഡേ ഓട്ടോമാറ്റിക്കായി കിട്ടുന്നില്ല. അതിനായി വേറേ അപേക്ഷ സമർപ്പിക്കണം. എനിക്ക് സഹായിക്കണോ?',
 cap_en='Tax holiday is not automatic with DPIIT recognition. You must apply separately for it. Can I help you?',
 cap_mg='DPIIT recognition il tax holiday automatic okkannu. Vecha apply cheyakkaan bekkam. Enikku help cheyakkaan?')
