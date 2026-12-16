# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd044', 'home_office', 'A', 'home', 'കെ-സ്മാർട്ട് എന്താണെന്ന് അറിയാമോ?', [('A', 'wide', 'അരുണേ, നഗരങ്ങളിൽ ലൈസൻസ് എടുക്കാൻ ഏത് പോർട്ടലാണ്?'), ('V', 'V', 'സ്നേഹേ, കേരളത്തിലെ ടൗണുകളിൽ ഇതിനായി കെ-സ്മാർട്ട് ഉപയോഗിക്കാം.'), ('A', 'A', 'തദ്ദേശ സ്ഥാപന സേവനങ്ങൾ ഓൺലൈനായി ലഭിക്കുന്ന സംവിധാനമാണിത്.'), ('V', 'wide', 'ഇതുവഴി വളരെ എളുപ്പത്തിൽ ലൈസൻസ് എടുക്കാം.')],
 'കെ-സ്മാർട്ട് വഴി\nഎളുപ്പത്തിൽ ചെയ്യാം', topics.CTAS['kl'][1], theme='new',
 cap_ml='നഗരങ്ങളിലെ ലൈസൻസുകൾക്കായി കെ-സ്മാർട്ട് പോർട്ടൽ ഉപയോഗിക്കാം.',
 cap_en='Use the K-SMART portal for municipal licences in Kerala towns.',
 cap_mg='Nagarangalile licencesinaayi K-SMART portal upayogikkam. KSMART എന്ന് കമന്റ് ചെയ്യൂ')

