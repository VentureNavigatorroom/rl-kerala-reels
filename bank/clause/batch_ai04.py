# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld042', 'dev_contract', 'A', 'office', 'സോഫ്റ്റ്\u200cവെയർ വർക്ക് ഡെലിവറി വൈകുന്നു', [('A', 'wide', 'രാഹുലേ, ഡെഡ്\u200cലൈൻ എന്താണെന്ന് കരാറിൽ എഴുതിയില്ല.'), ('V', 'V', 'നേഹ, അതുകൊണ്ട് പണി വൈകിയാലും പ്രശ്നമില്ലെന്നാണോ?'), ('A', 'A', 'കൃത്യമായ തീയതികൾ കരാറിൽ ഉണ്ടാകണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ പണം കിട്ടാൻ മാസങ്ങൾ കാക്കണം.')],
 'ഡെഡ്\u200cലൈൻ ഇല്ലാത്ത കരാറുകൾ\nവലിയ ബാധ്യതയാകാം', topics.CTAS['clause'][1], theme='new',
 cap_ml='കരാറിൽ ഡെഡ്\u200cലൈൻ ഇല്ലാതിരുന്നാൽ പണികൾ വൈകിയാലും ചോദ്യം ചെയ്യാൻ പ്രയാസമാണ്. ഓരോ ഘട്ടത്തിന്റെയും തീയതികൾ വ്യക്തമായി എഴുതുക. നിങ്ങളുടെ ബിസിനസിൽ ഇത് പാലിക്കാറുണ്ടോ?',
 cap_en='Without clear deadlines in agreements, project delays are hard to address. Always specify timelines clearly. Do you include milestones in your contracts?',
 cap_mg='കരാറിൽ ഡെഡ്\u200cലൈൻ ഇല്ലെങ്കിൽ പണികൾ വൈകിയാൽ ബുദ്ധിമുട്ടാകും. തീയതികൾ കൃത്യമായി എഴുതുക. നിങ്ങൾ ഇത് കരാറിൽ ഉൾപ്പെടുത്താറുണ്ടോ?')
