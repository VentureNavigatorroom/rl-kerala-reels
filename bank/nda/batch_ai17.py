# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd112', 'vendor_supplier', 'B', 'beach', 'സപ്ലയറുമായുള്ള കരാറിൽ\nകാലാവധി ഇല്ലേ?', [('A', 'wide', 'നിഖിലേ, സപ്ലയർക്ക് നൽകിയ ഡിസൈനുകൾ എത്ര കാലം രഹസ്യമായി വെക്കണം?'), ('V', 'V', 'ദിവ്യേ, കരാറിൽ കൃത്യമായ കാലാവധി പറഞ്ഞിട്ടില്ലെങ്കിൽ എന്താകും?'), ('A', 'A', 'NDA-യിൽ വിവരങ്ങൾ രഹസ്യമായി സൂക്ഷിക്കേണ്ട കാലാവധി വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'കാലാവധി കൃത്യമായി നിശ്ചയിച്ചില്ലെങ്കിൽ പ്രശ്നങ്ങൾ ഉണ്ടാകാം.')],
 'കാലാവധി വ്യക്തമാക്കണം\nകരാറുകൾ സുരക്ഷിതമാക്കാൻ', topics.CTAS['nda'][0], theme='new',
 cap_ml='സപ്ലയർമാരുമായി കരാർ ഒപ്പിടുമ്പോൾ കാലാവധി കൃത്യമായി പാലിക്കുക. കൂടുതൽ കാര്യങ്ങൾ അറിയാൻ.',
 cap_en='Always specify a clear duration in your vendor and supplier agreements. Comment below to know more.',
 cap_mg='സപ്ലയർ കരാറിൽ കാലാവധി ഇല്ലെങ്കിൽ എന്താകും? കമന്റ് ചെയ്യൂ.')

