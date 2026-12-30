# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd123', 'raising_round', 'A', 'office', 'നിക്ഷേപം ചോദിക്കുമ്പോൾ വാല്യുവേഷൻ\nറിപ്പോർട്ട് ചോദിക്കുന്നുവോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിക്ഷേപം എടുക്കുമ്പോൾ കണക്ക് കാണിക്കണം.'), ('V', 'V', 'നേഹ, അതിന് വാല്യുവേഷൻ സർട്ടിഫിക്കറ്റ് വേണോ?'), ('A', 'A', 'ആഗോള രീതി അനുസരിച്ച് ഇത് സി.എ സാക്ഷ്യപ്പെടുത്തണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ കാണിച്ചാൽ ചർച്ച എളുപ്പമാകും.')],
 'നിക്ഷേപത്തിന് മുന്നേ,\nകണക്ക് ശരിയാക്കൂ.', topics.CTAS['val'][0], theme='crm',
 cap_ml='നിക്ഷേപം തേടുമ്പോൾ കണക്കുകൾ വ്യക്തമായിരിക്കണം. സി.എ സർട്ടിഫിക്കറ്റ് എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ.',
 cap_en='Getting ready for investment? Understand how company valuation reports work for your startup.',
 cap_mg='Nisheepam thedumbol kanakkukal vyakthamayirikkanam. S.E certificate engane sahayikkunnu ennu nokku.')

duo('qvd126', 'nri_share_issue', 'A', 'metro', 'വിദേശത്ത് നിന്ന് പണം വരുമ്പോൾ\nവാല്യുവേഷൻ നിർബന്ധം', [('A', 'wide', 'കിരണേ, NRI നിക്ഷേപകർ കമ്പനിയിൽ പണം ഇറക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഷെയർ നൽകാൻ ഫെയർ വാല്യു നോക്കണം.'), ('A', 'A', 'കുറഞ്ഞ വിലയിൽ ഓഹരികൾ നൽകാൻ പാടില്ല.'), ('V', 'wide', 'ചട്ടങ്ങൾ പാലിച്ച് മാത്രം ഷെയർ കൈമാറുക.')],
 'വിദേശ നിക്ഷേപത്തിൽ,\nചട്ടങ്ങൾ പാലിക്കൂ.', topics.CTAS['val'][0], theme='crm',
 cap_ml='വിദേശ നിക്ഷേപകർക്ക് ഓഹരികൾ നൽകുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന നിയമങ്ങൾ.',
 cap_en='Bringing in foreign investment? Learn the valuation rules for issuing shares to NRIs.',
 cap_mg='Videsha nikshepathekkarkku oharikal nalkumbol arinjirikkenda pradhana niyamangal.')

duo('qvd129', 'esop_plan', 'A', 'gym', 'തുടക്കത്തിലെ സ്റ്റാർട്ടപ്പുകൾക്ക്\nവാല്യുവേഷൻ എങ്ങനെ?', [('A', 'wide', 'ജസ്റ്റിനേ, വരുമാനമില്ലാത്ത ആദ്യകാല കമ്പനികൾ.'), ('V', 'V', 'റിയാ, ഇവരുടെ മൂല്യം എങ്ങനെ തിട്ടപ്പെടുത്തും?'), ('A', 'A', 'വിപണിയിലെ സാധ്യതകളും പ്രൊജക്ഷനും നോക്കും.'), ('V', 'wide', 'തുടക്കത്തിൽ കൃത്യമായ കണക്ക് അത്യാവശ്യമാണ്.')],
 'വരുമാനമില്ലെങ്കിലും,\nകണക്കുകൾ വേണം.', topics.CTAS['val'][1], theme='new',
 cap_ml='വരുമാനമില്ലാത്ത പുതിയ സ്റ്റാർട്ടപ്പുകളുടെ മൂല്യം എങ്ങനെ കണക്കാക്കുന്നു എന്ന് മനസ്സിലാക്കാം.',
 cap_en='How do early-stage startups with no revenue determine their company valuation?',
 cap_mg='Varumanamillatha puthiya startups-ude moolyam engane kanakakkunnu.')

