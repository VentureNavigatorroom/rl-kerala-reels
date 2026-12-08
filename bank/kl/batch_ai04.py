# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('lcd030', 'town_business', 'A', 'gym', 'പ്രൊഫഷണൽ ടാക്സ് ആർക്കാണ് ബാധകം?', [('A', 'wide', 'ജസ്റ്റിനേ, ശമ്പളത്തിൽ നിന്ന് തുക കുറച്ചു.'), ('V', 'V', 'റിയാ, ഇത് ഏത് ടാക്സ് ആണ്?'), ('A', 'A', 'തദ്ദേശ സ്ഥാപനം പിരിക്കുന്നതാണ്.'), ('V', 'wide', 'ഉടമസ്ഥൻ പിടിച്ച് അടയ്ക്കണം.')],
 'തദ്ദേശ സ്ഥാപനത്തിൽ\nതുക അടയ്ക്കുക', topics.CTAS['kl'][0], theme='crm',
 cap_ml='പ്രൊഫഷണൽ ടാക്സ് സ്ഥാപന ഉടമ പിടിച്ചു തദ്ദേശ സ്ഥാപനത്തിന് നൽകണം.',
 cap_en='Professional tax is deducted by the employer for the local body.',
 cap_mg='Professional tax sthapana udama pidichu local bodykku nalkanam.')
