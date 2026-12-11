# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied216', 'first_exporter', 'A', 'office', 'പാൻ കാർഡിൽ ഒരു IEC മതിയോ?', [('A', 'wide', 'രാഹുലേ, ഒരു ബിസിനസ്സ് പാൻ ഉണ്ടെങ്കിൽ ഒരു കോഡ് പോരേ?'), ('V', 'V', 'നേഹ, എല്ലാ എഞ്ചിനീയറിംഗ് കയറ്റുമതിക്കും അതുതന്നെയല്ലേ?'), ('A', 'A', 'ഒരു പാൻ കാർഡിൽ ഒരെണ്ണം മാത്രമേ നൽകൂ.'), ('V', 'wide', 'കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഈ നമ്പർ നിർബന്ധമാണ്.')],
 'ഒരു പാൻ കാർഡിന്\nഒരു കോഡ് മാത്രം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ബിസിനസ്സ് പാൻ കാർഡിൽ ഒരു കോഡ് മാത്രമേ ലഭിക്കൂ. കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Only one code is issued per business PAN. This is mandatory for customs verification. Send this to your friends.',
 cap_mg='ഒരു ബിസിനസ്സ് പാൻ കാർഡിൽ ഒരു കോഡ് മാത്രമേ ലഭിക്കൂ. കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.')

duo('ied218', 'first_import', 'B', 'metro', 'വ്യക്തിപരമായ ആവശ്യത്തിന് കോഡ് വേണോ?', [('A', 'wide', 'കിരണേ, സ്വന്തം ഉപയോഗത്തിന് സാധനങ്ങൾ വരുത്തുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് എക്സ്പോർട്ട് കോഡ് എടുക്കണോ?'), ('A', 'A', 'വ്യക്തിപരമായ ഇറക്കുമതിക്ക് ഈ നമ്പർ വേണ്ട.'), ('V', 'wide', 'വാണിജ്യ ആവശ്യങ്ങൾക്ക് മാത്രമാണ് ആവശ്യം.')],
 'വ്യക്തിപരമായ ആവശ്യത്തിന്\nഈ കോഡ് വേണ്ട', topics.CTAS['iec'][1], theme='new',
 cap_ml='വ്യക്തിപരമായ ആവശ്യത്തിന് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ കോഡ് ആവശ്യമില്ല. വാണിജ്യ ആവശ്യങ്ങൾക്ക് മാത്രമാണ് ഇത് വേണ്ടത്.',
 cap_en='No code is needed when importing goods for personal use. It is only required for commercial purposes.',
 cap_mg='വ്യക്തിപരമായ ആവശ്യത്തിന് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ കോഡ് ആവശ്യമില്ല. വാണിജ്യ ആവശ്യങ്ങൾക്ക് മാത്രമാണ് ഇത് വേണ്ടത്.')

duo('ied220', 'handicraft_export', 'A', 'rooftop', 'കൈത്തറി കയറ്റുമതിക്ക് നമ്പർ എവിടെ?', [('A', 'wide', 'ശ്യാമേ, കൈത്തറി ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് അയക്കണം.'), ('V', 'V', 'ആര്യേ, ബാങ്കിൽ നിന്നും രേഖകൾ ചോദിക്കുന്നുണ്ട്.'), ('A', 'A', 'ഡി.ജി.എഫ്.ടി പോർട്ടലിൽ അപേക്ഷ നൽകാം.'), ('V', 'wide', 'പത്ത് അക്ക കോഡ് ഉടൻ ലഭിക്കും.')],
 'ഡി.ജി.എഫ്.ടി പോർട്ടലിൽ\nഅപേക്ഷ നൽകാം', topics.CTAS['iec'][1], theme='crm',
 cap_ml='കൈത്തറി ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യാൻ ബാങ്കുകളും കസ്റ്റംസും കോഡ് ചോദിക്കും. ഡി.ജി.എഫ്.ടി പോർട്ടലിൽ നിന്ന് ഇത് നേടാം.',
 cap_en='Banks and customs will ask for the code to export handicraft products. This can be obtained from the DGFT portal.',
 cap_mg='കൈത്തറി ഉൽപ്പന്നങ്ങൾ കയറ്റുമതി ചെയ്യാൻ ബാങ്കുകളും കസ്റ്റംസും കോഡ് ചോദിക്കും. ഡി.ജി.എഫ്.ടി പോർട്ടലിൽ നിന്ന് ഇത് നേടാം.')

duo('ied221', 'service_export', 'A', 'classroom', 'സോഫ്റ്റ്\u200cവെയർ കയറ്റുമതിക്ക് കോഡ് വേണോ?', [('A', 'wide', 'ആദർശേ, വിദേശത്തേക്ക് സേവനങ്ങൾ നൽകുന്നുണ്ട്.'), ('V', 'V', 'നിമ്മീ, സേവന കയറ്റുമതിക്ക് കോഡ് എപ്പോഴാണ് ആവശ്യം?'), ('A', 'A', 'നയം അനുസരിച്ച് ആനുകൂല്യങ്ങൾ നേടുമ്പോഴാണ് ആവശ്യം.'), ('V', 'wide', 'ബില്ലിംഗ് നടത്തുന്നതിന് മുൻപ് എടുക്കണം.')],
 'ആനുകൂല്യങ്ങൾക്കായി\nകോഡ് നിർബന്ധം', topics.CTAS['iec'][0], theme='new',
 cap_ml='സേവന കയറ്റുമതിയിൽ ആനുകൂല്യങ്ങൾ നേടാനാണ് കോഡ് വേണ്ടത്. ബില്ലിംഗ് നടത്തുന്നതിന് മുൻപ് ഇത് വാങ്ങിയിരിക്കണം.',
 cap_en='The code is needed to claim benefits in service exports. It must be obtained before billing.',
 cap_mg='സേവന കയറ്റുമതിയിൽ ആനുകൂല്യങ്ങൾ നേടാനാണ് കോഡ് വേണ്ടത്. ബില്ലിംഗ് നടത്തുന്നതിന് മുൻപ് ഇത് വാങ്ങിയിരിക്കണം.')

