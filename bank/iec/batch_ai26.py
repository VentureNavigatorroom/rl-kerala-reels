# iec: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ied339', 'first_import', 'A', 'metro', 'പഴയ IEC\nഇപ്പോഴും\nഉപയോഗിക്കാമോ?', [('A', 'wide', 'കിരണേ, അഞ്ച് വർഷം മുൻപ് എടുത്ത IEC ഉണ്ട്, അത് വെച്ച് ഇപ്പോൾ ഇറക്കുമതി ചെയ്യാമോ?'), ('V', 'V', 'അഞ്ജലീ, എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഇത് അപ്ഡേറ്റ് ചെയ്തിരുന്നോ?'), ('A', 'A', 'ഇല്ല, ഒരിക്കൽ എടുത്താൽ അത് എപ്പോഴും ആക്ടീവ് ആയിരിക്കും എന്നാണല്ലോ കരുതിയത്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വർഷം തോറും IEC\nഅപ്ഡേറ്റ് ചെയ്യണം', topics.CTAS['iec'][0], theme='new',
 cap_ml='IEC ഒരിക്കൽ എടുത്താൽ കാലാവധി തീരില്ലെങ്കിലും എല്ലാ വർഷവും ഓൺലൈനായി അപ്ഡേറ്റ് ചെയ്യണം. ഇല്ലെങ്കിൽ കോഡ് ഡീആക്ടിവേറ്റ് ആകും. നിങ്ങളുടെ കോഡ് ഇപ്പോൾ ആക്ടീവ് ആണോ?',
 cap_en='IEC never expires but must be updated annually between April and June. If not updated, it will be deactivated. Is your IEC currently active?',
 cap_mg='Ella varshavum IEC update cheyyanam. Ningalude code active aano?')

