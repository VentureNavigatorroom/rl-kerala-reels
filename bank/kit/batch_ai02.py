# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd006', 'retail_shop', 'B', 'home', 'ഷോപ്പിന് ജി.എസ്.ടി നമ്പർ എപ്പോൾ\nവേണം?', [('A', 'wide', 'അരുണേ, കട തുറന്ന് വിൽപന തുടങ്ങിയ ഉടൻ ജി.എസ്.ടി വേണോ?'), ('V', 'V', 'സ്നേഹേ, പരിധി കടന്നാൽ പിന്നെ നോക്കി നിൽക്കാൻ പറ്റില്ല.'), ('A', 'A', 'വിൽപ്പന പരിധി എത്തുമ്പോൾ അല്ലെങ്കിൽ ഓൺലൈൻ വഴി വിൽക്കുമ്പോൾ ജി.എസ്.ടി നിർബന്ധമാണ്.'), ('V', 'wide', 'ആദ്യമേ നിയമങ്ങൾ അറിഞ്ഞു ചെയ്യുക.')],
 'ശരിയായ വഴിയിൽ\nവ്യാപാരം വളർത്തൂ', topics.CTAS['kit'][1], theme='faq',
 cap_ml='കട തുടങ്ങുമ്പോൾ ജി.എസ്.ടി പരിധിയെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ഷോപ്പ് കിറ്റിനായി കമന്റ് ചെയ്യൂ.',
 cap_en='Many have doubts about GST limits when starting a shop. Comment for the shop kit.',
 cap_mg='KADA THUDANGUMPOL GST PARUDHIYAKURICHU SANSHAYAMUNDU. SHOP KITIKKAYI COMMENT CHEYYU.')

duo('ktt008', 'tech_startup', 'B', 'rooftop', '3 കാര്യം സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ\nനോക്കൂ', [('A', 'wide', 'ശ്യാമേ, ടെക് സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ പ്രൈവേറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം.'), ('V', 'V', 'ആര്യേ, ഫൗണ്ടർമാർ തമ്മിൽ കരാർ ഒപ്പിട്ടിട്ടുണ്ടോ?'), ('A', 'A', 'ആദ്യം തന്നെ കമ്പനി രജിസ്ട്രേഷനും ഡീപ്ത് രേഖകളും ശരിയാക്കണം.'), ('V', 'wide', 'ശരിയായ അടിത്തറയോടെ കമ്പനി വളർത്തുക.')],
 'മികച്ച ആശയവുമായി\nമുന്നോട്ട് പോകൂ', topics.CTAS['kit'][1], theme='tip',
 cap_ml='ടെക് സ്റ്റാർട്ടപ്പ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Key things to know when starting a tech startup. Comment for details.',
 cap_mg='TECH STARTUP THUDANGUMPOL ARINJIRIKKENDAVAY. KUDUTHAL VIVARANGALKKAYI COMMENT CHEYYU.')

duo('ktd009', 'exporter', 'A', 'office', 'വിദേശത്തേക്ക് കയറ്റുമതി ചെയ്യാൻ\nഐ.ഇ.സി വേണം', [('A', 'wide', 'രാഹുലേ, കേരളത്തിൽ നിന്ന് വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കണം.'), ('V', 'V', 'നേഹ, കസ്റ്റംസ് ക്ലിയറൻസിന് എന്ത് രേഖയാണ് വേണ്ടത്?'), ('A', 'A', 'ഡി.ജി.എഫ്.ടിയിൽ നിന്ന് ഐ.ഇ.സി കോഡ് എടുക്കണം.'), ('V', 'wide', 'കയറ്റുമതിക്ക് ഈ നമ്പർ നിർബന്ധമാണ്.')],
 'കയറ്റുമതി രംഗത്ത്\nവിജയം കണ്ടെത്തൂ', topics.CTAS['kit'][1], theme='crm',
 cap_ml='കയറ്റുമതി രംഗത്തേക്ക് കടക്കുന്നവർക്ക് ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണ്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Documents needed for export business. Comment to know more.',
 cap_mg='EXPORT BUSINESSINU AAVASHYAMAYA DOCUMENTS. KUDUTHAL ARIYAN COMMENT CHEYYU.')

duo('ktd010', 'clinic_owner', 'B', 'hospital', 'ക്ലിനിക്ക് തുടങ്ങാൻ അനുമതി വേണം', [('A', 'wide', 'ജോസഫേ, പുതിയ ക്ലിനിക്ക് തുടങ്ങാൻ എന്തൊക്കെ ലൈസൻസുകൾ വേണം?'), ('V', 'V', 'ലക്ഷ്മീ, ആരോഗ്യ വകുപ്പിന്റെ അനുമതി എപ്പോൾ കിട്ടും?'), ('A', 'A', 'ക്ലിനിക്കൽ എസ്റ്റാബ്ലിഷ്\u200cമെന്റ് ആക്ട് പ്രകാരം രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'ബയോമെഡിക്കൽ മാലിന്യ സംസ്കരണവും ഉറപ്പാക്കണം.')],
 'ആരോഗ്യ സേവനങ്ങൾ\nനിയമപരമായി നടത്തൂ', topics.CTAS['kit'][1], theme='faq',
 cap_ml='ക്ലിനിക്ക് തുടങ്ങുമ്പോൾ ആവശ്യമായ ലൈസൻസുകളെക്കുറിച്ച് അറിയുക. ഷോപ്പ് കിറ്റിനായി കമന്റ് ചെയ്യൂ.',
 cap_en='Know about the licenses needed to start a clinic. Comment for the shop kit.',
 cap_mg='CLINIC THUDANGUMPOL AAVASHYAMAYA LICENSES. SHOP KITIKKAYI COMMENT CHEYYU.')

duo('ktd011', 'manufacturer', 'B', 'office', 'നിർമ്മാണ യൂണിറ്റിന് മലിനീകരണ\nനിയന്ത്രണ ബോർഡ് അനുമതി', [('A', 'wide', 'രാഹുലേ, ചെറുകിട നിർമ്മാണ യൂണിറ്റ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'നേഹ, ഫാക്ടറി ലൈസൻസ് എപ്പോൾ എടുക്കണം?'), ('A', 'A', 'മലിനീകരണ നിയന്ത്രണ ബോർഡിന്റെ സമ്മതപത്രം നിർബന്ധമാണ്.'), ('V', 'wide', 'വ്യവസായ വകുപ്പിന്റെ ഉദ്യം രജിസ്ട്രേഷനും എടുക്കുക.')],
 'ഉത്പാദനം തുടങ്ങും മുൻപ്\nരേഖകൾ ശരിയാക്കൂ', topics.CTAS['kit'][1], theme='new',
 cap_ml='നിർമ്മാണ യൂണിറ്റുകൾ തുടങ്ങുമ്പോൾ വേണ്ട അനുമതികൾ എന്തൊക്കെയാണ്. ഷോപ്പ് കിറ്റിനായി കമന്റ് ചെയ്യൂ.',
 cap_en='Permits needed for manufacturing units. Comment for the shop kit.',
 cap_mg='NIRMANA UNITS THUDANGUMPOL VENDU PERMITS. SHOP KITIKKAYI COMMENT CHEYYU.')

