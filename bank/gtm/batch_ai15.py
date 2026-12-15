# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd107', 'd2c_launch', 'B', 'rooftop', 'എല്ലാ ചാനലിലും ഒരേസമയം പരസ്യം നൽകിയോ?', [('A', 'wide', 'ശ്യാമേ, തുടക്കത്തിൽ എല്ലാ ഇടത്തും പരസ്യം വേണ്ട.'), ('V', 'V', 'ആര്യേ, പിന്നെ ഏത് ചാനലാണ് ആദ്യം നോക്കേണ്ടത്?'), ('A', 'A', 'ഏറ്റവും ഫലപ്രദമായ ഒരു ചാനൽ മാത്രം പരീക്ഷിക്കുക.'), ('V', 'wide', 'ചെലവ് നോക്കി മുന്നോട്ട് പോവുക.')],
 'ഒരു ചാനൽ നോക്കാം\nവിജയം ഉറപ്പാക്കാം', topics.CTAS['gtm'][0], theme='new',
 cap_ml='എല്ലാ ചാനലിലും ഒരേസമയം പണം മുടക്കാതെ, ഏറ്റവും ഫലം തരുന്ന ഒരു ചാനൽ മാത്രം ആദ്യം തിരഞ്ഞെടുത്ത് പരീക്ഷിക്കുക.',
 cap_en='Instead of spending on all channels at once, test and focus on one main channel that works best for you.',
 cap_mg='Ella channelilum orusamayam panam mudakkathe, etravum phalam tharum oru channel mathram theraneduthu parikshikkuka.')
