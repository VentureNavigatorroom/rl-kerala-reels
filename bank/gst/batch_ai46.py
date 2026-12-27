# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gt342', 'trader', 'B', 'home', '3 കാര്യം: ജി.എസ്.ടി റിട്ടേൺ ഫയൽ\nചെയ്യാൻ', [('A', 'wide', 'അരുണേ, വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('V', 'V', 'സ്നേഹേ, നിഗൽ റിട്ടേൺ എന്ന് കേട്ടിട്ടുണ്ടോ?'), ('A', 'A', 'മാസം തോറും ഇത് കൃത്യമായി ചെയ്യണം.'), ('V', 'wide', 'വൈകിയാൽ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'റിട്ടേണുകൾ കൃത്യമായി\nസമയത്ത് ചെയ്യൂ', topics.CTAS['gst'][1], theme='tip',
 cap_ml='വിൽപന നടന്നില്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. ഇത് വൈകാതിരിക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയാം.',
 cap_en='Three things to keep in mind for GST returns, even in months with zero sales.',
 cap_mg='Vilpana nadannillenkilum GST return fiL cheyyendathuNdu. Ithu vaikaathirikkan ശ്രദ്ധikkenda karyangaL ariyam.')

duo('gd343', 'service_pro', 'B', 'library', 'സർവീസ് ബിസിനസിന് ജി.എസ്.ടി പരിധി\nഎത്ര?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ ടേൺഓവർ ഇരുപത് ലക്ഷം ആകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ തന്നെ ജി.എസ്.ടി വേണോ?'), ('A', 'A', 'ഇരുപത് ലക്ഷം കവിയുമ്പോൾ നിർബന്ധമാണ്.'), ('V', 'wide', 'അതിന് മുൻപ് സ്വമേധയാ രജിസ്റ്റർ ചെയ്യാം.')],
 'പരിധി അറിയുക\nസുരക്ഷിതമായി മുന്നോട്ട്', topics.CTAS['gst'][0], theme='crm',
 cap_ml='സർവീസ് മേഖലയിലുള്ള ബിസിനസുകൾക്ക് ജി.എസ്.ടി ബാധകമാകുന്ന പരിധി എപ്പോഴാണ്? അറിയാം വിശദമായി.',
 cap_en='What is the turnover limit for service businesses under GST? Learn when registration becomes mandatory.',
 cap_mg='Service mekhalayiluLLa businessukaLkku GST baadhakamakuna paridhi eppoLanu? Ariyam vishadamaayi.')

duo('gd345', 'nri_business', 'A', 'rooftop', 'പുറത്ത് നിന്ന് ഓർഡർ വന്നാൽ\nജി.എസ്.ടി?', [('A', 'wide', 'ശ്യാമേ, മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് ഓർഡറുകൾ വരുന്നുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇതിന് ജി.എസ്.ടി നിർബന്ധമാണോ?'), ('A', 'A', 'ഇന്റർ സ്റ്റേറ്റ് വിൽപ്പനയ്ക്ക് ലിമിറ്റ് ബാധകമല്ല.'), ('V', 'wide', 'ആദ്യ വിൽപ്പന മുതൽ ജി.എസ്.ടി എടുക്കണം.')],
 'നിയമങ്ങൾ അറിഞ്ഞു\nബിസിനസ് ചെയ്യൂ', topics.CTAS['gst'][1], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ ടേൺഓവർ പരിധി നോക്കാതെ ജി.എസ്.ടി എടുക്കേണ്ടി വരും.',
 cap_en='Inter-state sales of goods require GST from the first sale regardless of turnover limits.',
 cap_mg='Matht state-ukaLilekku saadhanangaL vilkkumboL turnover paridhi nokaathe GST edukkendi varum.')

duo('gd346', 'online_seller', 'B', 'classroom', 'ജി.എസ്.ടി ഓഫീസർ നോട്ടിസ് അയച്ചാൽ?', [('A', 'wide', 'ആദർശേ, രജിസ്ട്രേഷൻ അപേക്ഷയിൽ ഒരു സംശയം വന്നു.'), ('V', 'V', 'നിമ്മീ, ഓഫീസർ ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'റെഗ് നോട്ടീസിന് മറുപടി നൽകണം.'), ('V', 'wide', 'ഏഴ് ദിവസത്തിനകം രേഖകൾ നൽകുക.')],
 'കൃത്യമായ മറുപടി\nനൽകുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ജി.എസ്.ടി അപേക്ഷയിൽ ഓഫീസർ വ്യക്തത തേടി നോട്ടിസ് അയച്ചാൽ കൃത്യസമയത്ത് മറുപടി നൽകണം.',
 cap_en='What to do when an officer raises a query on your GST application? Reply within seven working days.',
 cap_mg='GST apekshayil officer vyakthatha thedi notice ayachaal krithyasamyaththu marupadi nalkanam.')

duo('gd347', 'trader', 'B', 'hospital', 'ജി.എസ്.ടി ക്യാൻസൽ ചെയ്യാൻ എന്ത്\nചെയ്യണം?', [('A', 'wide', 'ജോസഫേ, ബിസിനസ് നിർത്താൻ തീരുമാനിച്ചു.'), ('V', 'V', 'ലക്ഷ്മീ, ജി.എസ്.ടി രജിസ്ട്രേഷൻ എങ്ങനെ മാറ്റാം?'), ('A', 'A', 'എല്ലാ റിട്ടേണുകളും ഫയൽ ചെയ്ത് അപേക്ഷിക്കാം.'), ('V', 'wide', 'കുടിശ്ശികകൾ എല്ലാം അടച്ചുതീർക്കണം.')],
 'നിങ്ങളുടെ സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['gst'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി രജിസ്ട്രേഷൻ റദ്ദാക്കാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ കുടിശ്ശികകളും റിട്ടേണുകളും പൂർത്തിയാക്കണം.',
 cap_en='How to voluntarily cancel your GST registration after clearing all dues and returns.',
 cap_mg='GST registration raddakkan aagrahikkunnuvenkil kudissiyakaLum return-ukaLum poorthiyakkanam.')

