# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swt046', 'agency_equity', 'B', 'home', '3 കാര്യം: ഷെയർ നൽകും മുമ്പ്', [('A', 'wide', 'അരുണേ, ആർക്കെങ്കിലും ഷെയർ കൊടുക്കും മുൻപ് മൂന്ന് കാര്യം നോക്കൂ.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം വെസ്റ്റിംഗ് കൃത്യമാണോ എന്ന് പരിശോധിക്കുക.'), ('A', 'A', 'രണ്ടാമതായി ഐപി കമ്പനിയുടെ പേരിൽ ആണെന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'അവസാനമായി ലീവർ വ്യവസ്ഥകൾ കരാറിൽ ഉണ്ടെന്ന് നോക്കുക.')],
 'കരാർ കൃത്യമായാൽ\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['sweat'][1], theme='tip',
 cap_ml='ബിസിനസ്സിൽ ഷെയർ നൽകും മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ഉറപ്പായും പരിശോധിക്കുക. ഇതുപോലുള്ള ടിപ്പുകൾക്കായി ഒപ്പം നിൽക്കൂ.',
 cap_en='Always check these three things before giving shares in your business. Follow for more useful tips.',
 cap_mg='ബിസിനസ്സിൽ ഷെയർ നൽകും മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ഉറപ്പായും പരിശോധിക്കുക. Follow for more useful tips.')

toon('swx12', 'dev_for_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'ഷെയർ കിട്ടുമ്പോൾ\nടാക്സ് വരുമോ?', [('A', 'സൗജന്യമായോ കുറഞ്ഞ വിലയ്ക്കോ ഷെയർ കിട്ടുമ്പോൾ ടാക്സ് വരുമോ മരിയേ?'), ('C', 'അതെ ഡെന്നിസ്, ഷെയർ സ്വീകരിക്കുന്ന വ്യക്തിക്ക് അതിന്മേൽ ടാക്സ് ബാധ്യത വരാം.'), ('A', 'അമ്മൂമ്മേ, എൻ ആർ ഐ ആണ് റിസീവർ എങ്കിലോ?'), ('B', 'അവർക്ക് ഫെമ ചട്ടങ്ങൾ കർശനമായി പാലിക്കേണ്ടതുണ്ട്.')],
 {'title': 'ടാക്സും ഫെമയും', 'rows': [('സ്വീകർത്താവ്', 'ടാക്സ് ബാധ്യത വരാം'), ('എൻ ആർ ഐ', 'ഫെമ ചട്ടങ്ങൾ പാലിക്കണം'), ('നിയമം', 'കൃത്യമായി പരിശോധിക്കുക')], 'total': ('ശ്രദ്ധ', 'വ്യക്തിഗത ടാക്സ്')},
 ['ഷെയർ സ്വീകരിക്കുന്നയാൾക്ക് ടാക്സ് ബാധ്യത ഉണ്ടാകാം.', 'വിദേശത്തുള്ളവർക്ക് ഫെമ നിയമങ്ങൾ ബാധകമാണ്.'],
 'ടാക്സ് നിയമങ്ങൾ കൂടി\nമനസ്സിലാക്കുക.', topics.CTAS['sweat'][1], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=12, next='അടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 12: ഷെയർ സ്വീകരിക്കുന്നയാൾക്ക് വരുന്ന ടാക്സും ഫെമ ചട്ടങ്ങളും അറിയുക. ഇത് സംരംഭകർ അറിഞ്ഞിരിക്കണം. ഫോളോ ചെയ്യൂ!',
 cap_en="Deninis's Share Deal, episode 12: Know about the tax for the receiver and FEMA rules. Follow for more!",
 cap_mg='Deninis-inte Share Deal, episode 12: Share vangunnayalkku varunna tax-um FEMA rules-um ariyu. Follow cheyyu!')

