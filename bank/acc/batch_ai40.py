# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd190', 'nil_filer', 'B', 'office', 'സെയിൽസ് ഇല്ലെങ്കിൽ GST റിട്ടേൺ\nകൊടുക്കേണ്ടതില്ലേ?', [('A', 'wide', 'രാഹുലേ, കച്ചവടം ഇല്ലാത്ത മാസം GST റിട്ടേൺ വെറുതെ വിടാമോ?'), ('V', 'V', 'നേഹ, ഇല്ലെങ്കിൽ വൻ തുക ലേറ്റ് ഫീ വരും.'), ('A', 'A', 'നിൽ റിട്ടേൺ എങ്കിലും കൃത്യമായി പോർട്ടലിൽ നൽകണം.'), ('V', 'wide', 'വ്യാപാരം ഇല്ലെങ്കിലും റിട്ടേൺ ഫയലിംഗ് നിർബന്ധമാണ്.')],
 'വ്യാപാരം ഇല്ലെങ്കിലും\nറിട്ടേൺ കൃത്യമാക്കൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം നടക്കാത്ത മാസങ്ങളിലും GST റിട്ടേൺ നൽകാൻ മറക്കരുത്. നിൽ റിട്ടേൺ നൽകാതിരുന്നാൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Even with zero sales, filing GST nil returns is mandatory to avoid late fees. What doubts do you have on this? Comment below, we will make reels for good questions.',
 cap_mg='Kachavadam nadakkatha maasangalilum GST return nalkaan marakkaruthu. Nil return nalkaathirunnaal late fee nalkeendi varum. Ninkalkku ithil enthu samsayamaanu? Comment cheyyu, nalla chodhyangalkku njangal reel cheyyum.')
