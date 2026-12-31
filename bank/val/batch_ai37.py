# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd177', 'nri_share_issue', 'A', 'home', 'വിദേശത്തുനിന്ന് നിക്ഷേപം വരുമ്പോൾ\nഫെയർ വാല്യു ആര് പറയും?', [('A', 'wide', 'അരുണേ, വിദേശ നിക്ഷേപകൻ കമ്പനിയിൽ പണം മുടക്കാൻ വരുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഷെയറുകൾ നൽകാൻ ഫെയർ വാല്യു എങ്ങനെ കണക്കാക്കും?'), ('A', 'A', 'അംഗീകൃത രീതിയിലൂടെയുള്ള സർട്ടിഫിക്കറ്റ് വേണം.'), ('V', 'wide', 'നിയമപരമായ സർട്ടിഫിക്കേഷൻ ഇവിടെ നിർബന്ധമാണ്.')],
 'വിദേശ നിക്ഷേപത്തിന്\nവാല്യുവേഷൻ നിർബന്ധം', topics.CTAS['val'][1], theme='crm',
 cap_ml='NRI നിക്ഷേപങ്ങൾ സ്വീകരിക്കുമ്പോൾ ഫെയർ വാല്യു കണക്കാക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയൂ.',
 cap_en='Know how fair value is calculated when receiving NRI or foreign investments.',
 cap_mg='NRI nakshepangal sweekarikkumbol fair value kanakkക്കേണ്ടathu eṅṅaneyennu ariyoo.')

duo('qvt178', 'share_transfer', 'A', 'gym', '3 കാര്യം: ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ജസ്റ്റിനേ, കമ്പനിയുടെ ഷെയറുകൾ മറ്റൊരാൾക്ക് കൈമാറാൻ നോക്കുന്നു.'), ('V', 'V', 'റിയാ, ഇതിന് വാല്യുവേഷൻ റിപ്പോർട്ട് നോക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഫെയർ വാല്യു കുറയാത്ത രീതിയിൽ വേണം കൈമാറ്റം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'ഷെയർ കൈമാറ്റത്തിൽ\nവാല്യുവേഷൻ പ്രധാനം', topics.CTAS['val'][0], theme='tip',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ വാല്യുവേഷൻ എന്തിനാണ് പ്രധാനമാകുന്നത് എന്ന് നോക്കാം.',
 cap_en='Three key things to keep in mind during share transfers.',
 cap_mg='Share kaimatam ceyyumbol valuation enthinanu pradhanamakunnathu ennu nokkaam.')

duo('qvd179', 'raising_round', 'B', 'metro', 'പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് പുതിയ\nനിക്ഷേപത്തിന് ഉപയോഗിക്കാമോ?', [('A', 'wide', 'കിരണേ, മാസങ്ങൾക്ക് മുൻപ് എടുത്ത വാല്യുവേഷൻ കൈയിലുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇത് പുതിയ നിക്ഷേപ ചർച്ചകൾക്ക് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'റിപ്പോർട്ടിന് നിശ്ചിത കാലാവധി മാത്രമേ ഉള്ളൂ.'), ('V', 'wide', 'ബിസിനസ് വളരുമ്പോൾ പുതിയ റിപ്പോർട്ട് വേണം.')],
 'പഴയ റിപ്പോർട്ട്\nമാറുന്നതിന് അനുസരിച്ച് മാറ്റുക', topics.CTAS['val'][1], theme='faq',
 cap_ml='പഴയ വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ പുതിയ നിക്ഷേപങ്ങൾക്കായി വീണ്ടും ഉപയോഗിക്കാൻ പറ്റുമോ?',
 cap_en='Can you reuse an old valuation report for a new funding round?',
 cap_mg='Pazhaya valuation reportukal puthiya nakshepangalkkayi veendum upayogikkan pattoomo?')
