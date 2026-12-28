# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd063', 'raising_round', 'B', 'office', 'നിക്ഷേപം എടുക്കുമ്പോൾ വാല്യുവേഷൻ\nഎങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപം എടുക്കാൻ നോക്കുമ്പോൾ കമ്പനിയുടെ മൂല്യം കണ്ടെത്തണം.'), ('V', 'V', 'നേഹ, അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ അല്ലെങ്കിൽ താരതമ്യ രീതികൾ ഉപയോഗിക്കാം.'), ('V', 'wide', 'കൃത്യമായ മൂല്യം നിക്ഷേപത്തിന് അത്യാവശ്യമാണ്.')],
 'മൂല്യം അറിയൂ,\nനിക്ഷേപം നേടൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='കമ്പനിക്ക് നിക്ഷേപം തേടുമ്പോൾ മൂല്യം കണ്ടെത്തേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? ഈ വീഡിയോ കണ്ടു നോക്കൂ.',
 cap_en='Wondering how company valuation works when raising investment? Watch this short reel.',
 cap_mg='Kampanikku nkshepam thedumbol mulyam kandethunnathu enganeyennu ariyamo? EE video kandu nookku.')

duo('qvd066', 'nri_share_issue', 'B', 'home', 'പ്രവാസി നിക്ഷേപത്തിന് വാല്യുവേഷൻ\nനിർബന്ധം', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്നുള്ള സുഹൃത്ത് കമ്പനിയിൽ പണം മുടക്കാൻ വരുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് പ്രത്യേക നിയമങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'ഓഹരികൾ ഫെയർ വാല്യു കുറയാതെ നൽകണം.'), ('V', 'wide', 'സർട്ടിഫിക്കേഷൻ ഇവിടെ പ്രധാനമാണ്.')],
 'പ്രവാസി നിക്ഷേപം,\nനിയമങ്ങൾ അറിയൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='പ്രവാസികൾ കമ്പനിയിൽ നിക്ഷേപിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='Important points to keep in mind when NRIs invest in your company.',
 cap_mg='Pravasikal kampanil nkshepikumbol shraddhendathu enthokkeyanu.')

duo('qvd067', 'share_transfer', 'B', 'metro', 'ഓഹരി കൈമാറ്റം ചെയ്യുമ്പോൾ വില\nനോക്കുമോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഓഹരികൾ മറ്റൊരാൾക്ക് കൈമാറാൻ പോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് കൃത്യമായ കണക്ക് വേണോ?'), ('A', 'A', 'അംഗീകൃത രീതിയിലുള്ള മൂല്യനിർണയം ഇവിടെയും ബാധകമാണ്.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 'ഓഹരി മാറ്റങ്ങൾ,\nകൃത്യമായി ചെയ്യൂ', topics.CTAS['val'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ഓഹരികൾ കൈമാറ്റം ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Things to know when transferring company shares to someone else.',
 cap_mg='Kampanil oharikal kaimattam cheyyumbol arinjirikkathe karyangal.')

duo('qvd069', 'raising_round', 'A', 'office', 'പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് വീണ്ടും\nഉപയോഗിക്കാമോ?', [('A', 'wide', 'രാഹുലേ, കുറച്ചു മാസം മുൻപ് എടുത്ത വാല്യുവേഷൻ റിപ്പോർട്ട് കൈയിലുണ്ട്.'), ('V', 'V', 'നേഹ, പുതിയ നിക്ഷേപത്തിന് ഇത് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഇല്ല, ഇതിന് കാലാവധി ഉണ്ട്.'), ('V', 'wide', 'വളർച്ചയ്ക്ക് അനുസരിച്ച് ഇത് പുതുക്കണം.')],
 'റിപ്പോർട്ട് പുതുക്കൂ,\nനിക്ഷേപം നേടൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് പുതിയ നിക്ഷേപങ്ങൾക്ക് ഉപയോഗിക്കാൻ പറ്റുമോ? ഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you reuse an old valuation report for a new round? Send this to a friend who needs it.',
 cap_mg='Pazhaya valuation report puthiya nkshepangalkku upayogikkan pattumo? Ithu koottukarani ayachu kodukku.')

