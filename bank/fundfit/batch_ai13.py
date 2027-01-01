# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd099', 'profitable_shop', 'B', 'gym', 'ഈടില്ലാതെ ലോൺ ചോദിക്കും\nമുമ്പ് അറിഞ്ഞിരിക്കേണ്ടത്', [('A', 'wide', 'ജസ്റ്റിനേ, ഈടില്ലാതെ ലോൺ വേണമെന്ന് ബാങ്കിൽ ചെന്നു.'), ('V', 'V', 'റിയാ, ഉടൻ തന്നെ ലോൺ കിട്ടുമോ?'), ('A', 'A', 'സി.ജി.ടി.എം.എസ്.ഇ വഴി അപേക്ഷിക്കാം.'), ('V', 'wide', 'അംഗീകാരം നൽകുന്നത് ബാങ്കിന്റെ തീരുമാനമാണ്.')],
 'ലോൺ തീരുമാനം\nബാങ്കിന്റെ കയ്യിലാണ്.', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ഈടില്ലാത്ത ലോണുകൾക്കായി അപേക്ഷിക്കുമ്പോൾ ബാങ്ക് എന്തൊക്കെയാണ് പരിശോധിക്കുന്നത്? കമന്റ് ചെയ്യൂ.',
 cap_en='What does a bank check when applying for collateral-free loans? Comment below.',
 cap_mg='Eedillatha loanukalkkayi abpekshikkumbol bank enthokke yanu parisohikkunnathu? Comment cheyyoo.')