duo('ied340', 'service_export', 'A', 'library', 'വിദേശ ക്ലയന്റിന്\nബില്ല് ചെയ്യുമ്പോൾ\nIEC വേണോ?', [('A', 'wide', 'അനൂപേ, സോഫ്റ്റ്\u200cവെയർ സേവനം വിദേശത്തേക്ക് നൽകുമ്പോൾ IEC എടുക്കേണ്ട കാര്യമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഗവൺമെന്റ് ആനുകൂല്യങ്ങൾ വേണമെന്നുണ്ടെങ്കിൽ ബില്ല് ചെയ്യുന്ന തിയതിയിൽ IEC കയ്യിലുണ്ടാവണം.'), ('A', 'A', 'പണം ബാങ്കിൽ വരുമ്പോൾ എടുത്താൽ പോരേ, ഇത് നേരത്തെ വേണമെന്ന് അറിഞ്ഞില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സർവീസ് എക്സ്പോർട്ടിനും\nIEC ആവശ്യമാണ്', topics.CTAS['iec'][1], theme='faq',
 cap_ml='സേവന കയറ്റുമതിയിൽ ഫോറിൻ ട്രേഡ് പോളിസി ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ സേവനം നൽകുന്ന സമയത്ത് തന്നെ IEC ഉണ്ടായിരിക്കണം. നിങ്ങൾ വിദേശ ക്ലയന്റുകളുമായി വർക്ക് ചെയ്യുന്നുണ്ടോ?',
 cap_en='For service exports, having an IEC on the date of service is mandatory to claim policy benefits. Are you billing foreign clients for your services?',
 cap_mg='Service export cheyyunnavarkkum IEC upakarapedum. Ningal foreign clientinu bill cheyyunnundo?')

duo('ied342', 'importer', 'A', 'gym', 'ചൈനയിൽ നിന്ന്\nതുണി കൊണ്ടുവന്നാൽ\nക്ലിയറൻസ് കിട്ടുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ചൈനയിൽ നിന്ന് പോളിസ്റ്റർ നൂൽ ഇറക്കുമതി ചെയ്യാൻ നോക്കിയപ്പോൾ ബിഐഎസ് സർട്ടിഫിക്കറ്റ് ചോദിക്കുന്നു.'), ('V', 'V', 'റിയാ, ചില തുണിത്തരങ്ങൾക്ക് ക്വാളിറ്റി കൺട്രോൾ ഓർഡർ ബാധകമാണ്, അത് പരിശോധിച്ചോ?'), ('A', 'A', 'IEC ഉണ്ടെങ്കിൽ എന്തും കൊണ്ടുവരാം എന്നാണ് കരുതിയത്, ഇത് വലിയ പ്രശ്നമായല്ലോ.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഓരോ ഉൽപ്പന്നത്തിനും പ്രത്യേക ഗുണനിലവാര മാനദണ്ഡങ്ങൾ ഉണ്ടാകാം. ഇറക്കുമതിക്ക് മുൻപ് ഇത് പരിശോധിക്കേണ്ടത് നിർബന്ധമാണ്. ഈ വിവരം ഒരു പുതിയ ബിസിനസ്സുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Quality Control Orders (QCO) apply to many imported textiles and yarns. Check for BIS requirements before ordering. Send this to a friend starting a business.',
 cap_mg='Import cheyyumpol BIS rules shradhikkanam. E video oru business friendinu ayachu kodukkoo.')

desk('iek010', 'first_exporter', 'A', 'ഐഇസി എടുത്തു,\nഓർഡർ ഇല്ലെങ്കിൽ?', [('W', 'wide', 'സത്യം പറ, ഐഇസി എടുത്തു, പക്ഷേ ഓർഡർ ഒന്നും വന്നില്ലെങ്കിൽ ഇത് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ ഓരോ വർഷവും ഇത് ഓൺലൈനിൽ അപ്ഡേറ്റ് ചെയ്തിരിക്കണം.'), ('W', 'close', 'ഓർഡർ ഇല്ലെങ്കിലും ഈ അപ്ഡേഷൻ നിർബന്ധമാണോ?'), ('K', 'panel:warning', 'അതെ. റോസ്മേരി ചെയ്തത് പോലെ ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഇത് പുതുക്കിയില്ലെങ്കിൽ ഡീആക്റ്റിവേറ്റ് ആകും.'), ('W', 'think:phone', 'അപ്പോൾ ബിസിനസ് നടന്നില്ലെങ്കിലും ഐഇസി നമ്പർ നഷ്ടപ്പെടുമോ?'), ('K', 'panel:calendar', 'അതെ, ഡിജിഎഫ്ടി പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കയറ്റുമതി തടസ്സപ്പെടും.'), ('W', 'gag:shake', 'സമയത്ത് ചെയ്തില്ലെങ്കിൽ വലിയ പണിയാണല്ലോ ഇത്!'), ('K', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്, വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.')],
 'ഐഇസി അപ്ഡേറ്റ്\nകൃത്യസമയത്ത് ചെയ്യൂ', topics.CTAS['iec'][1], example='റോസ്മേരി', theme='new', opener='calendar',
 cap_ml='ഐഇസി എടുത്തു വെച്ചതുകൊണ്ട് മാത്രം കാര്യമില്ല. കൃത്യസമയത്ത് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ അത് ഡീആക്റ്റിവേറ്റ് ആകും. ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en="Taking an IEC is not enough. If you don't update it between April and June, it will be deactivated. Have you faced this?",
 cap_mg='ഐഇസി അപ്ഡേറ്റ് ചെയ്യാൻ മറന്നാൽ എന്ത് സംഭവിക്കും? നിങ്ങളുടെ അനുഭവങ്ങൾ കമന്റ് ചെയ്യൂ.')

desk('iek011', 'importer', 'A', 'ഐഇസി ഉണ്ടെങ്കിൽ\nഇറക്കുമതി എളുപ്പമാണോ?', [('W', 'wide', 'സത്യം പറ, ഐഇസി കിട്ടി, ചൈനയിൽ നിന്ന് സാധനങ്ങളും ഇറക്കുമതി ചെയ്തു, ഇനി തുറമുഖത്ത് തടസ്സങ്ങൾ വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നിമ്മി എച്ച്എസ് കോഡ് നോക്കാതെ ഓർഡർ ചെയ്താൽ കസ്റ്റംസിൽ കുടുങ്ങും.'), ('W', 'close', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഐഇസി പോരെ?'), ('K', 'panel:docs', 'ഐഇസി എന്നത് തുടക്കം മാത്രമാണ്, ഇറക്കുമതി ചെയ്യുമ്പോൾ കൃത്യമായ നികുതിയും അനുബന്ധ രേഖകളും വേണം.'), ('K', 'panel:notice', 'വരുമ്പോൾ വരുന്ന അധിക ചെലവുകളും ആന്റി ഡംപിങ് ഡ്യൂട്ടിയും മുൻകൂട്ടി നോക്കണം.'), ('W', 'think:laptop', 'കപ്പൽ എത്തുന്നതിന് മുൻപ് തന്നെ രേഖകൾ നൽകേണ്ടതുണ്ടോ?'), ('K', 'panel:clock', 'ഐസ്ഗേറ്റ് പോർട്ടൽ വഴി കപ്പൽ എത്തുന്നതിന്റെ തലേദിവസം തന്നെ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം.'), ('K', 'panel:scale', 'വൈകിയാൽ ഓരോ ദിവസവും വലിയ തുക ഗോഡൗൺ വാടകയായി നൽകേണ്ടി വരും.'), ('W', 'gag:shake', 'ഇത് അറിയാതെ സാധനം വരുത്തിയതുകൊണ്ട് വലിയ ബാധ്യതയായി മാറി!'), ('K', 'wide', 'ഇത് നിങ്ങളും നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'ഇറക്കുമതി ചട്ടങ്ങൾ\nശ്രദ്ധിക്കൂ', topics.CTAS['iec'][1], example='നിമ്മി', theme='new', opener='shop',
 cap_ml='ഇറക്കുമതി ചെയ്യുമ്പോൾ ഐഇസി മാത്രമല്ല വേണ്ടത്. എച്ച്എസ് കോഡും കസ്റ്റംസ് നടപടികളും അറിഞ്ഞിരിക്കണം. ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='Importing goods with just an IEC is not enough. You need to check HS codes, landed costs, and clearance rules.',
 cap_mg='ഇറക്കുമതിയിൽ നിങ്ങൾ നേരിട്ട ബുദ്ധിമുട്ടുകൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.')

