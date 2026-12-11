# fp: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd068', 'investor_pitch', 'B', 'office', '3 വർഷം, മാസം തോറും കണക്കു?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ചോദിച്ചു, പ്രൊജക്ഷൻ കാണിക്കണം.'), ('V', 'V', 'നേഹ, എങ്ങനെ തുടങ്ങണം, ഏത് വിവരങ്ങൾ?'), ('A', 'A', 'വാസ്തവം മാത്രം, 1‑ആം വർഷം മാസം തോറും വരുമാനം, ചെലവ്, ബ്രേക്ക്‑ഇവൻ.'), ('V', 'wide', 'സത്യം മാത്രം വിശ്വാസം കൂട്ടും.')],
 'വാസ്തവം മാത്രം വിശ്വാസം\nഅധികം കണക്കുകൾ വിശ്വാസം തകർക്കും', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്ററുടെ ചോദ്യം പ്രൊജക്ഷൻ. സത്യമായ സംഖ്യകൾ മാത്രം ഉൾപ്പെടുത്തൂ. ഇത് നിങ്ങളെ സഹായിച്ചതോ?',
 cap_en='Investors ask for realistic projections. Include only true numbers. Did this help you?',
 cap_mg='Investorude chodhyam projection. Sathyamaaya sankhyaakal maathram include cheyyu. Ith help cheytho?')
