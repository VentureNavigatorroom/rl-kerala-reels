# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd203', 'nil_filer', 'B', 'office', 'വിൽപന ഇല്ലെങ്കിലും GST റിട്ടേൺ\nകൊടുക്കണോ?\nഅറിയില്ലേ?', [('A', 'wide', 'രാഹുലേ, കടയിൽ ഈ മാസം സെയിൽസ് ഒന്നും ഉണ്ടായിരുന്നില്ല.'), ('V', 'V', 'നേഹ, അപ്പോൾ പിന്നെ ജി.എസ്.ടി റിട്ടേൺ കൊടുക്കേണ്ടതില്ലല്ലോ?'), ('A', 'A', 'ഇല്ല, നിൽ റിട്ടേൺ ആയിട്ടെങ്കിലും അത് ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'വിൽപ്പന ഇല്ലെങ്കിലും കണക്കുകൾ കൃത്യമായി സമർപ്പിക്കുക.')],
 'കച്ചവടം ഇല്ലെങ്കിലും\nറിട്ടേൺ നിർബന്ധമാണ്', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകണം. ഇത് പലർക്കും അറിയാത്ത കാര്യമാണ്.',
 cap_en='GST returns are mandatory even when there are no sales during the month.',
 cap_mg='വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകണം. ഇത് പലർക്കും അറിയാത്ത കാര്യമാണ്.')

duo('acd204', 'new_company_acc', 'B', 'library', 'ജി.എസ്.ടി പോർട്ടലിലെ\nപുതിയ നിയമം\nനിങ്ങൾ അറിഞ്ഞോ?', [('A', 'wide', 'അനൂപേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പഴയ റിട്ടേൺ നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, പോർട്ടൽ അത് ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'കൃത്യസമയത്ത് മാസംതോറും റിട്ടേൺ നൽകാൻ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'കാലാവധി കഴിഞ്ഞാൽ പിന്നെ ഫയൽ ചെയ്യാൻ കഴിയില്ല.')],
 'കാലാവധി കഴിഞ്ഞാൽ\nപോർട്ടൽ ബ്ലോക്ക് ആകും', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി പോർട്ടലിലെ പുതിയ സമയപരിധി മാറ്റങ്ങളെക്കുറിച്ച് അറിയാം.',
 cap_en='Understand the portal restrictions after three years of pending filings.',
 cap_mg='ജി.എസ്.ടി പോർട്ടലിലെ പുതിയ സമയപരിധി മാറ്റങ്ങളെക്കുറിച്ച് അറിയാം.')

duo('acd207', 'new_company_acc', 'B', 'classroom', 'കമ്പനി തുടങ്ങി,\nസെയിൽസ് ഒന്നും ഇല്ലെങ്കിൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'ആദർശേ, ബിസിനസ് രജിസ്റ്റർ ചെയ്തു, പക്ഷെ ഇതുവരെ ഓർഡറുകൾ ഒന്നും വന്നില്ല.'), ('V', 'V', 'നിമ്മീ, അങ്ങനെയാണെങ്കിൽ പിന്നെ കണക്കുകൾ ഒന്നും നോക്കേണ്ടതില്ലേ?'), ('A', 'A', 'ഇല്ല, എല്ലാ മാസവും നിശ്ചിത റിട്ടേണുകൾ നൽകേണ്ടതുണ്ട്.'), ('V', 'wide', 'പ്രവർത്തനം ഇല്ലെങ്കിലും നിയമപരമായ ഫയലിംഗ് മുടങ്ങരുത്.')],
 'ഇതുവരെ സെയിൽസ് ഇല്ലെങ്കിൽ\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='പുതിയ കമ്പനി ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട ജി.എസ്.ടി ഫയലിംഗ് নিয়মങ്ങൾ.',
 cap_en='Important GST filing rules for new business owners with no initial sales.',
 cap_mg='പുതിയ കമ്പനി ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട ജി.എസ്.ടി ഫയലിംഗ് নিয়মങ്ങൾ.')

