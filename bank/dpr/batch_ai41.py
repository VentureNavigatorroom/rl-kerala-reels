# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('dpd366', 'expansion', 'A', 'classroom', 'ബിസിനസ് വിപുലീകരണത്തിന് ഡി.പി.ആർ\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'ആദർശേ, രണ്ടാമത്തെ യൂണിറ്റ് തുടങ്ങാൻ ബാങ്കിനെ സമീപിച്ചു.'), ('V', 'V', 'നിമ്മീ, മുൻപത്തെ കണക്കുകളും പുതിയ പ്രൊജക്ട് റിപ്പോർട്ടും ചോദിക്കുന്നു.'), ('A', 'A', 'വരുമാനവും ചെലവും കൃത്യമായി കാണിക്കുന്ന റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ നൽകൂ\nബിസിനസ് വളർത്താൻ', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബിസിനസ് വിപുലീകരണ സമയത്ത് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുന്നത് എങ്ങനെ? കമന്റ് ചെയ്യൂ.',
 cap_en='How to prepare a project report for business expansion? Share your questions in the comments.',
 cap_mg='Business expansion samayathu project report theerakkunnathu engane? Comment cheyyoo.')
