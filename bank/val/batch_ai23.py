# val: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd117', 'esop_plan', 'A', 'library', 'ESOP‑ക്ക് മൂല്യനിർണ്ണയം എപ്പോഴാണ്?', [('A', 'wide', 'അനൂപേ, ESOP‑ക്ക് കമ്പനി മൂല്യനിർണ്ണയം വേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് ജീവനക്കാരെ ആകർഷിക്കാൻ വേണ്ടതാണോ?'), ('A', 'A', 'ESOP നൽകുമ്പോൾ ഫെയർ മൂല്യനിർണ്ണയം റിപ്പോർട്ട് CA‑യുടെ സാക്ഷ്യത്തോടെ വേണം.'), ('V', 'wide', 'മൂല്യം സാക്ഷ്യപ്പെടുത്താതെ ESOP സാധ്യമല്ല.')],
 'മൂല്യം ഇല്ല, ESOP ഇല്ല\nറിപ്പോർട്ട്, നിയമം', topics.CTAS['val'][1], theme='crm',
 cap_ml='ജീവനക്കാർക്ക് ഷെയർ നൽകാൻ ESOP പ്ലാൻ ആലോചിക്കുകയാണോ? ഫെയർ മൂല്യനിർണ്ണയം ആവശ്യമാണ്. WORTH എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning an ESOP for employees? Fair valuation is required. Comment WORTH.',
 cap_mg='Employeesinu share kodukkan ESOP plan venam? Fair valuation venam. WORTH comment cheyyu.')

duo('qvd118', 'partner_exit', 'B', 'rooftop', 'പാർട്ണർ പോകുമ്പോൾ മൂല്യനിർണ്ണയം?', [('A', 'wide', 'ശ്യാമേ, പാർട്ണർ പുറപ്പെടുമ്പോൾ മൂല്യനിർണ്ണയം ആവശ്യമാണോ?'), ('V', 'V', 'ആര്യേ, അവന് ഷെയർ വാങ്ങാൻ എത്ര നൽകണം?'), ('A', 'A', 'റിപ്പോർട്ട് നിലവിലെ തീയതിയ്ക്കും ഉദ്ദേശ്യത്തിനും അനുസരിച്ച് പുതുക്കണം.'), ('V', 'wide', 'പഴയ റിപ്പോർട്ട് ഉപയോഗിച്ചാൽ തർക്കം ഉയരും.')],
 'പുതിയ മൂല്യം, ശാന്തം\nറിപ്പോർട്ട്, തീയതി', topics.CTAS['val'][0], theme='faq',
 cap_ml='പാർട്ണർ വിടുമ്പോൾ ഷെയർ മൂല്യം അറിയാൻ സഹായം വേണോ? പുതുമയുള്ള മൂല്യനിർണ്ണയം നിർബന്ധം. VALUATION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Need help valuing shares when a partner exits? Updated valuation is mandatory. Comment VALUATION.',
 cap_mg='Partner exit ayumbo share value ariyan? Updated valuation mandatory. VALUATION comment cheyyu.')

