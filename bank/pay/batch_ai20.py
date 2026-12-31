# pay: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd100', 'salary_split', 'B', 'gym', 'അലവൻസ്\u202f50%\u202fമുകളില്\u200d\u202fശമ്പളത്തില്\u200d?', [('A', 'wide', 'ജസ്റ്റിനേ, അലവൻസ്\u202fശമ്പളത്തില്\u200d\u202f50%\u202fകൂടിയാല്\u200d\u202fഎന്ത്?'), ('V', 'V', 'റിയാ, എന്ത്\u202fചെയ്യണം?'), ('A', 'A', 'അലവൻസ്\u202f50%\u202fമുകളിലേക്ക്\u202fവെച്ചാല്\u200d\u202fവേതനമായി\u202fകണക്കാക്കണം.'), ('V', 'wide', 'അലവൻസ്\u202fവേതനത്തിൽ\u202fഉൾപ്പെടുത്തുക\u202fപറയാം.')],
 'അലവൻസ്\u202fവേതന\u202fകണക്കിൽ\u202fപെടുത്തുക\nപിഴവുകൾ\u202fതടയാം', topics.CTAS['pay'][1], theme='faq',
 cap_ml='അലവൻസ് ശമ്പളത്തിൽ 50%‑ക്ക് മേലായി വരുമ്പോൾ എന്തു ചെയ്യണം? അത് മുഴുവൻ വേതനത്തിൽ ഉൾപ്പെടുത്തണം. നിങ്ങൾക്ക് ഇതിൽ സംശയമുണ്ടോ?',
 cap_en='What should you do when an allowance exceeds 50% of salary? Include it fully in the wage. Any doubts?',
 cap_mg='Allowance salary 50% mukal aanel enth cheyyanam? Full wage il include cheyyuka. Doubt undo?')

duo('pyt101', 'salary_split', 'A', 'classroom', '3 കാര്യം: പേറോൾ\u202fകണക്കു\u202fപോയിന്റുകൾ', [('A', 'wide', 'ആദർശേ, പേറോൾ\u202fകണക്കു\u202fമുഴുവൻ\u202fപിഴവുകൾ\u202fതടയൂ?'), ('V', 'V', 'നിമ്മീ, എന്ത്\u202fമൂല്യങ്ങൾ\u202fവെക്കണം?'), ('A', 'A', 'വേതന\u202fപരിധി,\u202fESIC\u202fവിതരണം,\u202fEPF\u202fവിതരണം\u202fമൂന്നു\u202fപോയിന്റുകൾ\u202fഓർമ്മിക്കുക.'), ('V', 'wide', 'ഇവ\u202fപാലിച്ചാൽ\u202fപിഴ\u202fതെറ്റില്ല.')],
 'വേതന\u202fപരിധി\u202fപരിശോധിക്കുക\nESIC\u202fEPF\u202fവിതരണം\u202fപാലിക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='പേറോൾ കണക്കിടുമ്പോൾ മൂന്ന് പ്രധാന പോയിന്റുകൾ മറക്കരുത്: വേതനപരിധി, ESIC, EPF. ഇവ പാലിച്ചാൽ പിഴ വരില്ല. നിങ്ങൾക്ക് ഇതിൽ സംശയമുണ്ടോ?',
 cap_en='When doing payroll, remember three key points: salary ceiling, ESIC, EPF. Following them avoids penalties. Any questions?',
 cap_mg='Payroll cheyyumbol moonu points marakkaruthu: salary ceiling, ESIC, EPF. Follow cheyyal penalty varilla. Question undo?')

