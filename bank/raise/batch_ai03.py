# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd035', 'preseed_mvp', 'A', 'office', 'ആദ്യം ഐഡിയ, പിന്നെ പ്രൊട്ടോടൈപ്പ്?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ ഫണ്ട് ചോദിക്കുമ്പോൾ എന്താണ് നിങ്ങളുടെ കൈയിൽ ഉള്ളത്?'), ('V', 'V', 'നേഹ, ആപ്പ് ഉണ്ടോ, അതോ വെറുമൊരു ഐഡിയ മാത്രമാണോ?'), ('A', 'A', 'പ്രൊട്ടോടൈപ്പിൽ നിന്ന് പ്രൊഡക്റ്റിലേക്ക് എത്തുന്ന ഘട്ടമാണ് പ്രീ സീഡ്.'), ('V', 'wide', 'കൃത്യമായ ഒരു എംവിപി ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ എളുപ്പമാണ്.')],
 'എംവിപി ഉറപ്പാക്കൂ\nഇൻവെസ്റ്ററെ കാണൂ', topics.CTAS['raise'][0], theme='crm',
 cap_ml='ഐഡിയ ഘട്ടത്തിൽ ഫണ്ട് തേടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important points when raising funds at the idea stage. Send this to a friend.',
 cap_mg='Idea stage fund raising tips. Send this to a friend.')
