# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd140', 'vendor_deal', 'A', 'office', 'സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാത്ത കരാർ\nനിയമപരമാണോ?', [('A', 'wide', 'രാഹുലേ, വെള്ളക്കടലാസിൽ എഴുതിയ കരാറുകൾക്ക് വിലയുണ്ടോ?'), ('V', 'V', 'നേഹ, കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ഇല്ലാത്ത രേഖകൾ.'), ('A', 'A', 'കോടതിയിൽ തെളിവായി സ്വീകരിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'wide', 'പിഴയും ഡ്യൂട്ടിയും അടച്ചാൽ മാത്രമേ അത് പരിഗണിക്കു.')],
 'സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ,\nകോടതിയിൽ നിൽക്കില്ല.', topics.CTAS['contract'][1], theme='new',
 cap_ml='ശരിയായ സ്റ്റാമ്പ് ഡ്യൂട്ടി അടക്കാത്ത കരാറുകൾ കോടതിയിൽ തെളിവായി സ്വീകരിക്കാൻ തടസ്സങ്ങൾ ഉണ്ടാകാം. ഇ-സ്റ്റാമ്പിംഗ് സൗകര്യം ഇപ്പോൾ ലഭ്യമാണ്.',
 cap_en='Unstamped agreements can be refused as evidence until deficit duty and penalties are paid under the Kerala Stamp Act. Always use proper e-stamping.',
 cap_mg='Stamp illatha agreements courtil evidence aayi edukkan budhimuttanu. E-stamping use cheyyuka.')

