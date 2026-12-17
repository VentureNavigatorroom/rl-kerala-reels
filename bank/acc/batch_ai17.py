# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd082', 'small_trader_acc', 'B', 'gym', '2025-ലെ GST നിരക്കുകൾ മാറി', [('A', 'wide', 'ജസ്റ്റിനേ, ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിൽ ഇപ്പോഴും പഴയ നിരക്കേയ്ക്കാ. 2025-ൽ മാറ്റം ഉണ്ടായില്ലേ?'), ('V', 'V', 'റിയാ, അതെ. 22 സെപ്റ്റംബർ 2025-ന് നിരക്കുകൾ മാറി.'), ('A', 'A', '5%, 18%, 40%. ചില സാധനങ്ങൾക്ക് മാത്രം 40%.'), ('V', 'wide', 'സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റ് ചെയ്തോ? പുതിയ നിരക്കുകൾ നോക്കി ബിൽ കൂട്ടണം.')],
 'പുതിയ നിരക്ക്\nസോഫ്റ്റ്\u200cവെയറിൽ', topics.CTAS['acc'][1], theme='new',
 cap_ml='22 സെപ്റ്റംബർ 2025-ന് GST നിരക്കുകൾ മാറി. പുതിയ നിരക്കുകൾ: 5%, 18%, 40%. ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റ് ചെയ്യണം. നിങ്ങളുടെ സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റ് ചെയ്തുവോ?',
 cap_en='GST rates changed on 22 Sep 2025. New rates are 5%, 18%, and 40%. Update your billing software to reflect new rates. Did you update your software?',
 cap_mg='22 Sep 2025-ku GST rates maari. Puthiya rates: 5%, 18%, 40%. Billing software update cheyyanam. Ninguude software update cheythu vazhichu?')

