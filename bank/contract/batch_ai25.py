# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd151', 'unpaid_dues', 'B', 'metro', 'പകുതി പണി കഴിഞ്ഞു.', [('A', 'wide', 'കിരണേ, പകുതി ജോലി ചെയ്ത ശേഷം പണം കിട്ടിയില്ല.'), ('V', 'V', 'അഞ്ജലീ, എന്തുകൊണ്ടാണ് ഇങ്ങനെ സംഭവിക്കുന്നത്?'), ('A', 'A', 'പേയ്മെന്റ് ടേംസ് കരാറിൽ കൃത്യമായില്ല.'), ('V', 'wide', 'വ്യക്തമായ ഘട്ടങ്ങൾ പണം തടയില്ല.')],
 'കൃത്യമായ ടേംസ്\nതടയും പണനഷ്ടം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='പണമിടപാടുകളും പേയ്മെന്റ് ടേംസും കരാറിൽ കൃത്യമായി ഉൾപ്പെടുത്തണം. ഈ വിഷയത്തിൽ നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Payment terms must be clearly defined in agreements to avoid delays. Comment your thoughts below.',
 cap_mg='Payment terms kararil krithyamaayi ulppaduthanam. Comment your thoughts below.')

duo('kcd153', 'client_deal', 'A', 'office', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ കരാർ വേണം.', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർമാർ പ്രധാന കരാറുകൾ പരിശോധിക്കും.'), ('V', 'V', 'നേഹ, ഇത് ഡ്യൂ ഡിലിജൻസ് സമയത്താണ്.'), ('A', 'A', 'എല്ലാ കരാറുകളും ഒട്ടിച്ച് സൂക്ഷിക്കണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ നിക്ഷേപങ്ങൾ എളുപ്പമാക്കും.')],
 'രേഖകൾ സൂക്ഷിക്കൂ\nവളർച്ചയ്ക്ക് വേണ്ടി', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിക്ഷേപകർ ഡ്യൂ ഡിലിജൻസ് വേളയിൽ പ്രധാന കരാറുകൾ പരിശോധിക്കും. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Investors check key customer and vendor contracts during due diligence. Comment your thoughts below.',
 cap_mg='Investors check key customer and vendor contracts during due diligence. Comment your thoughts below.')
