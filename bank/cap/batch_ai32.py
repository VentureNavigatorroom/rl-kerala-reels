# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd264', 'pre_round', 'B', 'office', 'ആർക്കൊക്കെ എത്ര ഷെയർ എന്ന്\nകമ്പനിയുടെ ലിസ്റ്റിൽ ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ആർക്കൊക്കെ എത്ര ഓഹരികൾ ഉണ്ടെന്ന് അറിയാൻ കമ്പനിക്ക് സ്വന്തമായി ഒരു ലിസ്റ്റ് വേണം.'), ('V', 'V', 'നേഹ, അത് ക്യാപ് ടേബിൾ അല്ലേ?'), ('A', 'A', 'അതെ, സ്ഥാപകർക്കും നിക്ഷേപകർക്കും എത്ര വീതം ഉണ്ടെന്ന് അതിൽ കാണിക്കും.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായി വെച്ചില്ലെങ്കിൽ പിന്നീട് വലിയ പ്രശ്നം വരും.')],
 'കണക്കുകൾ വ്യക്തമായി\nസൂക്ഷിക്കുക രേഖകൾ\nകൃത്യമായിരിക്കണം', topics.CTAS['cap'][1], theme='faq',
 cap_ml='കമ്പനിയിലെ ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ കൃത്യമായി അറിയാൻ ക്യാപ് ടേബിൾ എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ.',
 cap_en='Learn how a cap table helps track shareholder details in a company.',
 cap_mg='Kompaniyile ohari udamakude vivarangal kuthyamayi ariyan cap table engane sahakkunnu ennu nokku.')

duo('ctd269', 'messy_shares', 'B', 'home', 'വാക്കുകൊടുത്ത ഓഹരികൾ രേഖകളിൽ\nവന്നിട്ടുണ്ടോ?', [('A', 'wide', 'അരുണേ, ആദ്യകാല സഹായികൾക്ക് വാക്കാൽ നൽകിയ ഓഹരികൾ വലിയ കുഴപ്പമാകും.'), ('V', 'V', 'സ്നേഹേ, അത് രേഖകളിൽ എഴുതി വെക്കണോ?'), ('A', 'A', 'ഉടൻ തന്നെ രേഖകളിൽ വരുത്തി ശരിയായ അനുമതി വാങ്ങണം.'), ('V', 'wide', 'ഇല്ലാത്തപക്ഷം നിക്ഷേപകർ പരിശോധിക്കുമ്പോൾ പണി കിട്ടും.')],
 'വാക്കുകൾ രേഖയാക്കുക\nകൂട്ടുകാരന് ഈ വിവരം അയച്ചു\nകൊടുക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ആദ്യകാല സഹായങ്ങൾക്ക് നൽകിയ ഓഹരി വാഗ്ദാനങ്ങൾ എങ്ങനെ രേഖപ്പെടുത്തണം?',
 cap_en='How should share promises made to early helpers be documented? Send this to a friend starting a business.',
 cap_mg='Aadyakala sahayangalku nalkiya ohari vagdanamgal engane rekhappaduthanam? Send this to a friend starting a business.')

