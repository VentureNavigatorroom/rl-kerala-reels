# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd067', 'interview_mistake', 'A', 'metro', 'ഇത് വാങ്ങുമോ എന്ന്\nകസ്റ്റമറോട് ചോദിക്കരുത്', [('A', 'wide', 'കിരണേ, പിന്നെ എന്താണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, ഇതിനു മുൻപ് ഇതിനായി പണം മുടക്കിയിട്ടുണ്ടോ എന്ന്.'), ('A', 'A', 'അവരുടെ പഴയ പെരുമാറ്റം നോക്കുക.'), ('V', 'wide', 'ഭാവിയെക്കുറിച്ചുള്ള വാഗ്ദാനങ്ങൾ വിശ്വസിക്കരുത്.')],
 'ചോദിക്കേണ്ടത് മുൻപ്\nഎന്ത് ചെയ്തെന്നാണ്', topics.CTAS['lean'][1], theme='crm',
 cap_ml='കസ്റ്റമറോട് നിങ്ങൾ വാങ്ങുമോ എന്ന് ചോദിക്കരുത്, പകരം അവർ മുൻകാലങ്ങളിൽ എന്ത് ചെയ്തെന്ന് ചോദിക്കുക.',
 cap_en='Never ask if they would buy; ask what they did in the past and what they paid.',
 cap_mg='Customerodu vaangumo ennu chodikkuka alla, munpu enthuseythu ennu chodikku.')
