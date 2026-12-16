# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpt114', 'bank_loan', 'B', 'office', '3 കാര്യം: ലോണിന് പ്രൊജക്ഷൻ വെക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്കുകൾ നിർബന്ധമാണ്.'), ('V', 'V', 'നേഹ, വരുമാന ഡ്രൈവറുകൾ കൃത്യമായി എടുത്തു പറയുക.'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങൾ കൂടെ ചേർക്കുക.'), ('V', 'wide', 'ബാങ്കിന് ആവശ്യമായ പ്രൊജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കുക.')],
 'കൃത്യമായ പ്രൊജക്ഷൻ നൽകുക\nലോൺ വേഗത്തിലാക്കാം', topics.CTAS['fp'][1], theme='tip',
 cap_ml='ബാങ്ക് ലോണിനായി ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്കുകൾ നൽകുക. നിങ്ങളുടെ സംരംഭത്തിനായി ഇത് ഇന്ന് തന്നെ പരിശോധിക്കൂ.',
 cap_en='3 things to keep in mind when preparing financial projections for a bank loan. Provide month-by-month figures for year one. Check this for your venture today.',
 cap_mg='Bank loan kku financial projection thayarakkumbol sradhikkenda 3 karyangal. First year month by month figures kodukkuka. Ningalude venturenu ithu check cheyyu.')

