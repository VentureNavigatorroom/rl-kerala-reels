# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd031', 'dev_for_equity', 'B', 'office', 'ഷെയർ കൊടുത്തു പക്ഷെ കോഡ് എവിടെ?', [('A', 'wide', 'രാഹുലേ, ആപ്പിന് പകുതി ഷെയർ എഴുതി കൊടുത്തു.'), ('V', 'V', 'നേഹ, ഡെവലപ്പർ കോഡ് തരാതെ മുങ്ങി.'), ('A', 'A', 'ഗിറ്റ്ഹബ്ബും ഡൊമെയ്നും അവന്റെ പേരിൽ തന്നെ.'), ('V', 'wide', 'കമ്പനിയുടെ പേരിൽ അക്കൗണ്ടുകൾ ആദ്യം വേണം.')],
 'അക്കൗണ്ടുകൾ നമ്മുടെ പേരിൽ.\nഇല്ലെങ്കിൽ പണി പാളും.', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കും മുൻപ് ഡിജിറ്റൽ അക്കൗണ്ടുകൾ ആരുടെ പേരിലാണെന്ന് നോക്കൂ. കമ്പനിയുടെ പേരിൽ അക്കൗണ്ടുകൾ ഇല്ലാത്തത് വലിയ കുഴപ്പമാകും. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check whose name the digital accounts are in before giving shares to a developer. Not having accounts in the company name creates major issues. Send this information to your friends.',
 cap_mg='ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കും മുൻപ് ഡിജിറ്റൽ അക്കൗണ്ടുകൾ ആരുടെ പേരിലാണെന്ന് നോക്കൂ. കമ്പനിയുടെ പേരിൽ അക്കൗണ്ടുകൾ ഇല്ലാത്തത് വലിയ കുഴപ്പമാകും. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')

duo('swd036', 'dev_for_equity', 'A', 'home', 'ഏറ്റവും വിലകൂടിയ പണം ഏതാണ്?', [('A', 'wide', 'അരുണേ, പണത്തിന് പകരം ഷെയർ നൽകി പ്രോജക്ട് തീർത്തു.'), ('V', 'V', 'സ്നേഹേ, ഇതാണ് ഏറ്റവും ചെലവേറിയ പെയ്മെന്റ് വഴി.'), ('A', 'A', 'വളരെ വേഗം കൂടുതൽ ഓഹരികൾ നഷ്ടപ്പെടും.'), ('V', 'wide', 'ആദ്യമേ വലിയ ഓഹരികൾ കൈമാറരുത്.')],
 'വിലയേറിയ വഴി ഒഴിവാക്കുക.\nകരുതലോടെ മാത്രം ഓഹരി നൽകുക.', topics.CTAS['sweat'][1], theme='new',
 cap_ml='പണത്തിന് പകരം ഷെയർ നൽകുന്നത് പലപ്പോഴും ഏറ്റവും ചെലവേറിയ രീതിയായി മാറുന്നു. തുടക്കത്തിൽ തന്നെ വലിയ ഓഹരികൾ നൽകുന്നത് വലിയ നഷ്ടമാണ്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Paying with shares instead of cash often turns out to be the most expensive method. Giving away large stakes early on is a big loss. Send this information to your friends.',
 cap_mg='പണത്തിന് പകരം ഷെയർ നൽകുന്നത് പലപ്പോഴും ഏറ്റവും ചെലവേറിയ രീതിയായി മാറുന്നു. തുടക്കത്തിൽ തന്നെ വലിയ ഓഹരികൾ നൽകുന്നത് വലിയ നഷ്ടമാണ്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')

desk('swk003', 'dev_for_equity', 'A', 'കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിൽ.\nആപ്പ് ആരുടെ പേരിൽ?', [('W', 'wide', 'സത്യം പറ, ആപ്പിന് പകരം 30% ഷെയർ കൊടുത്തു. ഇൻവെസ്റ്റർ മടിച്ചു നിൽക്കുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കിരൺ ഐപിയും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ ആക്കിയില്ലെങ്കിൽ കുടുങ്ങും.'), ('W', 'close', 'അവൻ തന്നെ അല്ലേ ആപ്പ് ഉണ്ടാക്കിയത്? പിന്നെങ്ങനെ വേറെ പേരിൽ ആകും?'), ('K', 'panel:docs', 'വർക്ക് ചെയ്യും മുമ്പ് കിരൺ ഐപി കമ്പനിക്ക് എഴുതി കൊടുക്കണം.'), ('K', 'panel:phone', 'ഗിറ്റ്ഹബ്ബും പ്ലേ സ്റ്റോർ അക്കൗണ്ടും കമ്പനിയുടെ പേരിൽ തന്നെ വേണം.'), ('W', 'think:warning', 'ഫൗണ്ടർ അല്ലേ അഡ്മിൻ ആകേണ്ടത്? അതോ ഡെവലപ്പർ ആണോ?'), ('K', 'panel:shield', 'അത് നിർബന്ധമാണ്. ഫൗണ്ടർ തന്നെ അഡ്മിൻ ആയിരിക്കണം.'), ('K', 'panel:tick', 'അല്ലെങ്കിൽ ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ ആപ്പ് തടസ്സപ്പെടും.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും!'), ('K', 'react:laugh', 'ശരിയായി ചെയ്യൂ, വിജയം സ്വന്തമാക്കൂ.')],
 'കോഡും അക്കൗണ്ടും കമ്പനിക്ക്.\nഭയമില്ലാതെ മുന്നോട്ട്.', topics.CTAS['sweat'][1], example='കിരൺ', theme='new', opener='laptop',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ഐപിയും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ വെക്കുക.',
 cap_en="Always keep IP and app accounts in the company's name when giving shares to developers.",
 cap_mg='ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ഐപി കമ്പനിയുടെ പേരിൽ ആക്കാറുണ്ടോ?')


