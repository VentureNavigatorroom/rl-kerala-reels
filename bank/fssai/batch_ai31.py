# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd177', 'cloud_kitchen', 'A', 'office', 'കമ്പ്യൂട്ടർ സിസ്റ്റം പരിശോധനയിൽ ഇളവ്\nകിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, കംപ്യൂട്ടർ സിസ്റ്റം പരിശോധന എങ്ങനെയാണ് നടക്കുന്നത്?'), ('V', 'V', 'നേഹ, അത് നിയമങ്ങൾ പാലിക്കുന്നതനുസരിച്ചാണോ?'), ('A', 'A', 'ചട്ടങ്ങൾ കൃത്യമായി പാലിക്കുന്ന സ്ഥാപനങ്ങൾക്ക് പരിശോധന കുറവായിരിക്കും.'), ('V', 'wide', 'കൃത്യമായ പാലിപ്പുകൾ പരിശോധനകളുടെ എണ്ണം കുറയ്ക്കും.')],
 'നിയമങ്ങൾ പാലിക്കുക\nപരിശോധന കുറയ്ക്കുക', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='സ്ഥാപനത്തിലെ നിയമപാലനം പരിശോധനകളെ എങ്ങനെ ബാധിക്കുന്നുവെന്ന് അറിയാമോ? വിവരങ്ങൾക്കായി FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How compliance history affects inspections. Comment FSSAI for details.',
 cap_mg='നിയമപാലനം പരിശോധനകളെ ബാധിക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? FSSAI എന്ന് കമന്റ് ചെയ്യൂ.')

duo('fsd179', 'spice_exporter', 'B', 'rooftop', 'വെള്ളം പരിശോധിച്ചില്ലെങ്കിൽ\nകയറ്റുമതി മുടങ്ങുമോ?', [('A', 'wide', 'ശ്യാമേ, ഉൽപ്പന്നത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കാറുണ്ടോ?'), ('V', 'V', 'ആര്യേ, മുനിസിപ്പൽ വെള്ളമാണെങ്കിൽ പരിശോധന വേണോ?'), ('A', 'A', 'മുനിസിപ്പൽ ബില്ലുകൾ ഉണ്ടെങ്കിൽ പ്രത്യേക പരിശോധന ആവശ്യമില്ല.'), ('V', 'wide', 'വെള്ളത്തിന്റെ ഗുണനിലവാരം എപ്പോഴും ഉറപ്പാക്കുക.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nഉറപ്പാക്കുക', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യ നിർമ്മാണത്തിൽ വെള്ളത്തിന്റെ പരിശോധന എത്രത്തോളം പ്രധാനമാണ്? അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Water testing requirements for food businesses. Comment FOOD for details.',
 cap_mg='ഭക്ഷ്യ നിർമ്മാണത്തിൽ വെള്ളത്തിന്റെ പരിശോധന. FOOD എന്ന് കമന്റ് ചെയ്യൂ.')

duo('fsd180', 'cloud_kitchen', 'A', 'metro', 'മാനുഫാക്ചറിംഗ് യൂണിറ്റിലെ സ്റ്റോക്ക്\nമാറ്റം', [('A', 'wide', 'കിരണേ, സ്റ്റോക്ക് സൂക്ഷിക്കുന്നതിൽ FIFO രീതി പാലിക്കേണ്ടത് ആർക്കാണ്?'), ('V', 'V', 'അഞ്ജലീ, എല്ലാ കടകൾക്കും ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'ഇത് നിർമ്മാണ യൂണിറ്റുകൾക്ക് മാത്രമാണ് ബാധകം.'), ('V', 'wide', 'റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഇതിൽ ഇളവുണ്ട്.')],
 'നിയമങ്ങൾ അറിയുക\nനടപ്പിലാക്കുക', topics.CTAS['fssai'][1], theme='new',
 cap_ml='സ്റ്റോക്ക് റൊട്ടേഷൻ നിയമങ്ങൾ ആർക്കൊക്കെ ബാധകമാണ്? അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Stock rotation rules for manufacturers. Comment FOOD for details.',
 cap_mg='സ്റ്റോക്ക് റൊട്ടേഷൻ നിയമങ്ങൾ ആർക്കൊക്കെ ബാധകം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.')

duo('fsd181', 'home_baker', 'A', 'hospital', 'പുതിയ ഉൽപ്പന്നം ഉണ്ടാക്കാൻ അനുമതി\nവേണോ?', [('A', 'wide', 'ജോസഫേ, നിലവിലെ ലൈസൻസിൽ പുതിയ ഉൽപ്പന്നം ചേർക്കാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, നേരത്തെ ചേർത്തതിന് ശേഷം മാത്രമേ ഉണ്ടാക്കാവൂ.'), ('A', 'A', 'ഇതിനായി ഓൺലൈനായി അപേക്ഷ നൽകി മാറ്റങ്ങൾ വരുത്തണം.'), ('V', 'wide', 'അനുമതി ലഭിച്ച ശേഷം മാത്രം ഉൽപ്പന്നം വിപണിയിൽ ഇറക്കുക.')],
 'ഉൽപ്പന്നം ചേർക്കുക\nഅനുമതി നേടുക', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ലൈസൻസിൽ പുതിയ ഉൽപ്പന്നങ്ങൾ എങ്ങനെ ചേർക്കാം? അറിയാൻ FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to add new products to your license. Comment FSSAI.',
 cap_mg='ലൈസൻസിൽ പുതിയ ഉൽപ്പന്നങ്ങൾ എങ്ങനെ ചേർക്കാം. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.')

