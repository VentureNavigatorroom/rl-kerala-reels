# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd032', 'exporter', 'A', 'office', 'കയറ്റുമതി ചെയ്യാൻ ഐ.ഇ.സി വേണം', [('A', 'wide', 'രാഹുലേ, വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ നോക്കുമ്പോൾ'), ('V', 'V', 'നേഹ, ഏതാണ് ആദ്യം എടുക്കേണ്ട പ്രധാന രേഖ?'), ('A', 'A', 'ഡി.ജി.എഫ്.ടിയിൽ നിന്ന് ഐ.ഇ.സി നമ്പർ വേണം.'), ('V', 'wide', 'കയറ്റുമതിക്കായുള്ള ആദ്യ ചുവടാണിത്.')],
 'കയറ്റുമതിയുടെ തുടക്കം\nഐ.ഇ.സി വഴി', topics.CTAS['kit'][0], theme='faq',
 cap_ml='കയറ്റുമതി തുടങ്ങാൻ ഐ.ഇ.സി നമ്പർ അത്യാവശ്യമാണ്. എന്തൊക്കെ ചെയ്യണം എന്നറിയാൻ എക്സ്പോർട്ട് കിറ്റ് നേടൂ.',
 cap_en='Need an IEC for exporting goods abroad? Get the complete export checklist.',
 cap_mg='Export cheyyan IEC eppozhum thevayanu. Details ariyubnnu EXPORTKIT enn comment cheyoo.')

duo('ktd033', 'tech_startup', 'B', 'rooftop', 'സ്റ്റാർട്ടപ്പിന് കെ.എസ്.യു.എം ഐ.ഇട', [('A', 'wide', 'ശ്യാമേ, പുതിയ ടെക് കമ്പനി തുടങ്ങുമ്പോൾ'), ('V', 'V', 'ആര്യേ, എന്താണ് കെ.എസ്.യു.എം യൂണിക്ക് ഐഡിയുടെ ഗുണം?'), ('A', 'A', 'ഇത് സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിന് സഹായിക്കും.'), ('V', 'wide', 'സർക്കാർ ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ ഇത് വേണം.')],
 'സ്റ്റാർട്ടപ്പുകൾക്ക് വേണ്ടത്\nശരിയായ അംഗീകാരം', topics.CTAS['kit'][0], theme='new',
 cap_ml='കെ.എസ്.യു.എം യൂണിക്ക് ഐഡി നേടുന്നതെങ്ങനെ? ടെക് കിറ്റ് പരിശോധിക്കൂ.',
 cap_en='How does KSUM Unique ID benefit tech startups in Kerala? Find out in our checklist.',
 cap_mg='Tech startup thudangumbol KSUM ID enthanu upayogam? Comment TECHKIT.')

duo('ktd035', 'food_business', 'B', 'metro', 'ഫുഡ് ബിസിനസിന് ലൈസൻസ് എവിടെ?', [('A', 'wide', 'കിരണേ, ഒരു പുതിയ കഫേ അല്ലെങ്കിൽ ബേക്കറി'), ('V', 'V', 'അഞ്ജലീ, തുറക്കുമ്പോൾ എവിടെയാണ് അനുമതി തേടേണ്ടത്?'), ('A', 'A', 'എഫ്.എസ്.എസ്.എ.ഐ രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'പ്രാദേശിക തദ്ദേശ സ്ഥാപന അനുമതിയും നിർബന്ധം.')],
 'ഭക്ഷണശാല തുടങ്ങുമ്പോൾ\nലൈസൻസ് ആദ്യമേ എടുക്കുക', topics.CTAS['kit'][0], theme='faq',
 cap_ml='ഭക്ഷണശാല തുടങ്ങാൻ എഫ്.എസ്.എസ്.എ.ഐ ലൈസൻസ് എവിടെ കിട്ടും? ഫുഡ് കിറ്റ് കമന്റ് ചെയ്യൂ.',
 cap_en='Where to get food licenses for a cafe or bakery? Check out our food kit.',
 cap_mg='Cafe thudangumbol FSSAI license evide kittum? Comment FOODKIT.')
