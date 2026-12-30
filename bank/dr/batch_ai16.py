# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd115', 'messy_docs', 'A', 'library', 'ഫയലുകൾ ചിതറി കിടന്നാൽ ഡാറ്റ റൂം\nപരാജയമാകും', [('A', 'wide', 'അനൂപേ, ആവശ്യത്തിന് രേഖകൾ കയ്യിൽ ഇല്ലെങ്കിൽ വലിയ കുഴപ്പമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ പേപ്പറുകളും എവിടെയാണെന്ന് ആർക്കുമറിയില്ല.'), ('A', 'A', 'പെൻഡിങ് ഫയലുകളും അനുമതികളും ഉടൻ ശരിയാക്കണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത രേഖകൾ വലിയ തടസ്സമാണ്.')],
 'കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുക,\nപ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['dr'][0], theme='crm',
 cap_ml='രേഖകൾ ചിതറി കിടക്കുന്നത് ഡാറ്റ റൂമിനെ ബാധിക്കും. പെൻഡിങ് ഫയലുകൾ സമയത്ത് തീർക്കുക. നിങ്ങളുടെ രേഖകൾ എല്ലാം കൃത്യമാണോ?',
 cap_en='Messy documents will ruin your data room setup. Clear pending files on time. Are all your documents properly organized?',
 cap_mg='Rekhakal chithari kidakkunnathu data room-ne badhikkum. Pending files samayathu theerkkuka. Ningalude rekhakal ellam kruthyamano?')
