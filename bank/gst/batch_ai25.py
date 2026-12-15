# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd225', 'service_pro', 'A', 'library', 'സർവീസുകൾക്ക് ജി.എസ്.ടി പരിധി എത്ര?', [('A', 'wide', 'അനൂപേ, സേവനങ്ങൾ നൽകുന്ന സ്ഥാപനങ്ങൾക്ക് ജി.എസ്.ടി പരിധി എത്രയാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇരുപത് ലക്ഷം രൂപയാണ്.'), ('A', 'A', 'കേരളത്തിന് പുറത്തേക്ക് സേവനം നൽകിയാലോ?'), ('V', 'wide', 'അതും ഇരുപത് ലക്ഷത്തിന് മുകളിലായാൽ വേണം.')],
 'സേവനങ്ങൾ നൽകാൻ\nഇരുപത് ലക്ഷം പരിധി', topics.CTAS['gst'][1], theme='faq',
 cap_ml='സേവനങ്ങൾ നൽകുന്ന ബിസിനസുകൾക്ക് വാർഷിക വിറ്റുവരവ് ഇരുപത് ലക്ഷം രൂപ കവിയുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എടുക്കണം. സേവന മേഖലയിലുള്ളവർ ഇത് അറിഞ്ഞിരിക്കേണ്ടതുണ്ട്.\n\nലിമിറ്റ് എത്രയെന്ന് അറിയാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='For service providers, GST registration becomes mandatory when aggregate turnover crosses 20 lakh rupees. Service businesses must keep this in mind.\n\nComment LIMIT to know more details.',
 cap_mg='Services nalkunna business-ukalkku turnover 20 lakh kavieral GST edukkanam. Ithu service sectors-il ullavar arinjirikkuka.\n\nLimit ariyan LIMIT ennu comment cheyyoo.')

duo('gt226', 'nri_business', 'A', 'rooftop', '3 കാര്യം: വാടകക്കരാറും ജി.എസ്.ടിയും', [('A', 'wide', 'ശ്യാമേ, വാടക കെട്ടിടത്തിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ ജി.എസ്.ടിക്ക് ഓണറുടെ എൻ.ഒ.സി വേണോ?'), ('V', 'V', 'ആര്യേ, സെക്രട്ടറി സർക്കുലർ പ്രകാരം ആവശ്യമില്ല.'), ('A', 'A', 'പിന്നെ എന്ത് വേണം?'), ('V', 'wide', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതി.')],
 'വാടകക്കരാർ മാത്രം മതി\nഎൻ.ഒ.സി ആവശ്യമില്ല', topics.CTAS['gst'][0], theme='tip',
 cap_ml='വാടക കെട്ടിടത്തിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷനായി ഉടമയുടെ എൻ.ഒ.സി ആവശ്യമില്ലെന്ന് സർക്കുലർ വ്യക്തമാക്കുന്നു. ഒരു രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും.\n\nഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='A registered rent agreement alone is enough for GST registration in a rented place; no owner NOC is required as per the latest circular.\n\nSend this to someone who is starting a shop.',
 cap_mg='Vadaka veettil business thudangumbol GST-kku owner-ude NOC avashyamilla. Oru registered vadaka karar mathram mathiyakum.\n\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('gd227', 'new_company', 'A', 'classroom', 'ജി.എസ്.ടി അപേക്ഷയിൽ ക്വറി വന്നാൽ', [('A', 'wide', 'ആദർശേ, ജി.എസ്.ടി അപേക്ഷയിൽ ഓഫീസർ നോട്ടീസ് അയച്ചാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നിമ്മീ, ഫോം ജി.എസ്.ടി റെഗ് പൂജ്യം മൂന്നിൽ നോട്ടീസ് വരും.'), ('A', 'A', 'എത്ര ദിവസത്തിനകം മറുപടി നൽകണം?'), ('V', 'wide', 'ഏഴ് ദിവസത്തിനകം മറുപടി നൽകണം.')],
 'ഏഴ് ദിവസത്തിനകം\nറെഗ് പൂജ്യം നാലിൽ മറുപടി', topics.CTAS['gst'][0], theme='new',
 cap_ml='ജി.എസ്.ടി രജിസ്ട്രേഷൻ അപേക്ഷയിൽ ഓഫീസർ സംശയങ്ങൾ ചോദിച്ചാൽ ഫോം റെഗ് പൂജ്യം മൂന്നിൽ നോട്ടീസ് ലഭിക്കും. ഇതിന് ഏഴ് പ്രവൃത്തി ദിവസത്തിനകം ഫോം റെഗ് പൂജ്യം നാലിൽ കൃത്യമായി മറുപടി നൽകണം.\n\nഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='If an officer raises a query on a GST application, a notice comes in FORM GST REG-03. The applicant must reply within 7 working days in FORM REG-04.\n\nSend this to a friend who needs it.',
 cap_mg='GST application-il officer query chodichal form REG-03-il notice varum. Ithinu 7 working days-nakam reply cheyyuka.\n\nEe vivaram friends-nu send cheyyuka.')

duo('gd229', 'trader', 'A', 'office', 'ജി.എസ്.ടി എടുത്തില്ലെങ്കിൽ പിഴ എത്ര?', [('A', 'wide', 'രാഹുലേ, ചെറുകിട കച്ചവടത്തിന് ജി.എസ്.ടി എടുക്കാതിരുന്നാൽ എന്താണ് പ്രശ്നം?'), ('V', 'V', 'നേഹ, നൽകേണ്ട ടാക്സും പലിശയും നൽകേണ്ടി വരും.'), ('A', 'A', 'പിഴ എത്ര വരും?'), ('V', 'wide', 'പതിനായിരം രൂപയോ പത്ത് ശതമാനമോ പിഴ വരും.')],
 'രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ\nഉയർന്ന പിഴ നൽകേണ്ടി വരും', topics.CTAS['gst'][0], theme='crm',
 cap_ml='വേണ്ടി വന്നിട്ടും ജി.എസ്.ടി രജിസ്ട്രേഷൻ എടുക്കാതിരുന്നാൽ നികുതിയും പതിനെട്ട് ശതമാനം പലിശയും കൂടാതെ പതിനായിരം രൂപയോ പത്ത് ശതമാനമോ ഏതാണോ കൂടുതൽ ആ തുക പിഴയായി നൽകേണ്ടി വരും.\n\nഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Not registering for GST when required leads to paying tax, 18% interest, and a heavy penalty of 10,000 rupees or 10% of tax due, whichever is higher.\n\nSend this to someone starting a business.',
 cap_mg='GST edukkathirunnal taxum 18% interestum athrakkum penalty-um nalkendivarum.\n\nEe vivaram business cheyyunna friends-nu send cheyyuka.')

