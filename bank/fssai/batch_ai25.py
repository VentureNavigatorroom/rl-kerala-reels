# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd145', 'cloud_kitchen', 'A', 'office', 'രണ്ടാമത്തെ കിച്ചൺ തുടങ്ങി.\nപഴയ ലൈസൻസ് മതിയോ?', [('A', 'wide', 'രാഹുലേ, ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് വേണം.'), ('V', 'V', 'നേഹ, ഒരു കെട്ടിടത്തിന് ഒരു ലൈസൻസ് മാത്രം.'), ('A', 'A', 'പുതിയ യൂണിറ്റിന് വീണ്ടും അപേക്ഷിക്കുക.'), ('V', 'wide', 'വ്യത്യസ്ത സ്ഥലങ്ങളിൽ ഇത് ബാധകമാണ്.')],
 'ഓരോ പ്രിമിസിസിനും\nവേണം ലൈസൻസ്.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='പുതിയൊരു കിച്ചൺ കൂടി തുടങ്ങുമ്പോൾ ലൈസൻസ് എങ്ങനെയെന്ന് അറിയാമോ? FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Starting a new kitchen branch? Know how licensing works for multiple units. Comment FOOD.',
 cap_mg='Puthiyoru kitchen koodi thudangumbol license enganeyenn ariyo? FOOD ennu comment cheyyu.')

duo('fsd147', 'packaged_food', 'A', 'hospital', 'പാക്കറ്റ് ഫുഡ് വിൽക്കുന്നു.\n14 ഡിജിറ്റ് നമ്പർ ഇല്ലേ?', [('A', 'wide', 'ജോസഫേ, പാക്കറ്റിൽ നമ്പർ നിർബന്ധമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ലെങ്കിൽ കനത്ത നടപടി വരും.'), ('A', 'A', 'ഡെലിവറി ആപ്പിലും നമ്പർ വേണം.'), ('V', 'wide', 'വിൽപനയ്ക്ക് മുൻപ് ഇത് ഉറപ്പാക്കുക.')],
 'പാക്കറ്റ് ഉൽപ്പന്നങ്ങളിൽ\nനമ്പർ ചേർക്കുക.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പാക്കറ്റ് ഭക്ഷണങ്ങൾ വിൽക്കുമ്പോൾ FSSAI നമ്പർ എത്രത്തോളം പ്രധാനം എന്ന് നോക്കൂ.',
 cap_en='Why the FSSAI number is crucial for packaged food sales.',
 cap_mg='Packaged food vilkkumbol FSSAI number ethra pradhaanam enn nookku.')
