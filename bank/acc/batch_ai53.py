# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd251', 'nil_filer', 'A', 'office', 'വിൽപന ഇല്ലെങ്കിലും\nGST റിട്ടേൺ\nനൽകേണ്ടതുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, വിൽപന ഒന്നും നടക്കാത്ത മാസം ജി.എസ്.ടി റിട്ടേൺ കൊടുക്കേണ്ടതില്ലെന്ന് പലരും കരുതുന്നു.'), ('V', 'V', 'നേഹ, വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകേണ്ടതുണ്ട്.'), ('A', 'A', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ പോർട്ടൽ തടസ്സപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ഓരോ മാസവും കൃത്യമായി നിൽ റിട്ടേൺ ഫയൽ ചെയ്യുക.')],
 'വിൽപന ഇല്ലെങ്കിലും\nറിട്ടേൺ മുടക്കരുത്', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വിൽപന ഇല്ലാത്ത മാസങ്ങളിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് പോർട്ടൽ തടസ്സപ്പെടുന്നത് ഒഴിവാക്കാൻ സഹായിക്കും.\nകൂടുതൽ വിവരങ്ങൾക്ക് എസിടൗണ്ട്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Nil GST returns must be filed even when there are no sales during the month.',
 cap_mg='Vilpana illatha masangalilum GST return nalkendathundu.')

duo('acd254', 'notice_holder', 'A', 'hospital', 'കടയിൽ സെയിൽസ്\nഇല്ലെങ്കിലും\nറിട്ടേൺ വേണോ?', [('A', 'wide', 'ജോസഫേ, ബിസിനസ് നടക്കാത്ത കാലഘട്ടത്തിലും ജി.എസ്.ടി കണക്കുകൾ നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, വരുമാനം ഇല്ലെങ്കിലും അക്കൗണ്ട്സ് കൃത്യമായി സൂക്ഷിക്കണം.'), ('A', 'A', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ നിയമപരമായ നോട്ടിസുകൾ വരാം.'), ('V', 'wide', 'ഓരോ മാസത്തെയും വിവരങ്ങൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.')],
 'വരുമാനം ഇല്ലെങ്കിലും\nറിട്ടേൺ നിർബന്ധം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസിൽ സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ കൃത്യമായി നൽകേണ്ടതുണ്ട്.\nകൂടുതൽ അറിയാൻ എസിടൗണ്ട്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='GST returns are mandatory even if there are no sales in the business.',
 cap_mg='Business-il sales illengilum GST return nalkendathundu.')
