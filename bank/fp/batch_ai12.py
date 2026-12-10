# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd064', 'bank_loan', 'B', 'library', 'ലോൺ ഫയലിൽ പ്രൊജക്ഷൻ ഇല്ല.\nബാങ്ക് മാനേജർ\nമടക്കി അയച്ചു.', [('A', 'wide', 'അനൂപേ, ലോണിനായി പ്രൊജക്ഷൻ കൊടുത്തപ്പോൾ മാനേജർ തടഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ മാസവും ഒരേ വരുമാനം കാണിച്ചാൽ ശരിയാകുമോ?'), ('A', 'A', 'വരുമാന ഡ്രൈവറും ചെലവുകളും കൃത്യമായി വേണം.'), ('V', 'wide', 'ബാങ്കുകൾക്ക് പ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണ്.')],
 'കൃത്യമായ കണക്കുകൾ നൽകിയാൽ\nലോൺ നടപടികൾ എളുപ്പമാകും.', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ബാങ്കുകളിൽ നിന്നും ലോൺ ലഭിക്കാൻ കൃത്യമായ പ്രോജക്ട് റിപ്പോർട്ടും പ്രൊജക്ഷനും വേണം. ബാങ്ക് ലോണിനായി അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?',
 cap_en='Banks ask for proper project reports and financial projections for loans. What details do you include in your loan application?',
 cap_mg='Bank loan kittan project report engane prepare cheyyum? Orukkamulla sthalathu ithu chodyam cheyyuka.')

duo('fpd065', 'early_revenue', 'A', 'home', 'വരുമാനം ഇല്ലെന്ന്\nപറഞ്ഞ് ഇൻവെസ്റ്റർ\nപിച്ച് തള്ളി.', [('A', 'wide', 'അരുണേ, വരുമാനം വരാത്ത സ്റ്റാർട്ടപ്പിന് പ്രൊജക്ഷൻ എന്തിന്?'), ('V', 'V', 'സ്നേഹേ, ഭാവിയിലെ വളർച്ച എങ്ങനെ കണക്കാക്കും?'), ('A', 'A', 'ഉപഭോക്താക്കളുടെ വളർച്ചയും വിലയും കണക്കിലെടുക്കണം.'), ('V', 'wide', 'യഥാർത്ഥ ട്രാക്ഷനുമായി ബന്ധപ്പെടുത്തുക.')],
 'വരുമാനമില്ലെങ്കിലും കണക്കുകൾ\nകൃത്യമായി അവതരിപ്പിക്കുക.', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ആദ്യകാല വരുമാനമില്ലാത്ത ബിസിനസുകൾക്കും ഭാവി പ്രൊജക്ഷൻ ആവശ്യമാണ്. കസ്റ്റമർ ഗ്രോത്ത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?',
 cap_en='Even with early revenue, realistic projections tied to customer growth are important for startups.',
 cap_mg='Early revenue illatha samayathu projections engane prepare cheyyanam?')
