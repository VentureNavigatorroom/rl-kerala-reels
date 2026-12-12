# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd052', 'twenty_staff', 'A', 'library', 'ലേബർ കോഡുകൾ എന്താണെന്ന് അറിയാമോ?', [('A', 'wide', 'അനൂപേ, പുതിയ ലേബർ കോഡുകൾ വന്നു എന്ന് കേട്ടു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതുകൊണ്ട് നമ്മുടെ ചെറിയ കടയ്ക്ക് എന്ത് മാറ്റം?'), ('A', 'A', 'ചട്ടങ്ങൾ കൃത്യമായി പാലിച്ചില്ലെങ്കിൽ പരിശോധന വരും.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിച്ചാൽ ടെൻഷൻ ഒഴിവാക്കാം.')],
 'ലേബർ കോഡുകൾ അറിയുക\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['pay'][1], theme='crm',
 cap_ml='പുതിയ ലേബർ കോഡുകളെക്കുറിച്ച് അറിയാമോ? ചെറിയ സ്ഥാപനങ്ങളും നിയമങ്ങൾ അറിഞ്ഞിരിക്കേണ്ടത് എ്ന്ത് കൊണ്ടാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know about the new labour codes? Why small businesses must stay aware of them. Comment below.',
 cap_mg='പുതിയ ലേബർ കോഡുകളെക്കുറിച്ച് അറിയാമോ? ചെറിയ സ്ഥാപനങ്ങളും നിയമങ്ങൾ അറിഞ്ഞിരിക്കേണ്ടത് എ്ന്ത് കൊണ്ടാണ്? കമന്റ് ചെയ്യൂ.')
