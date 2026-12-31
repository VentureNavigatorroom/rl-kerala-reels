# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd158', 'raising_round', 'A', 'office', 'നിക്ഷേപം തേടുമ്പോൾ കമ്പനി വാല്യുവേഷൻ\nഎങ്ങനെ ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപം സമാഹരിക്കുമ്പോൾ കമ്പനിയുടെ മൂല്യം നിർണ്ണയിക്കണം.'), ('V', 'V', 'നേഹ, ഇത് എന്ത് അടിസ്ഥാനത്തിലാണ് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ അല്ലെങ്കിൽ സമാനമായ കമ്പനികളുടെ വിവരങ്ങൾ നോക്കാം.'), ('V', 'wide', 'വരുമാനമില്ലാത്ത ആദ്യകാല സ്റ്റാർട്ടപ്പുകൾ വിപണി സാധ്യതയും പ്രൊജക്ഷനും നോക്കുന്നു.')],
 'മൂല്യനിർണ്ണയം\nകൃത്യമായി ചെയ്യൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='നിക്ഷേപം തേടുമ്പോൾ കമ്പനിയുടെ വാല്യുവേഷൻ എങ്ങനെ ചെയ്യണം എന്ന് അറിയാമോ? ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോയും കംപാരബിൾ കമ്പനീസും ആണ് ഇതിനായി പ്രധാനമായും നോക്കുന്നത്. നിങ്ങൾക്ക് ഇതിൽ എന്തെങ്കിലും സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Curious about how company valuation works when raising investment? We look at discounted cash flow and comparable companies. Drop your questions below.',
 cap_mg='Nishepam thedubol company valuation engane cheyyanam ennariyamo? Discounted cash flow and comparable companies vachu ithu cheyyaam. Ningalude doubts comment cheyyu.')

duo('qvd160', 'partner_exit', 'B', 'rooftop', 'പാർട്ണർ പുറപ്പെടുമ്പോൾ കമ്പനി\nവാല്യുവേഷൻ വേണോ?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയിൽ നിന്ന് ഒരു പാർട്ണർ പടിയിറങ്ങാൻ ഒരുങ്ങുന്നു.'), ('V', 'V', 'ആര്യേ, അയാളുടെ ഓഹരികൾ മാറ്റുമ്പോൾ മൂല്യം അറിയേണ്ടേ?'), ('A', 'A', 'ഓഹരികൾ കൈമാറുമ്പോഴും ബൈ-ബാക്ക് ചെയ്യുമ്പോഴും വാല്യുവേഷൻ വേണം.'), ('V', 'wide', 'ഇത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഏറെ സഹായിക്കും.')],
 'പാർട്ണർ പോകുമ്പോൾ\nവാല്യുവേഷൻ നോക്കൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='പാർട്ണർ കമ്പനിയിൽ നിന്ന് ഇറങ്ങിപ്പോകുമ്പോൾ ഓഹരികളുടെ മൂല്യം നിർണ്ണയിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. നിയമപരമായ രീതികൾ എന്തൊക്കെയാണെന്ന് അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Partner exiting the business? Here is why a formal valuation is essential for share transfers and buy-backs. Let us know your thoughts in the comments.',
 cap_mg='Partner companyyil ninnu irangippogumbol oharikalude mulyam nirdeshikkendathu eppadi? Ithu kurichulla doubts comment cheyyu.')

duo('qvd162', 'share_transfer', 'B', 'metro', 'ഷെയർ കൈമാറാൻ വാല്യുവേഷൻ റിപ്പോർട്ട്\nവേണോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഓഹരികൾ മറ്റൊരാൾക്ക് കൈമാറാൻ നോക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'വാല്യുവേഷൻ റിപ്പോർട്ടിന് നിശ്ചിത കാലാവധി മാത്രമേയുള്ളൂ.'), ('V', 'wide', 'ബിസിനസ് വളരുന്നതനുസരിച്ച് റിപ്പോർട്ട് പുതുക്കേണ്ടി വരും.')],
 'പഴയ റിപ്പോർട്ട്\nമതിയാകില്ല', topics.CTAS['val'][0], theme='new',
 cap_ml='ഷെയർ കൈമാറാൻ പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് ഉപയോഗിക്കാൻ പറ്റുമോ? ബിസിനസ് മാറുമ്പോൾ റിപ്പോർട്ട് പുതുക്കണം. സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Can you use an old valuation report for share transfers? Reports have a limited validity and must be updated as the business grows.',
 cap_mg='Share kaimaran palaya valuation report use cheyyan pattuvo? Business maarumbol report puthukkanam. Commentsil chodikku.')

duo('qvd163', 'raising_round', 'A', 'gym', 'വരുമാനമില്ലാത്ത സ്റ്റാർട്ടപ്പിന്റെ\nവാല്യുവേഷൻ എങ്ങനെ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഇതുവരെ വരുമാനം വരാത്ത പുതിയൊരു സ്റ്റാർട്ടപ്പ് ആണ്.'), ('V', 'V', 'റിയാ, ഇതിന്റെ മൂല്യം എങ്ങനെ നിശ്ചയിക്കും?'), ('A', 'A', 'വിപണിയിലെ സാധ്യതകളും ബിസിനസ് മോഡലും നോക്കിയാണ് വിലയിടുന്നത്.'), ('V', 'wide', 'ആദ്യകാല നിക്ഷേപകരുമായുള്ള ചർച്ചയ്ക്ക് ഇത് സഹായിക്കും.')],
 'സാധ്യതകൾ നോക്കി\nവാല്യുവേഷൻ ചെയ്യാം', topics.CTAS['val'][1], theme='crm',
 cap_ml='വരുമാനമില്ലാത്ത ആദ്യകാല സ്റ്റാർട്ടപ്പുകൾക്ക് എങ്ങനെ വാല്യുവേഷൻ കണക്കാക്കാം? മാർക്കറ്റ് പൊട്ടൻഷ്യലും പ്രൊജക്ഷനും ആണ് ഇതിന്റെ അടിത്തറ.',
 cap_en='How do early-stage startups with no revenue calculate valuation? It is based on market potential and business model projections.',
 cap_mg='Varumanamillatha early stage startups engane valuation kanakkakkanam? Market potential and projections vachaanu ithu cheyyunnathu.')
