# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd088', 'returnee_expand', 'B', 'home', 'PMEGP വഴി പുതിയ\nയൂണിറ്റ് തുടങ്ങാൻ\nആലോചിക്കുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ പദ്ധതികൾക്കായി ഈ ലോൺ നോക്കാം.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ ഇപ്പോൾ പുതിയ അപേക്ഷകൾ ലഭ്യമല്ല.'), ('A', 'A', 'പോർട്ടൽ തൽക്കാലം പ്രവർത്തിക്കുന്നില്ല.'), ('V', 'wide', 'പ്രൊജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കിൽ ചോദിക്കുക.')],
 'പദ്ധതി തടസ്സപ്പെടുമ്പോൾ\nമറ്റു വഴികൾ മുൻകൂട്ടി കാണുക.', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='PMEGP പോർട്ടൽ തൽക്കാലം ലഭ്യമല്ലാത്ത സമയത്ത് പ്രവാസികൾ എന്ത് ചെയ്യണം?',
 cap_en='What returnees should do now that PMEGP fresh applications are paused.',
 cap_mg='PMEGP portal thalkalam labhyamallatha samayathu pravasigal enth cheyyanam?')

duo('ffd089', 'direct_import', 'A', 'metro', 'വിദേശത്ത് നിന്ന് സാധനങ്ങൾ\nനേരിട്ട് ഇറക്കുമതി\nചെയ്യാൻ എന്ത് വേണം?', [('A', 'wide', 'കിരണേ, പുറത്തുനിന്ന് സ്റ്റോക്ക് വരുത്താൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അതിന് ഏത് രേഖയാണ് ആവശ്യം?'), ('A', 'A', 'IEC നിർബന്ധമായും എടുക്കണം.'), ('V', 'wide', 'കസ്റ്റംസ് ഡ്യൂട്ടിയും നിയമങ്ങളും പാലിക്കണം.')],
 'ഇറക്കുമതി ചെയ്യും മുൻപ്\nവേണ്ട രേഖകൾ കരുതുക.', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='നേരിട്ട് ഇറക്കുമതി ചെയ്യുമ്പോൾ ആവശ്യമായ രേഖകളും കസ്റ്റംസ് നിയമങ്ങളും.',
 cap_en='Documents and rules needed when importing stock directly from abroad.',
 cap_mg='Nerittu irakkumathi cheyumbol avasyamaya rekhangalum customs niyamangalum.')
