# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd104', 'trader_ud', 'B', 'rooftop', 'ചില്ലറ വ്യാപാര കട ഉദ്യം', [('A', 'wide', 'ശ്യാമേ, വ്യാപാര സ്ഥാപനത്തിന് ഉദ്യം എടുക്കാമോ\nഎന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'ആര്യേ, തീർച്ചയായും, റീട്ടെയിൽ വ്യാപാരികൾക്കും\nഉദ്യം രജിസ്ട്രേഷൻ ലഭിക്കും.'), ('A', 'A', 'എന്നാൽ മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ്.'), ('V', 'wide', 'മറ്റ് ആനുകൂല്യങ്ങൾ ലഭിക്കില്ല.')],
 'വ്യാപാര സ്ഥാപനങ്ങൾക്കും\nഉദ്യം എടുക്കാം ഇപ്പോൾ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എന്തിനാണ് ഉപയോഗപ്പെടുന്നത്? നിങ്ങളുടെ അഭിപ്രായങ്ങൾ താഴെ പങ്കുവെക്കൂ.',
 cap_en='What is Udyam registration useful for retail traders? Share your thoughts below.',
 cap_mg='Retail vyaparikalukku Udyam registration enthinanu upayogappedunnathu? Ningalude abhiprayangal kkeezhil pankuvechu.')
