# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd036', 'food_business', 'A', 'office', 'ഫുഡ് ബിസിനസ് തുടങ്ങാൻ ആദ്യം FSSAI\nലൈസൻസ് വേണോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ഫുഡ് ബിസിനസ് തുടങ്ങുമ്പോൾ FSSAI ലൈസൻസ് വളരെ പ്രധാനമാണ്.'), ('V', 'V', 'നേഹ, ഇത് എപ്പോൾ എടുക്കണം എന്ന് പലർക്കും സംശയമുണ്ട്.'), ('A', 'A', 'വിറ്റുവരവ് നോക്കി രജിസ്ട്രേഷനോ ലൈസൻസോ ആണ് എടുക്കേണ്ടത്.'), ('V', 'wide', 'കൃത്യമായ രേഖകളോടെ തുടങ്ങിയാൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം.')],
 'ഫുഡ് ബിസിനസ് തുടങ്ങാൻ\nശരിയായ ലൈസൻസ് നേടുക', topics.CTAS['kit'][0], theme='faq',
 cap_ml='ഫുഡ് ബിസിനസ് തുടങ്ങുമ്പോൾ FSSAI ലൈസൻസ് എങ്ങനെ എടുക്കണം എന്ന് അറിയാമോ? വിവരങ്ങൾ അറിയൂ.',
 cap_en='Starting a food business? Know when you need FSSAI registration or licence.',
 cap_mg='Food business tudangumbo FSSAI licence engane edukkanam ennu ariyo? Vivarangal ariyu.')

duo('ktd037', 'retail_shop', 'B', 'home', 'ഷോപ്പ് തുടങ്ങാൻ ജി.എസ്.ടി നമ്പർ\nഎപ്പോൾ വേണം?', [('A', 'wide', 'അരുണേ, കടകൾ തുടങ്ങുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എപ്പോഴാണ് വേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, പരിധി കടക്കുമ്പോൾ ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'വിറ്റുവരവ് പരിധി എത്തുമ്പോഴോ ഓൺലൈൻ വിൽപന ഉണ്ടെങ്കിലോ വേണം.'), ('V', 'wide', 'ആദ്യഘട്ടത്തിൽ തന്നെ നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.')],
 'കട തുടങ്ങുമ്പോൾ തന്നെ\nജി.എസ്.ടി നിയമങ്ങൾ അറിയുക', topics.CTAS['kit'][1], theme='faq',
 cap_ml='കട തുടങ്ങുമ്പോൾ ജി.എസ്.ടി നമ്പർ എപ്പോൾ എടുക്കണം? വ്യക്തത വരുത്തൂ.',
 cap_en='When is GST registration mandatory for a new retail shop?',
 cap_mg='Shop tudangumbo GST number eppol edukkanam? Vyaktata varuttu.')

duo('ktt042', 'manufacturer', 'B', 'office', '3 കാര്യം നിർമ്മാണ യൂണിറ്റ്\nതുടങ്ങുമ്പോൾ നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ഒരു നിർമ്മാണ യൂണിറ്റ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ടത്.'), ('V', 'V', 'നേഹ, തുടക്കത്തിൽ തന്നെ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ഉദ്യം രജിസ്ട്രേഷൻ, മലിനീകരണ നിയന്ത്രണ ബോർഡ് അനുമതി, ഫാക്ടറി ലൈസൻസ്.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമാക്കിയാൽ നിയമതടസ്സങ്ങൾ ഒഴിവാക്കാം.')],
 'നിർമ്മാണ യൂണിറ്റിനായി\nഈ ഘട്ടങ്ങൾ പാലിക്കുക', topics.CTAS['kit'][1], theme='tip',
 cap_ml='നിർമ്മാണ യൂണിറ്റ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='3 essential steps for starting a manufacturing unit.',
 cap_mg='Nirmmana unit tudangumbo arinjirikkenda moonu pradhana karyangal.')

