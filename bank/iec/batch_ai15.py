# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied285', 'handicraft_export', 'A', 'home', 'കൈത്തറി ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യാൻ\nഏത് കോടാണ് വേണ്ടത്?', [('A', 'wide', 'അരുണേ, കൈത്തറി സാധനങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, കസ്റ്റംസ് ക്ലിയറൻസിന് ഏത് രേഖയാണ് പ്രധാനമായും വേണ്ടത്?'), ('A', 'A', 'ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ച ഐഇസി വേണം.'), ('V', 'wide', 'ഓൺലൈൻ വഴി ഇത് എളുപ്പത്തിൽ പുതുക്കാം.')],
 'വർഷാവർഷം\nഐഇസി അപ്ഡേറ്റ് ചെയ്യണം', topics.CTAS['iec'][0], theme='crm',
 cap_ml='കൈത്തറി ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യുന്ന സംരംഭകർ അറിഞ്ഞിരിക്കേണ്ട നിയമപരമായ നടപടിക്രമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Handicraft exporters need to keep their export documents updated. Here is a quick guide.',
 cap_mg='കൈത്തറി ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യുന്ന സംരംഭകർ അറിഞ്ഞിരിക്കേണ്ട നിയമപരമായ നടപടിക്രമങ്ങൾ എന്തൊക്കെയാണ്? Send this to an artisan friend.')

desk('iek008', 'service_export', 'A', 'സോഫ്റ്റ്വെയർ വിദേശത്ത്\nവിൽക്കുമ്പോൾ IEC വേണ്ടേ?', [('W', 'wide', 'സത്യം പറ, വിദേശത്തേക്ക് സോഫ്റ്റ്വെയർ വിൽക്കുമ്പോൾ IEC വേണ്ടേ?'), ('K', 'react:mouth', 'വേണ്ട. പക്ഷേ ബെനിഫിറ്റുകൾക്ക് കയറ്റുമതിക്ക് IEC ആവശ്യമാണ്.'), ('W', 'close', 'അപ്പോൾ എപ്പോൾ എടുക്കണം? ബില്ലിംഗിന് ശേഷമോ?'), ('K', 'panel:calendar', 'സുഹറ പുതിയ ക്ലയന്റുകൾക്ക് ബില്ലിംഗ് ചെയ്യുന്നതിന് മുമ്പ് എടുത്തു.'), ('K', 'panel:phone', 'സേവനം നൽകുന്ന തീയതിയിൽ IEC ഉണ്ടായിരിക്കണം.'), ('W', 'think:cross', 'ഓൾഡ് SEIS സ്കീമിലെ 7% ഡ്യൂട്ടി ക്രെഡിറ്റ് ഇപ്പോഴും കിട്ടുമോ?'), ('K', 'panel:warning', 'ഇല്ല. FTP 2023-ൽ SEIS സ്കീം പൂർണ്ണമായും നിർത്തലാക്കി.'), ('K', 'panel:docs', 'ബെനിഫിറ്റുകൾക്ക് IEC അനിവാര്യമാണ്. അത് ശ്രദ്ധിക്കണം.'), ('W', 'gag:shake', 'എന്നിട്ടെന്ത് ആദ്യം ചെയ്യണം? ഓർഡർ വന്നിട്ട് നോക്കാമോ?'), ('K', 'react:laugh', 'ക്ലയന്റുകൾക്ക് ബില്ലിംഗ് ചെയ്യുന്നതിന് മുൻപ് IEC എടുക്കൂ.'), ('W', 'close', 'ശരി, അപ്പോൾ പ്രശ്നമില്ല. ഫസ്റ്റ് ക്ലയന്റിന് അയക്കാം.')],
 'സേവന കയറ്റുമതി: IEC ആദ്യം\nബില്ലിംഗിന് മുൻപ് എടുക്കൂ', topics.CTAS['iec'][1], example='സുഹറ', theme='crm', opener='laptop',
 cap_ml='സേവന കയറ്റുമതിക്ക് IEC ആവശ്യമാണ്, പക്ഷേ FTP 2023 പ്രകാരം പ്രത്യേക സാഹചര്യങ്ങളിൽ മാത്രം. ബെനിഫിറ്റുകൾക്ക് ഉപയോഗിക്കണമെങ്കിൽ സേവനം നൽകുന്ന ദിവസം IEC ഉണ്ടായിരിക്കണം. SEIS 7% ക്രെഡിറ്റ് ഇപ്പോൾ ഇല്ല. നിങ്ങളുടെ IEC ക്ലയന്റ് ബില്ലിംഗിന് മുൻപ് എടുത്തോ?',
 cap_en='For service exports, IEC is required only if claiming benefits under FTP 2023. It must be held on the date the service is rendered to claim benefits. The old SEIS 7% credit is discontinued. Did you get your IEC before billing foreign clients?',
 cap_mg='Service exporters need IEC only if claiming FTP 2023 benefits. The IEC must exist on the service date to claim them. SEIS 7% credit is no longer available. Have you obtained IEC before billing clients?')

