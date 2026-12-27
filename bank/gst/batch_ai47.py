# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd346', 'trader', 'A', 'office', 'ബേക്കറിയിൽ ടേൺഓവർ 40 ലക്ഷം കടന്നു', [('A', 'wide', 'രാഹുലേ, സേവനങ്ങൾക്ക് ആണെങ്കിൽ പരിധി എത്രയാണ്?'), ('V', 'V', 'നേഹ, സേവന മേഖലയ്ക്ക് ഇരുപത് ലക്ഷം ആണ്.'), ('A', 'A', 'രണ്ട് വിഭാഗത്തിലും ഇത് ബാധകമാണ്.'), ('V', 'wide', 'കച്ചവടം നോക്കി രജിസ്ട്രേഷൻ എടുക്കുക.')],
 'പരിധി അറിയുക\nശരിയായി ചെയ്യുക', topics.CTAS['gst'][0], theme='faq',
 cap_ml='കച്ചവടം നാല്പത് ലക്ഷം കടക്കുമ്പോൾ രജിസ്ട്രേഷൻ വേണം. സേവനങ്ങൾക്ക് ഇരുപത് ലക്ഷം ആണ് പരിധി. നിങ്ങളുടെ ബിസിനസ് പരിധി എത്രയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Turnover limits for goods and services differ. Check your limits before proceeding. What is your turnover?',
 cap_mg='Turnover limit goods-നു forty lakhs, services-നു twenty lakhs. Limit നോക്കി ചെയ്യുക. നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.')

duo('gd348', 'service_pro', 'B', 'library', 'ബി.ടു.ബി ക്ലയന്റ് ജി.എസ്.ടി നമ്പർ\nചോദിച്ചു', [('A', 'wide', 'അനൂപേ, നമുക്ക് രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, വോളണ്ടറി ആയി രജിസ്ട്രേഷൻ എടുക്കാം.'), ('A', 'A', 'ക്ലയന്റുകൾക്ക് ഇത് ഉപകാരപ്പെടും.'), ('V', 'wide', 'ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റ് ലഭിക്കും.')],
 'സ്വയം രജിസ്ട്രേഷൻ\nബിസിനസ് വളർത്തുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ബി.ടു.ബി ക്ലയന്റുകൾക്ക് ജി.എസ്.ടി ആവശ്യമായി വരാറുണ്ട്. സ്വമേധയാ രജിസ്ട്രേഷൻ എടുക്കുന്നത് എപ്പോൾ ഗുണം ചെയ്യും? കമന്റ് ചെയ്യൂ.',
 cap_en='B2B clients often ask for GSTIN. Voluntary registration helps claim input tax credit.',
 cap_mg='B2B clients-ന് GSTIN ആവശ്യമാണ്. Voluntary registration വഴി input tax credit കിട്ടും.')

