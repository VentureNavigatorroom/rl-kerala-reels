# fp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd045', 'pre_revenue', 'B', 'metro', 'കടലാസിലെ വലിയ സംഖ്യകൾ വിനയാകും!', [('A', 'wide', 'കിരണേ, പ്രൊജക്ഷനിൽ വലിയ സംഖ്യകൾ കാണിച്ചാൽ ഫണ്ട് കിട്ടില്ലേ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, യാഥാർത്ഥ്യമല്ലാത്ത കണക്കുകൾ വിശ്വാസം കളയും.'), ('A', 'A', 'യാഥാർത്ഥ്യത്തോട് അടുത്ത പ്രൊജക്ഷൻ ആണോ വേണ്ടത്?'), ('V', 'wide', 'അതെ, നിലവിലെ സ്ഥിതിയോട് ചേർന്ന കണക്കുകളാണ് നല്ലത്.')],
 'യാഥാർത്ഥ്യമുള്ള കണക്ക്\nവിശ്വാസം കൂട്ടും', topics.CTAS['fp'][0], theme='new',
 cap_ml='വലിയ സംഖ്യകൾ പ്രൊജക്ഷനിൽ കാണിക്കുന്നത് തിരിച്ചടിയാകാം. യാഥാർത്ഥ്യത്തോട് അടുത്ത കണക്കുകളാണ് ഇൻവെസ്റ്റർമാർക്ക് പ്രിയം. നിങ്ങളുടെ കണക്കുകൾ പരിശോധിച്ചോ?',
 cap_en='Inflated projection numbers cause trust issues with investors. Keep your business assumptions realistic and grounded.',
 cap_mg='Valiya samkhyakal projection-il kaanikkunnathu thirichadiyaakam. Ngalude kanakkukal parishodhichoo?')

