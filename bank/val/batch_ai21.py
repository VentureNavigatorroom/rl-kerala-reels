# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd104', 'esop_plan', 'A', 'library', 'ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകുമ്പോൾ\nഅറിയേണ്ടത്', [('A', 'wide', 'അനൂപേ, ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകാൻ ആഗ്രഹിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് കമ്പനിയുടെ മൂല്യം കണ്ടെത്തണം.'), ('A', 'A', 'വാല്യുവേഷൻ നടത്തിയ ശേഷം മാത്രമേ നൽകാവൂ.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.')],
 'ശരിയായ രേഖകൾ\nസുരക്ഷിത തുടക്കം', topics.CTAS['val'][0], theme='crm',
 cap_ml='ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകുമ്പോൾ കമ്പനി മൂല്യം കണക്കാക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know how company valuation works before issuing ESOPs to employees. Send this to a friend.',
 cap_mg='Jeevanakkarkku ESOP nalkumbol company value kanakkanam. Ithu friends-in ayachu kodukko.')

duo('qvd108', 'raising_round', 'B', 'gym', 'വാല്യുവേഷൻ കാലാവധി എത്ര കാലം?', [('A', 'wide', 'ജസ്റ്റിനേ, പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് വീണ്ടും ഉപയോഗിക്കാമോ?'), ('V', 'V', 'റിയാ, ഇല്ല, അത് കുറച്ചു മാസങ്ങൾക്കേ നിലനിൽക്കൂ.'), ('A', 'A', 'വളർച്ചയ്ക്കനുസരിച്ച് അത് പുതുക്കണം.'), ('V', 'wide', 'കാലാവധി കഴിഞ്ഞാൽ പുതിയത് എടുക്കുക.')],
 'റിപ്പോർട്ട് പുതുക്കുക\nവ്യക്തത ഉറപ്പാക്കുക', topics.CTAS['val'][0], theme='faq',
 cap_ml='പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് പുതിയ നിക്ഷേപങ്ങൾക്ക് ഉപയോഗിക്കാൻ പറ്റുമോ? ഇതുപോലുള്ള സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Can you use an old valuation report for a new round? Comment your doubts below.',
 cap_mg='Pazhaya valuation report puthiya round-in upayogikkan pattumo? Comments-il chodyangal chodyoo.')

