# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd037', 'free_labour_trap', 'A', 'rooftop', 'ആറ് മാസം കഴിഞ്ഞു; ഇന്റേൺ ഫ്രീ ലേബർ!', [('A', 'wide', 'ശ്യാമേ, വെറുതെ ജോലി ചെയ്യിക്കാൻ ഇന്റേൺസിനെ കിട്ടി.'), ('V', 'V', 'ആര്യേ, ഇങ്ങനെ ദിവസവും മുഴുവൻ സമയം പണി എടുപ്പിക്കാമോ?'), ('A', 'A', 'ഫുൾടൈം ജോലി ആണെങ്കിൽ ശരിയായ വേതനം നൽകണം.'), ('V', 'wide', 'ഇന്റേൺഷിപ്പ് ഒരിക്കലും ഫ്രീ ലേബർ ആകരുത്.')],
 'ജോലിക്ക് തക്കതായ\nവേതനം നൽകുക', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേണുകളെ വെച്ച് ഫുൾടൈം ജോലി ചെയ്യിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are the rules when utilizing interns for full-time regular work?',
 cap_mg='ഇന്റേണുകളെ വെച്ച് ഫുൾടൈം ജോലി ചെയ്യിക്കുമ്പോൾ അറിയേണ്ടത്.')

desk('ixk001', 'free_labour_trap', 'A', 'ഇന്റേണ\nഫുൾ ടൈം ജോലിയോ?', [('W', 'wide', 'സത്യം പറ, ഇന്റേൺഷിപ്പ് ഫ്രീ ലേബർ ട്രാപ്പിൽ പെട്ടുപോകുമോ?'), ('K', 'react:shock', 'തീർച്ചയായും. അശ്വതി ഫുൾ ടൈം ജോലിക്കാരെപ്പോലെ വെക്കാൻ പാടില്ല.'), ('W', 'close', 'നീണ്ട നാൾ ജോലി ചെയ്യിച്ചാൽ നിയമം മാറുമോ?'), ('K', 'panel:docs', 'നീണ്ട നാളത്തെ ഫുൾ ടൈം ജോലി ഇന്റേൺഷിപ്പ് അല്ല.'), ('K', 'panel:cross', 'അവരെ വെറുതെ ജോലി ചെയ്യിക്കുന്നത് നിയമവിരുദ്ധമാണ്.'), ('W', 'think:office', 'അപ്പോൾ ഇന്റേണുകൾക്ക് ന്യായമായ വേതനം വേണോ?'), ('K', 'panel:tick', 'സ്ഥിരമായി ജോലി ചെയ്യുന്നവർക്ക് വേതനം നൽകണം.'), ('K', 'panel:shield', 'നിയമങ്ങൾ പാലിക്കുന്നത് ബിസിനസെ സുരക്ഷിതമാക്കും.'), ('W', 'gag:shake', 'ഇനി ഇന്റേണുകളുടെ കാര്യത്തിൽ ശ്രദ്ധിക്കണം.'), ('K', 'wide', 'ശരിയാണ്, നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.'), ('W', 'close', 'തീർച്ചയായും, ഇനി മുതൽ പാലിക്കാം.')],
 'ഇന്റേണുകളെ ഫ്രീ ലേബർ\nആയി ഉപയോഗിക്കരുത്', topics.CTAS['intern'][1], example='അശ്വതി', theme='faq', opener='warning',
 cap_ml='ഇന്റേണുകളെ ഫുൾ ടൈം ജോലിക്കാരെപ്പോലെ പണിയെടുപ്പിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന നിയമങ്ങൾ.',
 cap_en='Understand the rules when interns do long full-time work to avoid legal issues.',
 cap_mg='ഇൻറേണുകളെ നിയമപരമായി കൈകാര്യം ചെയ്യാൻ എങ്ങനെ?')

