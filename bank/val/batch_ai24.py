# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd118', 'raising_round', 'B', 'office', 'നിക്ഷേപം ചോദിക്കുമ്പോൾ വാല്യുവേഷൻ\nഎങ്ങനെ പറയും?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപം സമാഹരിക്കുമ്പോൾ കമ്പനിയുടെ മൂല്യം നിർണ്ണയിക്കണം.'), ('V', 'V', 'നേഹ, അതിന് എന്ത് വഴിയാണ് ഉള്ളത്?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ അല്ലെങ്കിൽ കമ്പനികളെ താരതമ്യം ചെയ്യാം.'), ('V', 'wide', 'കൃത്യമായ രീതിയിലൂടെ മൂല്യം കണ്ടെത്തൂ.')],
 'മൂല്യം നിർണ്ണയിക്കൂ\nവിജയം നേടൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='കമ്പനിക്ക് നിക്ഷേപം തേടുമ്പോൾ മൂല്യം എങ്ങനെ കണക്കാക്കുമെന്ന് അറിയാമോ? ഈ വീഡിയോ കണ്ടു നോക്കൂ.',
 cap_en='Learn how company valuation is done when raising investment.',
 cap_mg='Nishepam thedubol valuation engane kanakkamennu ariamo? Ee video kandu nookku.')

duo('qvd122', 'share_transfer', 'A', 'metro', 'ഷെയർ കൈമാറുമ്പോൾ വാല്യുവേഷൻ\nനിർബന്ധമോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഷെയറുകൾ മറ്റൊരാൾക്ക് കൈമാറാൻ നോക്കുകയാണോ?'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് മുൻപ് മൂല്യം തിട്ടപ്പെടുത്തേണ്ടതുണ്ടോ?'), ('A', 'A', 'ചട്ടങ്ങൾ അനുസരിച്ച് ഇത് പരിശോധിക്കണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ തയ്യാറാക്കുക.')],
 'മാറ്റങ്ങൾ വരുത്താം\nരേഖകൾ സൂക്ഷിക്കാം', topics.CTAS['val'][0], theme='faq',
 cap_ml='കമ്പനി ഷെയറുകൾ കൈമാറുന്നതിന് മുൻപ് വാല്യുവേഷൻ റിപ്പോർട്ട് എത്രത്തോളം പ്രധാനമാണ്?',
 cap_en='How important is a valuation report before transferring company shares.',
 cap_mg='Company shares kaimarunnathinu munpu valuation report ethra tholam pradhanamanu.')
