# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd171', 'partner_exit', 'B', 'rooftop', 'പാർട്ണർ പിരിഞ്ഞുപോകുമ്പോൾ കമ്പനി\nമൂല്യം നോക്കണോ?', [('A', 'wide', 'ശ്യാമേ, പഴയൊരു പാർട്ണർ ബിസിനസിൽ നിന്ന് ഇറങ്ങിപ്പോയി.'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ കണക്കുകൾ എങ്ങനെ തീർപ്പാക്കും?'), ('A', 'A', 'ഓഹരി മാറ്റങ്ങൾക്കും പുറത്തുപോക്കിനും മൂല്യം നിർണ്ണയിക്കണം.'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ കൃത്യമായ രേഖകൾ വേണം.')],
 'ഇറങ്ങിപ്പോകുമ്പോൾ കണക്കുകൾ\nവ്യക്തമായി തീർക്കുക', topics.CTAS['val'][0], theme='crm',
 cap_ml='ബിസിനസിൽ നിന്ന് പാർട്ണർ പിരിഞ്ഞുപോകുമ്പോൾ എന്തുകൊണ്ട് വാല്യുവേഷൻ പ്രധാനമാകുന്നു?',
 cap_en='Why does valuation matter when a partner exits the business?',
 cap_mg='Business-il ninnu partner pirinjupokumbol enthukondu valuation pradhanamakunnu?')
