# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gt305', 'service_pro', 'B', 'home', '3 കാര്യം:\nസേവന മേഖലയിലെ ജി.എസ്.ടി പരിധി', [('A', 'wide', 'അരുണേ, സേവനങ്ങൾ നൽകുന്നവർക്ക് പരിധി എത്രയാണ്?'), ('V', 'V', 'സ്നേഹേ, ഇരുപത് ലക്ഷം രൂപ വരെയാണ് ഇളവ്.'), ('A', 'A', 'എന്നാൽ ഇന്റർസ്റ്റേറ്റ് സേവനങ്ങൾക്ക് വ്യത്യാസമുണ്ട്.'), ('V', 'wide', 'ആഭ്യന്തര ഇടപാടുകൾ കൃത്യമായി നോക്കുക.')],
 'സേവന മേഖല,\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['gst'][0], theme='tip',
 cap_ml='സേവനങ്ങൾ നൽകുന്ന ബിസിനസുകൾക്ക് ബാധകമായ ജി.എസ്.ടി പരിധിയെക്കുറിച്ച് അറിയേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Three key things to know about the GST turnover limit for service providers. Check your interstate limits carefully. Leave your doubts in the comments below.',
 cap_mg='Sevanangal nalkunna businesses nu baadhakamaaya GST paridhiyil ariyenda moonnu kaaryangal. Ningalkku ithil enthu samshayamaanu? Comment cheyyoo.')

duo('gd307', 'nri_business', 'B', 'metro', 'സ്വേച്ഛയാലുള്ള രജിസ്ട്രേഷൻ\nആർക്കൊക്കെ എടുക്കാം?', [('A', 'wide', 'കിരണേ, ലിമിറ്റിന് താഴെയാണെങ്കിലും ജി.എസ്.ടി എടുക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, ആർക്കും സ്വമേധയാ രജിസ്ട്രേഷൻ നേടാം.'), ('A', 'A', 'ബിടുബി ക്ലയന്റുകൾക്ക് ഇത് വളരെ ആവശ്യമാണ്.'), ('V', 'wide', 'ഇൻപുട്ട് ടാക്സ് ക്രെഡിറ്റിന് ഇത് സഹായിക്കും.')],
 'സ്വമേധയാ രജിസ്ട്രേഷൻ,\nനേട്ടങ്ങൾ അറിയുക.', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ബിസിനസ് വിറ്റുവരവ് പരിധി കടന്നിട്ടില്ലെങ്കിലും എന്തിനാണ് ചിലർ സ്വമേധയാ ജി.എസ്.ടി എടുക്കുന്നത് എന്ന് അറിയാമോ? ബിടുബി ഇടപാടുകൾക്ക് ഇത് എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Find out why businesses opt for voluntary GST registration even when their turnover is below the mandatory threshold. Useful for B2B transactions.',
 cap_mg='Business vittuvaravu paridhi kadannittillengilum enthinaanu chilar swameyatha GST edukkunnathu? Ningalkku ithil enthu samshayamaanu? Comment cheyyoo.')

duo('gd308', 'online_seller', 'A', 'hospital', 'രജിസ്ട്രേഷൻ അപേക്ഷയിൽ\nവ്യക്തത തേടിയുള്ള നോട്ടീസ്', [('A', 'wide', 'ജോസഫേ, അപേക്ഷ നൽകിയ ശേഷം ഓഫീസർ സംശയങ്ങൾ ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ലക്ഷ്മീ, ഫോം ജി.എസ്.ടി റെഗ് പൂജ്യത്തി മൂന്നിൽ നോട്ടീസ് വരും.'), ('A', 'A', 'ഏഴ് ദിവസത്തിനുള്ളിൽ കൃത്യമായ മറുപടി നൽകണം.'), ('V', 'wide', 'രേഖകൾ നൽകി അപേക്ഷ വേഗത്തിൽ ശരിയാക്കുക.')],
 'ജി.എസ്.ടി നോട്ടീസ്,\nകൃത്യസമയത്ത് മറുപടി.', topics.CTAS['gst'][0], theme='new',
 cap_ml='ജി.എസ്.ടി അപേക്ഷ നൽകിയ ശേഷം ഉദ്യോഗസ്ഥർ നൽകുന്ന നോട്ടീസുകൾക്കും ചോദ്യങ്ങൾക്കും എങ്ങനെ മറുപടി നൽകണം എന്ന് നോക്കാം. സമയപരിധി പാലിക്കുന്നത് വളരെ പ്രധാനമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='How to respond when an officer raises a query on your GST application through FORM GST REG-03. Follow the timeline strictly.',
 cap_mg='GST apeksha nalkiya sesham udhyogsthar nalkunna notices inum chodyangalkkum engine marupadi nalkanam ennu nokkaam. Ningalkku ithil enthu samshayamaanu? Comment cheyyoo.')

