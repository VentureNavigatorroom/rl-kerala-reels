# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ied319', 'first_exporter', 'B', 'office', 'കയറ്റുമതിക്ക്\nഐഇസി നമ്പർ\nമാത്രം മതിയോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി വിദേശത്തേക്ക് സാധനം അയച്ചു, ബാങ്കിൽ തടഞ്ഞു.'), ('V', 'V', 'നേഹ, കമ്പനിയുടെ ഐഇസി കോഡ് എടുത്തു വെച്ചിട്ടല്ലേ?'), ('A', 'A', 'അത് പോരാ, കസ്റ്റംസ് പരിശോധനയും എച്ച് എസ് കോഡും വേണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കയറ്റുമതി തുടങ്ങും മുൻപ്\nനിയമങ്ങൾ അറിയുക', topics.CTAS['iec'][0], theme='crm',
 cap_ml='കയറ്റുമതി തുടങ്ങാൻ ഐഇസി മാത്രം പോരാ, ബാക്കി കാര്യങ്ങളും അറിയണം.',
 cap_en='Import Export Code is not enough for export, check all requirements.',
 cap_mg='Export thudangaan IEC mathram pora, vereyum karyangal undu.')

duo('ied320', 'importer', 'A', 'library', 'ഇറക്കുമതിക്ക്\nഐഇസി കോഡ്\nഎങ്ങനെ എടുക്കും?', [('A', 'wide', 'അനൂപേ, ചൈനയിൽ നിന്ന് സാധനം ഇറക്കാൻ നോക്കുമ്പോൾ ആരെങ്കിലും ചോദിക്കുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പാൻ കാർഡുമായി ബന്ധിപ്പിച്ച ഡിജിഎഫ്ടി പോർട്ടൽ വഴിയാണ്.'), ('A', 'A', 'പത്ത് അക്ക കോഡ് ആണ് ഇതിനായി ലഭിക്കുന്നത്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഡിജിഎഫ്ടി പോർട്ടൽ വഴി\nകോഡ് നേടാം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഇറക്കുമതി ചെയ്യാൻ ഡിജിഎഫ്ടി വഴി ഐഇസി കോഡ് എടുക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en='How to get an Import Export Code through the DGFT portal.',
 cap_mg='Irakkumathi cheyyan DGFT vazhi IEC code edukkunnathu engane.')

duo('ied321', 'first_import', 'B', 'rooftop', 'ഐഇസി കോഡ്\nഎപ്പോഴെങ്കിലും\nകാലഹരണപ്പെടുമോ?', [('A', 'wide', 'ശ്യാമേ, കഴിഞ്ഞ വർഷം എടുത്ത കോഡ് ഈ വർഷം പ്രവർത്തിക്കുന്നില്ല.'), ('V', 'V', 'ആര്യേ, എവരി ഇയർ ഇത് അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഏപ്രിൽ മുതൽ ജൂൺ മാസം വരെ ഓൺലൈൻ വഴി അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഓരോ വർഷവും കോഡ്\nതെറ്റാതെ അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഐഇസി കോഡ് ഓരോ വർഷവും സമയത്ത് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ പണി കിട്ടും.',
 cap_en='Update your Import Export Code every year between April and June.',
 cap_mg='IEC code ovvoru varshavum update cheyyanam, illenkil pani kittum.')

duo('ied324', 'service_export', 'A', 'classroom', 'സേവന കയറ്റുമതിക്ക്\nഐഇസി നിർബന്ധമോ?', [('A', 'wide', 'ആദർശേ, വിദേശത്തേക്ക് സോഫ്റ്റ്\u200cവെയർ സേവനം നൽകുന്നു, കോഡ് വേണോ?'), ('V', 'V', 'നിമ്മീ, ആനുകൂല്യങ്ങൾ എടുക്കുമ്പോൾ മാത്രമേ കോഡ് ആവശ്യമുള്ളൂ.'), ('A', 'A', 'ബില്ലിംഗ് നടത്തുന്നതിന് മുൻപ് തന്നെ കോഡ് കരുതുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സേവന കയറ്റുമതിയിലും\nവേണ്ടേ ശ്രദ്ധ', topics.CTAS['iec'][1], theme='new',
 cap_ml='വിദേശത്തേക്ക് സേവനം നൽകുമ്പോൾ ഐഇസി കോഡ് എപ്പോൾ വേണമെന്ന് അറിയാമോ?',
 cap_en='Know when an Import Export Code is required for service exports.',
 cap_mg='Service export cheyvanebol IEC code eppozhanu vendathu?')

duo('iet325', 'first_exporter', 'A', 'office', '3 കാര്യം:\nഐഇസി കോഡ്\nഎടുക്കും മുൻപ്', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് തുടങ്ങുമ്പോൾ തന്നെ കയറ്റുമതിയെ കുറിച്ച് ആലോചിക്കുന്നു.'), ('V', 'V', 'നേഹ, ആദ്യം എന്തൊക്കെയാണ് ചെയ്യേണ്ടത് എന്ന് അറിയാമോ?'), ('A', 'A', 'പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും ഡിജിഎഫ്ടി രജിസ്ട്രേഷനും വേണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ബിസിനസ് വളർത്താൻ\nശരിയായ വഴി നോക്കൂ', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ഐഇസി കോഡിനായി അപേക്ഷിക്കും മുൻപ് ഈ കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക.',
 cap_en='Keep these three things in mind before applying for an IEC.',
 cap_mg='IEC code edukkum munpu ee karyangal arinjirikkuka.')