duo('gt349', 'nri_business', 'B', 'rooftop', '3 കാര്യം: വാടകക്കരാർ മാത്രം മതിയോ', [('A', 'wide', 'ശ്യാമേ, ഓണറുടെ എൻ.ഒ.സി നിർബന്ധമാണോ?'), ('V', 'V', 'ആര്യേ, രജിസ്റ്റർ ചെയ്ത കരാർ മതിയോ?'), ('A', 'A', 'പുതിയ നിയമപ്രകാരം എൻ.ഒ.സി വേണ്ട.'), ('V', 'wide', 'ഉടമയുടെ അനുമതി പത്രം ആവശ്യമില്ല.')],
 'ശരിയായ രേഖകൾ\nഎളുപ്പത്തിൽ ചെയ്യാം', topics.CTAS['gst'][0], theme='tip',
 cap_ml='വാടകക്കടയ്ക്ക് രജിസ്റ്റർ ചെയ്ത കരാർ മാത്രം മതിയാകും. ഓണറുടെ എൻ.ഒ.സി ഇനി ആവശ്യവുമില്ല. നിങ്ങളുടെ അടുത്ത സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='A registered rent agreement is enough proof. No owner NOC is required now. Send this to a friend starting a shop.',
 cap_mg='Registered rent agreement മാത്രം മതി business place-ന്. Owner NOC ആവശ്യമില്ല. കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

duo('gd350', 'new_company', 'B', 'classroom', 'രജിസ്ട്രേഷൻ അപേക്ഷയിൽ ചോദ്യം വന്നോ', [('A', 'wide', 'ആദർശേ, ഓഫീസർ നോട്ടിസ് അയച്ചിട്ടുണ്ട്.'), ('V', 'V', 'നിമ്മീ, മറുപടി നൽകാൻ എത്ര ദിവസമുണ്ട്?'), ('A', 'A', 'ഏഴ് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'തെറ്റായ മറുപടി നൽകിയാൽ തള്ളാം.')],
 'കൃത്യമായ മറുപടി\nഅംഗീകാരം നേടുക', topics.CTAS['gst'][0], theme='faq',
 cap_ml='രജിസ്ട്രേഷൻ അപേക്ഷയിൽ ചോദ്യങ്ങൾ വന്നാൽ എഴ് ദിവസത്തിനകം മറുപടി നൽകണം. ഈ പ്രക്രിയ എങ്ങനെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Officers may raise queries via notice. Reply within seven working days to avoid rejection.',
 cap_mg='Query വന്നാൽ REG-04 വഴി reply കൊടുക്കണം. Seven working days ആണ് സമയം ഉള്ളത്.')

duo('gd351', 'trader', 'A', 'metro', 'കച്ചവടം ഇല്ലാത്ത മാസത്തിലും റിട്ടേൺ\nവേണോ', [('A', 'wide', 'കിരണേ, വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ നൽകണം.'), ('V', 'V', 'അഞ്ജലീ, ഇത് നിൽ റിട്ടേൺ എന്ന് പറയും.'), ('A', 'A', 'വൈകിയാൽ പിഴ നൽകേണ്ടി വരും.'), ('V', 'wide', 'കൃത്യമായി ഫയൽ ചെയ്യുക.')],
 'കൃത്യമായ ഫയലിംഗ്\nപിഴ ഒഴിവാക്കാം', topics.CTAS['gst'][0], theme='crm',
 cap_ml='വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. നിൽ റിട്ടേണുകൾ വൈകിയാൽ പിഴ വരാം. ഈ നിയമം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Nil returns must be filed even in months with no sales to avoid late fees.',
 cap_mg='Sales ഇല്ലെങ്കിലും nil returns ഫയൽ ചെയ്യണം. Late fees ഒഴിവാക്കാൻ ഇത് ശ്രദ്ധിക്കുക.')

duo('gd352', 'service_pro', 'B', 'office', 'രജിസ്ട്രേഷൻ എടുക്കാതെ പ്രവർത്തിച്ചാൽ', [('A', 'wide', 'രാഹുലേ, നികുതിയും പലിശയും നൽകണം.'), ('V', 'V', 'നേഹ, പിഴ എത്ര വരാവുന്നതാണ്?'), ('A', 'A', 'പതിനായിരം രൂപ അല്ലെങ്കിൽ പത്ത് ശതമാനം.'), ('V', 'wide', 'ഏതാണോ കൂടുതൽ അത് നൽകണം.')],
 'നിയമം പാലിക്കുക\nഭാരങ്ങൾ കുറയ്ക്കുക', topics.CTAS['gst'][0], theme='new',
 cap_ml='വേണ്ട സമയത്ത് രജിസ്ട്രേഷൻ എടുക്കാതിരുന്നാൽ പിഴയും പലിശയും നൽകേണ്ടി വരും. നിബന്ധനകൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Failing to register when required leads to tax, interest, and heavy penalties.',
 cap_mg='Registration എടുക്കാതെ പ്രവർത്തിച്ചാൽ tax ഉം interest ഉം penalty ഉം വരും.')

