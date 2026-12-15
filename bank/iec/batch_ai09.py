# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied264', 'service_export', 'A', 'hospital', 'സർവീസ് കയറ്റുമതിക്ക് IEC എപ്പോൾ വേണം?', [('A', 'wide', 'ജോസഫേ, ഞങ്ങൾ സേവനങ്ങൾ വിദേശത്തേക്ക് നൽകി വരുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, സേവനങ്ങൾക്ക് എപ്പോഴാണ് ഈ കോഡ് നിർബന്ധമാകുന്നത്?'), ('A', 'A', 'വിദേശ വ്യാപാര നയത്തിന്റെ ആനുകൂല്യങ്ങൾ എടുക്കുമ്പോൾ വേണം.'), ('V', 'wide', 'ബില്ലിംഗ് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇത് എടുക്കണം.')],
 'നയപരമായ ആനുകൂല്യത്തിന്\nIEC വേണം', topics.CTAS['iec'][0], theme='crm',
 cap_ml='സേവന കയറ്റുമതിയിൽ ആനുകൂല്യങ്ങൾക്കായി IEC എപ്പോഴാണ് വേണ്ടത് എന്ന് അറിയാൻ IEC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know when IEC is needed for service exports. Comment IEC below.',
 cap_mg='Service export-il anugulyangalkkayi IEC eppozhanu vendathu enn ariyane IEC enn comment cheyyu.')
