# hacks: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkt068', 'freelancer', 'B', 'metro', '3 കാര്യം: എൻക്വയറി മറുപടി\nവേഗത്തിലാക്കാം', [('A', 'wide', 'കിരണേ, മെസ്സേജ് വന്നു, മറുപടി വൈകുന്നു, അവസരം പോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, എങ്ങനെ വേഗത്തിലാക്കാം?'), ('A', 'A', '1. റിക്യൂസ്റ്റ് ക്ലയർ ആക്കൂ. 2. ടെമ്പ്ലേറ്റ് തയ്യാറാക്കൂ. 3. ഒന്നാം മണിക്കൂറിൽ മറുപടി നൽകൂ.'), ('V', 'wide', 'വേഗത്തിൽ മറുപടി, കൂടുതൽ വിജയം.')],
 'ഒന്നാം മണിക്കൂറിൽ മറുപടി\nകൂടുതൽ വിജയം', topics.CTAS['hacks'][0], theme='tip',
 cap_ml='ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം കാണിക്കുന്നത്: ഒന്നാം മണിക്കൂറിൽ മറുപടി നൽകുന്നവർ 7 മടങ്ങ് കൂടുതൽ വിജയിക്കുന്നു. ഈ 3 ടിപ്പ് ശ്രദ്ധിക്കൂ. നിങ്ങളുടെ മറുപടി സമയം എത്ര?',
 cap_en='Harvard Business Review study shows replying within the first hour makes you 7 times more likely to succeed. Try these 3 tips. How fast do you reply?',
 cap_mg='Harvard study says 1-hour reply is 7x better. Try these 3 tips. How fast is your reply time?')

