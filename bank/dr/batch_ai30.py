# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd179', 'investor_asked', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ലിങ്ക്\nചോദിച്ചു. എവിടെ വെക്കും?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചു. എവിടെ വെക്കും?'), ('V', 'V', 'ആര്യേ, ഗൂഗിൾ ഡ്രൈവിലിട്ടാൽ പോരെ?'), ('A', 'A', 'സുരക്ഷിതമായ ഓൺലൈൻ ഫോൾഡർ വേണം.'), ('V', 'wide', 'ആക്സസ് കൺട്രോൾ ഉള്ള പ്ലാറ്റ്ഫോം ഉപയോഗിക്കുക.')],
 'സുരക്ഷിതമായി സൂക്ഷിക്കൂ\nവിവരങ്ങൾ ചോരാതെ.', topics.CTAS['dr'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചാൽ എവിടെയാണ് സൂക്ഷിക്കേണ്ടത്? സുരക്ഷിതമായ ഫോൾഡർ ഉപയോഗിക്കുന്നത് എങ്ങനെ?',
 cap_en='Where should you keep the data room link when an investor asks? How to use secure folders?',
 cap_mg='Investor data room link chodichal evide aanu sookshikkendathu? Surakshithaaya folder upayogikkunnathu engane?')
