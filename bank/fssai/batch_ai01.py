# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd021', 'spice_exporter', 'B', 'metro', 'ഇറക്കുമതി ബിസിനസിന് \nഏത് FSSAI വേണം?', [('A', 'wide', 'കിരണേ, വിദേശത്ത് നിന്ന് ഫുഡ് ഐറ്റംസ് കൊണ്ടുവരാൻ പ്ലാനുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇറക്കുമതി ചെയ്യുന്നവർക്ക് ടേൺഓവർ നോക്കാതെ സെൻട്രൽ ലൈസൻസ് വേണം.'), ('A', 'A', 'അപ്പോൾ രജിസ്ട്രേഷനോ സ്റ്റേറ്റ് ലൈസൻസോ പോരേ?'), ('V', 'wide', 'ഇല്ല, ഇംപോർട്ടർമാർക്ക് എപ്പോഴും സെൻട്രൽ ലൈസൻസ് നിർബന്ധമാണ്.')],
 'ഇംപോർട്ട് ബിസിനസിന് \nസെൻട്രൽ ലൈസൻസ്', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷണസാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുന്ന ബിസിനസ് ആണോ നിങ്ങൾ പ്ലാൻ ചെയ്യുന്നത്? ടേൺഓവർ എത്ര കുറവാണെങ്കിലും സെൻട്രൽ ലൈസൻസ് എടുക്കണം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Planning a food import business? You must get a Central License regardless of your turnover. Do you have any doubts?',
 cap_mg='Bhakshana sadhanangal irakkumathi cheyyunna business aano ningal plan cheyyunnathu? Turnover ethra kuravaanenghilum Central License edukkanam. Samshayanfhal undo?')

duo('fsd023', 'cloud_kitchen', 'B', 'rooftop', 'ഒരു ലൈസൻസിൽ \nരണ്ട് യൂണിറ്റ് നടക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, രണ്ടാമത്തെ കിച്ചൺ തുടങ്ങുകയാണ്, പഴയ ലൈസൻസ് മതിയല്ലോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, ഓരോ യൂണിറ്റിനും പ്രത്യേകമായി ലൈസൻസ് എടുക്കണം.'), ('A', 'A', 'ഒരേ അഡ്രസ്സിൽ ഒന്നിലധികം ലൈസൻസ് എടുക്കാൻ പറ്റില്ല.'), ('V', 'wide', 'സ്ഥലം മാറുകയാണെങ്കിൽ അതേ നമ്പർ നിലനിർത്താൻ സാധിക്കും.')],
 'ഓരോ യൂണിറ്റിനും \nപ്രത്യേക ലൈസൻസ്', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ഫുഡ് ബിസിനസ് വികസിപ്പിക്കുകയാണോ? ഓരോ പുതിയ യൂണിറ്റിനും പ്രത്യേക FSSAI ലൈസൻസ് ആവശ്യമാണ്. ക്ലൗഡ് കിച്ചണുകൾക്കും ഇത് ബാധകമാണ്. കൂടുതൽ അറിയണോ?',
 cap_en='Expanding your food business? Every new unit requires a separate FSSAI license. This applies to cloud kitchens too. Want to know more?',
 cap_mg='Ningalude food business vikasipikkukayano? Oro puthiya unit-inum prathyekam FSSAI license aavashyamannu. Cloud kitchen-ukalkkum ithu baadhakamaannu. Kooduthal ariyanno?')