duo('qvd119', 'nri_share_issue', 'A', 'beach', 'NRI‑ക്ക് ഷെയർ വാങ്ങൽ മൂല്യനിർണ്ണയം?', [('A', 'wide', 'നിഖിലേ, NRI‑ക്ക് ഷെയർ വാങ്ങുമ്പോൾ മൂല്യനിർണ്ണയം വേണ്ടതാണോ?'), ('V', 'V', 'ദിവ്യേ, വിദേശ നിക്ഷേപത്തിൽ ഫെയർ മൂല്യം ആരാണ് നിർണ്ണയിക്കുന്നത്?'), ('A', 'A', 'SEBI‑റെ രജിസ്റ്റർ ചെയ്ത മൂല്യനിർണ്ണയവരുടെ റിപ്പോർട്ട് ആവശ്യമാണ്.'), ('V', 'wide', 'ഫെയർ മൂല്യം ഇല്ലെങ്കിൽ ഇടപാട് സാധ്യമല്ല.')],
 'SEBI റിപ്പോർട്ട്, നിയമം\nമൂല്യം ഇല്ല, ഇടപാട് ഇല്ല', topics.CTAS['val'][1], theme='new',
 cap_ml='विदേശി നിക്ഷേപത്തിൽ NRI ഷെയർ വാങ്ങാൻ ആലോചിക്കുകയാണോ? SEBI‑ രജിസ്റ്റർ ചെയ്ത മൂല്യനിർണ്ണയവരുടെ റിപ്പോർട്ട് ആവശ്യമാണ്. WORTH എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning NRI share purchase? SEBI-registered valuer report needed. Comment WORTH.',
 cap_mg='NRI share purchase plan? SEBI-registered valuer report venam. WORTH comment cheyyu.')

duo('qvd120', 'share_transfer', 'A', 'metro', 'ഷെയർ ട്രാൻസ്ഫറിന് മൂല്യനിർണ്ണയം?', [('A', 'wide', 'കിരണേ, ഷെയർ ട്രാൻസ്ഫർ ചെയ്യുമ്പോൾ മൂല്യനിർണ്ണയം ആവശ്യമാണോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് എങ്ങനെ കണക്കാക്കാം?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ, താരതമ്യ കമ്പനികൾ എന്നിവ ഉപയോഗിച്ച് റിപ്പോർട്ട് തയ്യാറാക്കാം.'), ('V', 'wide', 'കൃത്യമായ മൂല്യനിർണ്ണയം, നിയമപരമായ ട്രാൻസ്ഫർ ഉറപ്പാക്കും.')],
 'മൂല്യം കൃത്യമായി, ട്രാൻസ്ഫർ\nസുരക്ഷിതം റിപ്പോർട്ട്, നിയമം', topics.CTAS['val'][0], theme='crm',
 cap_ml='ഷെയർ ട്രാൻസ്ഫർ ചെയ്യാൻ ആഗ്രഹമുണ്ടോ? മൂല്യനിർണ്ണയം കൃത്യമായി ചെയ്യണം. VALUATION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Want to transfer shares? Precise valuation is needed. Comment VALUATION.',
 cap_mg='Share transfer vendiyundo? Precise valuation venam. VALUATION comment cheyyu.')

duo('qvd121', 'raising_round', 'B', 'home', 'ഷോപ്പു തുടങ്ങുന്ന സുഹൃത്തിന്\nമൂല്യനിർണ്ണയം?', [('A', 'wide', 'അരുണേ, ഷോപ്പു തുടങ്ങാൻ മൂല്യനിർണ്ണയം വേണ്ടേ?'), ('V', 'V', 'സ്നേഹേ, വ്യവസായം ആരംഭിക്കുമ്പോൾ എന്ത് മൂല്യം വേണം?'), ('A', 'A', 'മൂല്യനിർണ്ണയം ബാങ്ക് ലോൺ, നിക്ഷേപം എന്നിവക്ക് ആവശ്യമാണ്.'), ('V', 'wide', 'മൂല്യം അറിയാതെ ധനസഹായം ലഭിക്കില്ല.')],
 'ഷോപ്പു തുടങ്ങുന്ന സുഹൃത്ത്\nമൂല്യനിർണ്ണയം, സഹായം', topics.CTAS['val'][1], theme='faq',
 cap_ml='ഷോപ്പു തുടങ്ങാൻ ആലോചിക്കുന്ന സുഹൃത്ത് ഉണ്ടോ? മൂല്യനിർണ്ണയം ആദ്യപടി. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Know someone starting a shop? Valuation is the first step. Send this reel to that friend.',
 cap_mg='Shop start cheyyunna friend undo? Valuation first step aanu. Ee reel friendinu send cheyyu.')
