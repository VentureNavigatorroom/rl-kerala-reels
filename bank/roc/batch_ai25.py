# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd154', 'late_filer', 'A', 'metro', 'കമ്പനി ഫയലിംഗ് വൈകിയാൽ പിഴ എത്രയാകും?', [('A', 'wide', 'കിരണേ, തീയതി കഴിഞ്ഞു, ഇനി പിഴ വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, ദിവസം തോറും തുക കൂടുന്നുണ്ടോ?'), ('A', 'A', 'ഓരോ ഫോമിനും ദിവസേന പിഴയുണ്ട്.'), ('V', 'wide', 'വൈകാതെ നടപടികൾ പൂർത്തിയാക്കൂ.')],
 'തീയതി മറക്കരുത്\nകൃത്യസമയത്ത് ഫയൽ ചെയ്യാം', topics.CTAS['roc'][0], theme='new',
 cap_ml='കമ്പനി ഫയലിംഗ് വൈകിയാൽ എത്രത്തോളം ബാധ്യത വരാം? ദിവസേനയുള്ള നിരക്കുകൾ എങ്ങനെ ബാധിക്കുന്നു? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='What happens when company filing is delayed? How do daily late fees accumulate? Send this to a business friend who needs to know.',
 cap_mg='കമ്പനി ഫയലിംഗ് വൈകിയാൽ എത്രത്തോളം ബാധ്യത വരാം? ദിവസേനയുള്ള നിരക്കുകൾ എങ്ങനെ ബാധിക്കുന്നു? Send this to a friend starting a shop.')
