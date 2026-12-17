# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied292', 'service_export', 'A', 'hospital', 'സേവനങ്ങൾ വിദേശത്തേക്ക് നൽകുമ്പോൾ', [('A', 'wide', 'ജോസഫേ, സേവനങ്ങൾ വിദേശത്തേക്ക് നൽകുമ്പോൾ'), ('V', 'V', 'ലക്ഷ്മീ, ഇതിന് അനുമതി ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ആനുകൂല്യങ്ങൾ നേടാൻ കോഡ് ആവശ്യമാണ്.'), ('V', 'wide', 'ബില്ല് നൽകുന്നതിന് മുൻപ് ഇത് എടുക്കണം.')],
 'കൃത്യമായ സമയത്ത്\nരേഖകൾ ശരിയാക്കുക', topics.CTAS['iec'][0], theme='new',
 cap_ml='സേവന കയറ്റുമതിയിലെ നിയമങ്ങൾ.\nഈ അറിവ് മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.\nIEC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Service export rules.\nShare this information.\nComment IEC.',
 cap_mg='Sevana kayatumathi niyamangal.\nComment IEC.')

