# gst: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd268', 'new_company', 'A', 'office', 'GST രജിസ്ട്രേഷൻ: 40 ലക്ഷം കടന്നാൽ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ കടയുടെ വരുമാനം 42 ലക്ഷം, GST ഇല്ല.'), ('V', 'V', 'നേഹ, ഇത് നിയമവിരുദ്ധമോ?'), ('A', 'A', 'വസ്തുക്കൾ 40 ലക്ഷം കടന്നാൽ GST രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'അപ്പോൾ ഉടൻ രജിസ്ട്രേഷൻ ചെയ്യാം.')],
 'പിഴ ഒഴിവാക്കൂ\nകാലം നഷ്ടമാക്കരുത്', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വാർഷികം 40 ലക്ഷം കടന്നാൽ GST നിർബന്ധം. രജിസ്ട്രേഷൻ ചെയ്യാതെ പിഴ വരാം. ഇപ്പോൾ ചെയ്യാമോ?',
 cap_en='If your turnover exceeds 40 lakh, GST registration is mandatory. Avoid penalties by registering now. Ready to start?',
 cap_mg='Annual turnover 40 lakh exceed cheythal GST mandatory. Penalty avoid cheyyan registration cheyyu. Ready aayi?')

duo('gd272', 'trader', 'A', 'metro', 'കോംപോസ്സിഷൻ സ്കീം: 1.5 കോടി വരെ?', [('A', 'wide', 'കിരണേ, വാർഷിക വിൽപ്പന 1.2 കോടി, GST ഫോമുകൾ സങ്കീർണ്ണം.'), ('V', 'V', 'അഞ്ജലീ, കോംപോസ്സിഷൻ സ്കീം ഉപയോഗിക്കാമോ?'), ('A', 'A', 'വസ്തുക്കൾക്ക് 1.5 കോടി വരെ, സേവനങ്ങൾക്ക് 50 ലക്ഷം വരെ, ഇത് തിരഞ്ഞെടുക്കാം.'), ('V', 'wide', 'അപ്പൊ ചാർജുകൾ കുറയും.')],
 'ലളിതം, ലാഭം വർദ്ധിപ്പിക്കുക\nഇപ്പോൾ തിരഞ്ഞെടുക്കൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='വാർഷികം 1.2 കോടി വിൽപ്പന, GST ഫോമുകൾ ബുദ്ധിമുട്ട്. കോംപോസ്സിഷൻ സ്കീം 1.5 കോടി വരെ ഉപയോഗിക്കാം. നിങ്ങൾ തിരഞ്ഞെടുക്കുമോ?',
 cap_en='Annual sales of 1.2 crore make GST filing tough. You can opt for the composition scheme up to 1.5 crore. Will you choose it?',
 cap_mg='Annual sales 1.2 crore, GST filing tough. Composition scheme up to 1.5 crore use cheyyam. Choose it?')

