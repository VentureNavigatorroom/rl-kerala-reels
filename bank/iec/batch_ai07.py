# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied253', 'first_exporter', 'A', 'office', 'ആദ്യം ചെയ്യേണ്ടത്\nഐഇസി കോഡ്\nഎടുക്കലാണ്.', [('A', 'wide', 'രാഹുലേ, വിദേശത്തേക്ക് ഉൽപ്പന്നങ്ങൾ അയക്കാൻ നോക്കുമ്പോൾ കസ്റ്റംസ് തടയും.'), ('V', 'V', 'നേഹ, ബിസിനസ് പാൻ കാർഡുമായി ഇത് ബന്ധിപ്പിച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'ഡിജിഎഫ് ടി പോർട്ടലിൽ ഓൺലൈനായി ആണ് ഇത് കിട്ടുന്നത്.'), ('V', 'wide', 'പത്ത് അക്കമുള്ള ഈ നമ്പർ കയറ്റുമതിക്ക് നിർബന്ധമാണ്.')],
 'കയറ്റുമതിക്ക്\nഐഇസി വേണം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ നോക്കുമ്പോൾ ഐഇസി കോഡ് എങ്ങനെയെടുക്കുമെന്ന് പലർക്കും സംശയമുണ്ട്. കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഇത് വളരെ പ്രധാനപ്പെട്ടതാണ്. ഈ റീൽ ഉപകാരപ്പെടുമെന്ന് തോന്നുന്ന കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Exporting goods abroad requires an Import Export Code linked to your business PAN. Share this reel with someone starting their export journey.',
 cap_mg='Videshathekku sadhanangal ayakkan nokkumbol IEC code enganeyedukkuvanennu samshayam undo? Share this reel with a friend starting export.')

duo('ied254', 'importer', 'B', 'office', 'ഐഇസി കോഡ്\nകാലഹരണപ്പെടാറായോ?', [('A', 'wide', 'രാഹുലേ, കഴിഞ്ഞ വർഷം എടുത്ത കോഡ് ഈ വർഷം ഉപയോഗിക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'നേഹ, ഇത് ഇടയ്ക്ക് ഡിആക്ടിവേറ്റ് ആകാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള മാസങ്ങളിൽ ഇത് അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഓൺലൈൻ വഴി ചെയ്യാവുന്ന ഈ നടപടി മുടക്കരുത്.')],
 'കൃത്യസമയത്ത്\nഅപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഐഇസി കോഡ് കാലാവധി തീരുന്നതിന് മുൻപ് എന്ത് ചെയ്യണം? ഈ വിവരം അറിയേണ്ട സുഹൃത്തുക്കൾക്ക് റീൽ അയച്ചുകൊടുക്കൂ.',
 cap_en='Import Export Codes need annual updates between April and June to avoid deactivation. Share this reel with someone who has an active code.',
 cap_mg='IEC code annual update cheyyunnathu engane? Share this reel with a business owner friend.')

