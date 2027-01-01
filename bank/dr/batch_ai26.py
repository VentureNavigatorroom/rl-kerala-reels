# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd162', 'unregistered_dr', 'B', 'office', 'കമ്പനി രജിസ്ട്രേഷൻ ഇല്ലാതെ\nഡാറ്റ റൂം ഉണ്ടാക്കാമോ?', [('A', 'wide', 'രാഹുലേ, രജിസ്ട്രേഷൻ ഇല്ലാത്ത കമ്പനിക്ക് ഡാറ്റ റൂം ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റർ ചോദിച്ചാൽ എന്ത് കൊടുക്കും?'), ('A', 'A', 'കമ്പനി രജിസ്റ്റർ ചെയ്യാതെ ഡാറ്റ റൂം കൊടുക്കാൻ പറ്റില്ല.'), ('V', 'wide', 'ആദ്യം കമ്പനി രജിസ്റ്റർ ചെയ്യൂ, എന്നിട്ട് ഡാറ്റ റൂം ഉണ്ടാക്കൂ.')],
 'രജിസ്ട്രേഷൻ ഇല്ലാതെ\nഡാറ്റ റൂം ഇല്ല', topics.CTAS['dr'][0], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ ഇല്ലാതെ ഡാറ്റ റൂം ഉണ്ടാക്കാൻ പറ്റില്ല. ഇൻവെസ്റ്റർ ചോദിക്കുമ്പോൾ രേഖകൾ റെഡിയായിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='You cannot create a data room without company registration. Documents must be ready when investors ask. What are your doubts about this?',
 cap_mg='Company registration illathe data room undakkan pattilla. Investor chodikkumbol rekakal ready ayirikkanam. Ningalukku ithil enthu samshayamanu?')
