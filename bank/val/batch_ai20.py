# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd100', 'raising_round', 'B', 'office', 'നിക്ഷേപം എടുക്കുമ്പോൾ വാല്യുവേഷൻ\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിക്ഷേപം എടുക്കാൻ നോക്കുമ്പോൾ കമ്പനിയുടെ മൂല്യം അറിയണം.'), ('V', 'V', 'നേഹ, അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോയും താരതമ്യ രീതികളും ഉപയോഗിക്കാം.'), ('V', 'wide', 'വളർച്ചയ്ക്ക് അനുസരിച്ച് മൂല്യവും മാറിക്കൊണ്ടിരിക്കും.')],
 'നിക്ഷേപത്തിന് മൂല്യം നിർണയം\nകൃത്യമായി ചെയ്യുക', topics.CTAS['val'][0], theme='faq',
 cap_ml='കമ്പനിയിലേക്ക് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ വാല്യുവേഷൻ നിർബന്ധമാണ്. ഇത് ഏത് രീതിയിലാണ് ചെയ്യേണ്ടത് എന്ന് അറിയാമോ? വിശദമായി കാണൂ.',
 cap_en='Company valuation is crucial when raising funds. Do you know how it is determined? Watch this to learn more.',
 cap_mg='Nishepam edukkumbol valuation avashyamundo? Ithu enganeyaanu cheyyendathu ennu nokku.')

duo('qvd102', 'partner_exit', 'B', 'library', 'പങ്കാളി ഇറങ്ങിപ്പോകുമ്പോൾ മൂല്യം\nഅറിയണ്ടേ?', [('A', 'wide', 'അനൂപേ, ബിസിനസിൽ നിന്ന് ഒരു പങ്കാളി പുറത്തുപോകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോൾ ഷെയറിന്റെ മൂല്യം എങ്ങനെ കണക്കാക്കും?'), ('A', 'A', 'അംഗീകൃത രീതികളിൽ വാല്യുവേഷൻ ചെയ്യേണ്ടതുണ്ട്.'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ കൃത്യമായ കണക്ക് സഹായിക്കും.')],
 'പങ്കാളി പിരിയുമ്പോൾ\nമൂല്യം കൃത്യമായി തിരിക്കുക', topics.CTAS['val'][0], theme='faq',
 cap_ml='ബിസിനസിൽ നിന്ന് പങ്കാളി പിരിയുമ്പോൾ വാല്യുവേഷൻ എത്രത്തോളം പ്രധാനം എന്ന് നോക്കൂ.',
 cap_en='Why company valuation matters when a partner exits the business. Watch to understand.',
 cap_mg='Business-il ninnu partner piriyumbol valuation ethratholam pradhanam ennu nokku.')
