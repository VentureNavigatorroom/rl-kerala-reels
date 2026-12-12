# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd109', 'cafe_owner', 'A', 'office', 'വാട്ടർ ബില്ല് മാത്രം മതിയോ FSSAI-ക്ക്?', [('A', 'wide', 'രാഹുലേ, കഫേയിലെ വെള്ളം ടെസ്റ്റ് ചെയ്ത പേപ്പർ ഇൻസ്പെക്ടർ ചോദിച്ചു.'), ('V', 'V', 'നേഹ, നഗരസഭയുടെ വെള്ളമല്ലേ കഫേയിൽ ഉപയോഗിക്കുന്നത്?'), ('A', 'A', 'അതെ, വാട്ടർ അതോറിറ്റി ബില്ലുണ്ടെങ്കിൽ വേറെ ടെസ്റ്റ് റിപ്പോർട്ട് വേണ്ട.'), ('V', 'wide', 'സ്വകാര്യ ടാങ്കർ വെള്ളമാണെങ്കിൽ ഒരു വർഷത്തിനുള്ളിലെ റിപ്പോർട്ട് കരുതണം.')],
 'വെള്ളത്തിന്റെ ബില്ല് സൂക്ഷിക്കുക\nടെസ്റ്റ് തടസ്സം ഒഴിവാക്കുക', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='കഫേയിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിന് വാട്ടർ അതോറിറ്റി ബില്ലുണ്ടെങ്കിൽ വേറെ പരിശോധനാ റിപ്പോർട്ട് വേണ്ടതില്ല. സ്വകാര്യ സ്രോതസ്സുകളിൽ നിന്നുള്ള വെള്ളമാണെങ്കിൽ ഒരു വർഷത്തിനുള്ളിലെ ലാബ് റിപ്പോർട്ട് വേണം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='If your cafe uses municipal water supply, keeping the water bills is enough for FSSAI compliance. For private water sources, keep a testing report less than a year old. Have questions?',
 cap_mg='Cafe-yil upayogikkunna vellathin municipal bill undenkil vere test report vendathilla. Private supply aanenkil test report kayyil karuthuka. Samsayangal undo?')

duo('fst113', 'spice_exporter', 'A', 'office', '3 കാര്യം: FSSAI ലൈസൻസ് എടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ടേൺഓവർ ഒന്നരക്കോടി വരെയാണെങ്കിൽ രജിസ്ട്രേഷൻ മാത്രം മതി.'), ('V', 'V', 'നേഹ, ഒന്നരക്കോടിക്ക് മുകളിലാണ് വിൽപ്പനയെങ്കിൽ സ്റ്റേറ്റ് ലൈസൻസ് വേണം.'), ('A', 'A', 'ഇറക്കുമതി ചെയ്യുന്ന ബിസിനസുകൾക്ക് സെൻട്രൽ ലൈസൻസാണ് വേണ്ടത്.'), ('V', 'wide', 'ശരിയായ കാറ്റഗറി തിരഞ്ഞെടുത്ത് ബിസിനസ് സുരക്ഷിതമാക്കാം.')],
 'കൃത്യമായ കാറ്റഗറി തിരഞ്ഞെടുക്കൂ\nസുരക്ഷിതമായി ബിസിനസ് ചെയ്യൂ', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='FSSAI അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ അറിയുക. ഒന്നരക്കോടി വരെയുള്ള ടേൺഓവറിന് രജിസ്ട്രേഷനും, ഉയർന്ന തുകയ്ക്ക് ലൈസൻസും വേണം. കൂടുതൽ അറിയാൻ നിങ്ങളുടെ ചോദ്യങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Choose the right FSSAI category based on your business limits: basic registration goes up to Rs 1.5 crore, state licence up to Rs 50 crore, and central licence for higher turnover or importers. Do you need help?',
 cap_mg='FSSAI apply cheyyumbol correct category thiranjedukkuka. 1.5 Crore vare registration mathi. Ithinakkurichu doubt undenkil comment cheyyoo.')
