# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd163', 'nil_filer', 'A', 'office', 'സെയിൽസ് ഇല്ലെങ്കിലും\nGST റിട്ടേൺ\nകൊടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, വ്യാപാരം ഒന്നും നടക്കാത്ത മാസം ജിഎസ്ടി റിട്ടേൺ കൊടുക്കേണ്ടതില്ലെന്ന് പലരും കരുതുന്നു.'), ('V', 'V', 'നേഹ, വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('A', 'A', 'ബില്ലുകൾ ഒന്നും ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി സമർപ്പിക്കേണ്ടതാണ്.'), ('V', 'wide', 'മറന്നാൽ പോർട്ടൽ ബ്ലോക്ക് ആകാം.')],
 'മറക്കരുത് നിൽ റിട്ടേൺ\nകൃത്യമായി നൽകുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='വ്യാപാരം ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് മറന്നാൽ പിന്നീട് പോർട്ടൽ ബ്ലോക്ക് ആകാൻ സാധ്യതയുണ്ട്.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Nil returns are still mandatory even without sales. Missing them can block your portal.\nWhat is your doubt regarding this? Comment below, we will make a reel for good questions.',
 cap_mg='Vyaaparam illenkilum GST return nalkendathundu. Idhu marannal portal block aakam.\nNingalkku ithil enthu samshayamanu? Comment cheyoo, nalla chodyangalkku njangal reel cheyyum')
