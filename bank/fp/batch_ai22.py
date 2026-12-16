# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd100', 'grant_application', 'B', 'rooftop', 'ഗ്രാന്റ് ഫോമിൽ പ്രൊജക്ഷൻ ചോദിക്കുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ വരുമാന വളർച്ച എങ്ങനെ കാണിക്കും?'), ('V', 'V', 'ആര്യേ, ഇൻവെസ്റ്റേഴ്സ് ചോദിക്കുന്നത് എന്താണ്?'), ('A', 'A', 'വരുമാന ഡ്രൈവർമാരും ചെലവുകളും എഴുതണം.'), ('V', 'wide', 'യഥാർത്ഥ കണക്കുകൾ മാത്രം നൽകുക.')],
 'ഗ്രാന്റ് പാനലിന് വേണം\nവ്യക്തമായ കണക്കുകൾ', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഗ്രാന്റ് അപേക്ഷകളിൽ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ നൽകേണ്ടി വരാറുണ്ട്. വരുമാന വളർച്ചയും ചെലവുകളും കൃത്യമായി വ്യക്തമാക്കുക.',
 cap_en='Grant panels look at your financial projections to understand your business growth and cost planning.',
 cap_mg='Grant applications-il financial projections add cheyyumpol revenue drivers and costs clear aayi kaanikkuka.')
