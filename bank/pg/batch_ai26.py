# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd128', 'proprietor_pg', 'B', 'office', 'കടയുടെ പേര് വേറെ. ബാങ്ക് അക്കൗണ്ട്\nപേര് വേറെ.', [('A', 'wide', 'രാഹുലേ, കടയുടെ രജിസ്ട്രേഷൻ പേരും ബാങ്ക് പേരും വ്യത്യാസമാണ്.'), ('V', 'V', 'നേഹ, അതാണോ ഗേറ്റ്\u200cവേ തടയാൻ കാരണം?'), ('A', 'A', 'ആദ്യം രണ്ട് രേഖകളിലെയും പേരുകൾ ഒരേപോലെ ആക്കണം.'), ('V', 'wide', 'രണ്ട് പേരും ഒത്തുപോയാൽ മാത്രമേ ഗേറ്റ്\u200cവേ കിട്ടൂ.')],
 'പേരിലെ വ്യത്യാസം\nഗേറ്റ്\u200cവേ തടയും', topics.CTAS['pg'][0], theme='crm',
 cap_ml='കടയുടെ രജിസ്ട്രേഷനിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒരേപോലെ ആയിരിക്കണം. അല്ലെങ്കിൽ ഗേറ്റ്\u200cവേ കിട്ടാൻ വൈകും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='The name on your business registration and bank account must match. Otherwise, the gateway will be delayed. Send this to someone who needs it.',
 cap_mg='Kadayude registration name-um bank account name-um orey pole aayirikkanam. Illenkil gateway kittan vayukum. Ethu aarkengilum ayachu kodukku.')

duo('pgd130', 'proprietor_pg', 'A', 'home', 'വീഡിയോ കെവൈസി എപ്പോൾ വേഗത്തിൽ\nനടക്കും?', [('A', 'wide', 'അരുണേ, ഗേറ്റ്\u200cവേ പരിശോധനയ്ക്കായി വീഡിയോ കെവൈസി ചെയ്യണം.'), ('V', 'V', 'സ്നേഹേ, ഇത് വൈകാതിരിക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'നിലവിലുള്ള സി.കെ.വൈ.സി വിവരങ്ങൾ സഹായിക്കും.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വീഡിയോ കെവൈസി നേരിട്ട് ചെയ്യേണ്ടി വരും.')],
 'കെവൈസി വിവരങ്ങൾ\nമുൻകൂട്ടി കരുതുക', topics.CTAS['pg'][1], theme='faq',
 cap_ml='സി.കെ.വൈ.സി വിവരങ്ങൾ ഉണ്ടെങ്കിൽ ഗേറ്റ്\u200cവേ പരിശോധന വേഗത്തിൽ നടക്കും. ഇക്കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='Having CKYC details makes gateway verification faster. Pay attention to these things.',
 cap_mg='CKYC details undenkil gateway verification vegam nadakkum. Ikkaryangal shradhikkuka.')

desk('pgk003', 'proprietor_pg', 'A', 'പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ\nജ്യോതി എന്ത് രേഖകൾ നൽകണം?', [('W', 'wide', 'സത്യം പറ, ജ്യോതിക്ക് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ പേപ്പർ പണി കൂടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അവൾ രേഖകൾ ഒപ്പിച്ചു വെക്കണം.'), ('W', 'close', 'എല്ലാത്തിനും ഇത്രയും കടമ്പകൾ വേണോ?'), ('K', 'panel:docs', 'പ്രൊപ്രൈടർഷിപ്പിന് ഐഡന്റിറ്റിയും അഡ്രസ് പ്രൂഫും വേണം.'), ('K', 'panel:bank', 'പിന്നെ ബിസിനസ് പ്രൂഫും ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളും.'), ('W', 'think:laptop', 'ഇതൊക്കെ നേരത്തെ എടുത്തു വെക്കേണ്ടി വരുമോ?'), ('K', 'panel:tick', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസിന്റെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('K', 'panel:search', 'എല്ലാ രേഖകളിലും ഒരേ പേര് തന്നെ വരാൻ ശ്രദ്ധിക്കണം.'), ('W', 'gag:papers', 'അയ്യോ, പേരുകൾ മാറിപ്പോയാൽ പണി കിട്ടുമല്ലോ!'), ('K', 'react:laugh', 'ശരിയായ രേഖകൾ ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ എളുപ്പമാണ് നീ.'), ('W', 'close', 'ശരി, ഞാൻ നോക്കിക്കോളാം.')],
 'രേഖകൾ ഒപ്പിച്ചു വെക്കൂ\nഗേറ്റ്\u200cവേ എളുപ്പമാക്കൂ', topics.CTAS['pg'][1], example='ജ്യോതി', theme='faq', opener='docs',
 cap_ml='ഓൺലൈൻ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ പ്രൊപ്രൈടർഷിപ്പ് ബിസിനസുകൾ ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണ് എന്ന് നോക്കാം. ബാങ്ക് അക്കൗണ്ടും ഐഡന്റിറ്റി പ്രൂഫും ശരിയായിരിക്കണം.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='What documents does a proprietorship need for a payment gateway? Essential KYC checks for online payments.',
 cap_mg='Documents needed for online payment gateway KYC.')

