# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd079', 'raising_round', 'A', 'office', 'നിക്ഷേപം എടുക്കുമ്പോൾ വാല്യുവേഷൻ\nറിപ്പോർട്ട് വേണോ?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ കമ്പനിയുടെ മൂല്യം നിർണ്ണയിക്കണം.'), ('V', 'V', 'നേഹ, ഇത് എന്ത് അടിസ്ഥാനത്തിലാണ് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ രീതി ഉപയോഗിക്കാറുണ്ട്.'), ('V', 'wide', 'കൃത്യമായ രീതിയിലൂടെ മൂല്യം കണ്ടെത്തുക പ്രധാനമാണ്.')],
 'നിക്ഷേപത്തിന് മൂല്യ നിർണ്ണയം\nവളരെ അത്യാവശ്യമാണ്', topics.CTAS['val'][0], theme='faq',
 cap_ml='കമ്പനിയിലേക്ക് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് എന്തിനാണ് വേണ്ടത്? ഇത് എങ്ങനെ കണക്കാക്കുന്നു എന്ന് അറിയാമോ? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Why is a valuation report needed when raising investment? How is it calculated? Share your thoughts below.',
 cap_mg='Nishepam edukkumbol valuation report anivaryamano? Ithu engane kanakkakkunnu? Comment cheyyu.')

duo('qvd080', 'esop_plan', 'A', 'rooftop', 'ജീവനക്കാർക്ക് ഷെയർ കൊടുക്കാൻ\nവാല്യുവേഷൻ വേണോ?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റോപ്പ് ഓപ്ഷൻ നൽകാൻ മൂല്യ നിർണ്ണയം ആവശ്യമാണ്.'), ('V', 'V', 'ആര്യേ, ഇത് എപ്പോൾ ചെയ്യണം എന്ന് നോക്കാം.'), ('A', 'A', 'പദ്ധതി നടപ്പിലാക്കുമ്പോൾ കൃത്യമായ കണക്ക് വേണം.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പാലിക്കുന്നത് ഉറപ്പാക്കുക.')],
 'ഓപ്ഷൻ പ്ലാനുകൾക്ക്\nമൂല്യം കണ്ടെത്തണം', topics.CTAS['val'][0], theme='new',
 cap_ml='ജീവനക്കാർക്ക് ഷെയർ നൽകുന്ന പദ്ധതികൾ നടപ്പിലാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='What are the key points when implementing employee share options? Comment to know more.',
 cap_mg='Jeevanakkarku share nalkumbol ശ്രദ്ധikkenda karyangal entokkeyanu? Comment cheyyu.')

duo('qvd081', 'partner_exit', 'A', 'library', 'പാർട്ണർ പിരിയുമ്പോൾ മൂല്യ നിർണ്ണയം\nആവശ്യമാണോ?', [('A', 'wide', 'അനൂപേ, ബിസിനസിൽ നിന്ന് ഒരാൾ പുറത്തുപോകുമ്പോൾ തർക്കങ്ങൾ വരാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോൾ കണക്കുകൾ എങ്ങനെ ശരിയാക്കും?'), ('A', 'A', 'കമ്പനിയുടെ അന്നത്തെ മൂല്യം നോക്കേണ്ടതുണ്ട്.'), ('V', 'wide', 'വ്യക്തമായ രേഖകൾ ഉണ്ടെങ്കിൽ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'പങ്കാളി പിരിയുമ്പോൾ\nമൂല്യം അറിയണം', topics.CTAS['val'][0], theme='crm',
 cap_ml='ബിസിനസ് പങ്കാളി ഇറങ്ങിപ്പോകുമ്പോൾ ഉണ്ടാകുന്ന തർക്കങ്ങൾ എങ്ങനെ ഒഴിവാക്കാം? നിങ്ങളുടെ അനുഭവങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='How to avoid disputes when a business partner exits? Share your experiences.',
 cap_mg='Business partner irangippokumbol undakunna tharkangal engane ozhivakkam? Comment cheyyu.')

duo('qvd083', 'share_transfer', 'B', 'home', 'ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ വില\nനോക്കേണ്ടതുണ്ടോ?', [('A', 'wide', 'അരുണേ, ഒരാളിൽ നിന്ന് മറ്റൊരാളിലേക്ക് ഷെയർ മാറ്റാം.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ ഇതിന് നിബന്ധനകൾ ഉണ്ടോ?'), ('A', 'A', 'ശരിയായ രീതിയിലുള്ള കണക്കുകൾ ആവശ്യമാണ്.'), ('V', 'wide', 'അംഗീകൃത രീതികൾ മാത്രം ഉപയോഗിക്കുക.')],
 'ഷെയർ കൈമാറ്റത്തിന്\nകൃത്യമായ കണക്ക് വേണം', topics.CTAS['val'][0], theme='new',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='What to keep in mind during share transfer? Ask your doubts in the comments.',
 cap_mg='Share kaimattam cheyyumbol shraddikkenda karyangal entokkeyanu? Chodyangal chodikku.')

duo('qvt085', 'raising_round', 'A', 'office', '3 കാര്യം: വാല്യുവേഷൻ ചെയ്യുമ്പോൾ\nഅറിയേണ്ടത്.', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി ഏത് ആവശ്യത്തിനാണ് എന്ന് വ്യക്തമാക്കുക.'), ('V', 'V', 'നേഹ, രണ്ടാമതായി അംഗീകൃത രീതികൾ മാത്രം തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'മൂന്നാമതായി തീയതിയും കണക്കുകളും കൃത്യമായി പാലിക്കുക.'), ('V', 'wide', 'ഈ നിയമങ്ങൾ പാലിച്ചാൽ നടപടികൾ എളുപ്പമാകും.')],
 'മൂല്യ നിർണ്ണയത്തിൽ\nഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കൂ', topics.CTAS['val'][0], theme='tip',
 cap_ml='വാല്യുവേഷൻ തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. നിങ്ങളുടെ അഭിപ്രായം അറിയിക്കൂ.',
 cap_en='Check out the three key things to know while preparing a valuation. Let us know your thoughts.',
 cap_mg='Valuation thayarakkumbol arinjirikkenda moonnu pradhana karyangal entokkeyanu? Abhiprayam ariyikku.')

