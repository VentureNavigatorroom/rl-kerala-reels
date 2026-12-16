# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd161', 'family_money', 'B', 'home', 'അമ്മാവൻ തന്ന പൈസയ്ക്ക്\nഓഹരി കൊടുത്തില്ലെങ്കിൽ\nബിസിനസ് പൂട്ടുമോ?', [('A', 'wide', 'അരുണേ, ബന്ധുക്കളുടെ പണം വാങ്ങി ബിസിനസ് തുടങ്ങിയതാണ്.'), ('V', 'V', 'സ്നേഹേ, അതിന് എന്തെങ്കിലും പേപ്പറുകൾ വേണോ?'), ('A', 'A', 'കുടുംബത്തിന്റെ പണമായാലും ഷെയറും കരാറും വേണം.'), ('V', 'wide', 'നിയമപരമായി മുന്നോട്ട് പോയാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'ബന്ധുക്കളുടെ പണവും\nകരാറിലൂടെ നൽകുക', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങി ബിസിനസ് തുടങ്ങുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം? വ്യക്തമായ കരാർ ഉണ്ടാക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം. വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Taking money from family for your business? Learn why proper agreements and shares are essential. Comment below to know more.',
 cap_mg='Kudumbathil ninnu panam vangi business thudangumbol enthu sradhikkanam? Comment cheyyoo.')

duo('vd162', 'family_money', 'A', 'metro', 'സൗഹൃദത്തിന്റെ പുറത്ത്\nപണം വാങ്ങി;\nകരാർ ഉണ്ടാക്കിയില്ലേ?', [('A', 'wide', 'കിരണേ, കൂട്ടുകാരൻ തന്ന പണത്തിന് പേപ്പർ ഒന്നും വെച്ചില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇത് പിന്നീട് പ്രശ്നമാകുമോ?'), ('A', 'A', 'എത്ര അടുത്ത ആളായാലും രേഖകൾ നിർബന്ധമാണ്.'), ('V', 'wide', 'സുതാര്യതയാണ് ബിസിനസിന്റെ വിജയം.')],
 'ബന്ധങ്ങൾ എന്തുമായാലും\nകരാർ വേണം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='സുഹൃത്തുക്കളിൽ നിന്നും ബന്ധുക്കളിൽ നിന്നും പണം വാങ്ങുമ്പോൾ എന്ത് കരാർ വേണം? വ്യക്തത വരുത്താൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Taking money from friends or family? Why proper documentation protects everyone. Comment below.',
 cap_mg='Suhhruthukkalil ninnu panam vangumbol enthu karar venam? Comment cheyyoo.')
