# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd048', 'first_customers', 'B', 'beach', 'ഇൻവെസ്റ്റർമാർ ചോദിക്കുന്ന പ്രധാന രേഖ', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് പ്ലാൻ മാത്രം കൊടുത്തു നോക്കി.'), ('V', 'V', 'ദിവ്യേ, ജി.ടി.എം. പ്ലാൻ എവിടെ എന്ന് ചോദിച്ചു.'), ('A', 'A', 'ആദ്യ കസ്റ്റമറും ചാനലും അതിൽ വേണം.'), ('V', 'wide', 'റിപ്പോർട്ടിൽ ജി.ടി.എം. സ്ലൈഡ് നിർബന്ധമാണ്.')],
 'പ്രിജക്ട് റിപ്പോർട്ടിൽ\nജി.ടി.എം. ചേർക്കൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ബാങ്കുകളും ഇൻവെസ്റ്റർമാരും പ്രൊജക്ട് റിപ്പോർട്ടിൽ ജി.ടി.എം. പ്ലാൻ നോക്കാറുണ്ട്. നിങ്ങളുടെ പ്ലാനിൽ ഇത് ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ?',
 cap_en='Banks and investors always look for a GTM plan in project reports. Is this section included in your deck?',
 cap_mg='Bankukalum investorsum project reportil GTM plan nokkaaruundu. Ningalude planil ithu ulppeduthittundo?')

