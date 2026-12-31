# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd167', 'partner_exit', 'A', 'rooftop', 'പാർട്ണർ കമ്പനി വിട്ടുപോകുമ്പോൾ ഷെയർ\nവില എങ്ങനെ?', [('A', 'wide', 'ശ്യാമേ, പഴയൊരു പാർട്ണർ സ്ഥാപനത്തിൽ നിന്ന് ഇറങ്ങിപ്പോകുന്നു.'), ('V', 'V', 'ആര്യേ, അയാളുടെ ഷെയർ തിരികെ എടുക്കാൻ എന്ത് ചെയ്യും?'), ('A', 'A', 'കമ്പനിയുടെ നിലവിലെ വാല്യുവേഷൻ നോക്കിയാണ് തുക കണക്കാക്കുന്നത്.'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ കൃത്യമായ രേഖകൾ വേണം.')],
 'പാർട്ണർ മാറുമ്പോൾ\nമൂല്യം കൃത്യമാക്കൂ', topics.CTAS['val'][0], theme='new',
 cap_ml='പാർട്ണർ ബിസിനസിൽ നിന്ന് പിന്മാറുമ്പോൾ വാല്യുവേഷൻ എങ്ങനെ ബാധിക്കുമെന്ന് അറിയൂ.',
 cap_en='Know how valuation impacts a partner exiting the business.',
 cap_mg='Partner businessil ninnu pinmaarumbol valuation engane baadhikkumennu ariyoo.')

duo('qvd168', 'nri_share_issue', 'A', 'home', 'ഗൾഫിലെ ബന്ധു ഷെയർ വാങ്ങുമ്പോൾ\nവാല്യുവേഷൻ നിയമങ്ങൾ', [('A', 'wide', 'അരുണേ, വിദേശത്തുനിന്ന് നിക്ഷേപം സ്വീകരിക്കാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, നിയമപ്രകാരം ഫെയർ വാല്യു നോക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'അംഗീകൃത രീതിയിൽ സർട്ടിഫൈ ചെയ്ത വാല്യുവേഷൻ വേണം.'), ('V', 'wide', 'ചട്ടങ്ങൾ പാലിച്ച് മാത്രം ഷെയർ കൈമാറുക.')],
 'വിദേശ നിക്ഷേപത്തിന്\nവാല്യുവേഷൻ നിർബന്ധം', topics.CTAS['val'][1], theme='faq',
 cap_ml='വിദേശത്തുനിന്ന് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട വാല്യുവേഷൻ നിയമങ്ങൾ.',
 cap_en='Valuation rules to keep in mind when accepting foreign investments.',
 cap_mg='Videshathuninnu nishepam swikarikkumbol arinjirikkenda valuation niyamangal.')

duo('qvd169', 'share_transfer', 'A', 'metro', 'ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ വാല്യുവേഷൻ\nറിപ്പോർട്ട് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഷെയറുകൾ മറ്റൊരാൾക്ക് കൈമാറാൻ പോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, പഴയൊരു റിപ്പോർട്ട് ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'റിപ്പോർട്ടിന് നിശ്ചിത കാലാവധി മാത്രമേയുള്ളൂ.'), ('V', 'wide', 'പുതിയ ആവശ്യത്തിന് പുതിയ കണക്കുകൾ വേണം.')],
 'ഷെയർ കൈമാറ്റത്തിന്\nപുതിയ റിപ്പോർട്ട് എടുക്കൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് ഉപയോഗിക്കാമോ?',
 cap_en='Can you use an old valuation report for share transfers?',
 cap_mg='Share kaimattam cheyyumbol pazhaya valuation report upayogikkaamo?')

duo('qvd170', 'share_transfer', 'A', 'classroom', 'സുഹൃത്തിന് ഷെയർ കൊടുക്കുമ്പോൾ\nവാല്യുവേഷൻ തെറ്റിയാൽ എന്ത്?', [('A', 'wide', 'ആദർശേ, കൂട്ടുകാരന് കമ്പനിയിൽ ഷെയർ നൽകാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'നിമ്മീ, ഇതിന് വാല്യുവേഷൻ നോക്കാതെ നൽകിയാൽ പ്രശ്നമാകുമോ?'), ('A', 'A', 'ചട്ടങ്ങൾ ലംഘിക്കപ്പെട്ടാൽ പിന്നീട് വലിയ ശിക്ഷ ലഭించാം.'), ('V', 'wide', 'എല്ലാ നടപടികളും നിയമപരമായി തന്നെ ചെയ്യുക.')],
 'ഈ വിവരം കൂട്ടുകാരന്\nഉടൻ അയച്ചു കൊടുക്കൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='സുഹൃത്തുക്കൾക്ക് ഷെയർ കൈമാറുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട നിയമപരമായ കാര്യങ്ങൾ.',
 cap_en='Legal points to know when transferring shares to friends.',
 cap_mg='Suhruthukkalkku share kaimarumbol arinjirikkenda niyamaparamaaya karyangal.')
