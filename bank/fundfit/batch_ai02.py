# fundfit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk


duo('ffd032', 'direct_import', 'A', 'metro', 'നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ\nഏത് രേഖ വേണം?', [('A', 'wide', 'കിരണേ, വിദേശത്ത് നിന്ന് സാധനങ്ങൾ നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ ആദ്യം ഏത് രേഖ വേണം?'), ('V', 'V', 'അഞ്ജലീ, ഇറക്കുമതിക്ക് IEC അഥവാ ഇമ്പോർട്ട് എക്സ്പോർട്ട് കോഡ് നിർബന്ധമാണ്.'), ('A', 'A', 'കസ്റ്റംസ് ഡ്യൂട്ടിയും ഉൽപ്പന്ന നിയമങ്ങളും മുൻകൂട്ടി അറിയണം.'), ('V', 'wide', 'ശരിയായ രേഖകളില്ലാതെ സാധനങ്ങൾ തുറമുഖത്ത് കുടുങ്ങരുത്.')],
 'ഇറക്കുമതിക്ക് മുമ്പ്\nIEC എടുക്കൂ', topics.CTAS['fundfit'][1], theme='new',
 cap_ml='വിദേശത്ത് നിന്ന് നേരിട്ട് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യാൻ IEC അഥവാ Import Export Code അത്യാവശ്യമാണ്. കസ്റ്റംസ് നിയമങ്ങളും തീരുവകളും മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് ബിസിനസ് തടസ്സമില്ലാതെ നടക്കാൻ സഹായിക്കും.',
 cap_en='Direct import of stock requires an Import Export Code (IEC). Check product rules and customs duties beforehand.',
 cap_mg='Videshathu ninnu nerittu saathangalkku irakkumathi cheyyaan IEC athyaavashyamaanu. Customs niyamangalum thheeruvakalum munkootti manassilaakkukayaanu nallath.')

