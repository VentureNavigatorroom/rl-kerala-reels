# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd198', 'trader', 'A', 'home', 'വാടകക്കടയ്ക്ക് ജി.എസ്.ടി\nഓണറുടെ NOC വേണോ?', [('A', 'wide', 'അരുണേ, വാടകക്കടയ്ക്ക് ജി.എസ്.ടി എടുക്കാൻ ഓണറുടെ NOC ചോദിച്ചു.'), ('V', 'V', 'സ്നേഹേ, അത് നിർബന്ധമാണോ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതി, NOC ആവശ്യമില്ല.'), ('V', 'wide', 'നിയമം പറയുന്ന രേഖകൾ മാത്രം നൽകിയാൽ മതി.')],
 'വാടകക്കരാർ മതി\nNOC വേണ്ട', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വാടകക്കടയിൽ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എടുക്കുമ്പോൾ കെട്ടിട ഉടമയുടെ NOC വേണമെന്ന സംശയം പലർക്കുമുണ്ട്. രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ അത് മാത്രം തെളിവായി നൽകിയാൽ മതിയാകും. നിങ്ങളുടെ ബിസിനസ്സ് സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ?',
 cap_en='Are you confused about needing a landlord NOC for GST registration? A registered rent agreement alone is sufficient proof for a rented business location. Do you have questions about business registration?',
 cap_mg='Vadakakkadayil GST registration edukkumbol ownerde NOC veno ennathumayi bandhapetta samshayam clear cheyyoo. Registered rent agreement mathram mathi. Ningalude samshayangal parayoo?')

duo('gd199', 'online_seller', 'B', 'office', 'കേരളത്തിനുള്ളിൽ മാത്രം\nഓൺലൈൻ വിൽപ്പന?', [('A', 'wide', 'രാഹുലേ, സംസ്ഥാനത്തിനകത്ത് മാത്രം ഓൺലൈൻ വിൽപ്പന തുടങ്ങാൻ ജി.എസ്.ടി വേണോ?'), ('V', 'V', 'നേഹ, വിറ്റുവരവ് പരിധി കഴിഞ്ഞോ?'), ('A', 'A', 'പരിധിക്ക് താഴെയാണെങ്കിൽ PAN അധിഷ്ഠിത എൻറോൾമെന്റ് നമ്പർ ഉപയോഗിക്കാം.'), ('V', 'wide', 'പ്ലാറ്റ്\u200cഫോം പിന്തുണയ്ക്കുന്നുണ്ടോ എന്ന് ആദ്യം പരിശോധിക്കൂ.')],
 'പരിധി നോക്കൂ\nവ്യവസ്ഥ അറിയൂ', topics.CTAS['gst'][1], theme='crm',
 cap_ml='കേരളത്തിന് ഉള്ളിൽ മാത്രം ഓൺലൈൻ കച്ചവടം നടത്തുന്നവർക്ക് ജി.എസ്.ടി ഇല്ലാതെ ആരംഭിക്കാൻ വഴിയുണ്ട്. നിശ്ചിത വിറ്റുവരവ് പരിധിക്ക് താഴെയാണെങ്കിൽ PAN അടിസ്ഥാനമാക്കിയുള്ള നമ്പർ ഉപയോഗിക്കാം. കൂടുതൽ അറിയാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ?',
 cap_en='Small sellers selling online only within Kerala may not need an immediate GSTIN if below the turnover limit. A PAN-based enrolment can work depending on the marketplace. Comment LIMIT to know more.',
 cap_mg='Keralathinullil mathram online sales thudangan GST niyamangal ariyeeno? Turnover limit thazheyankil PAN based enrollment use cheyyam. Kooduthal ariyan LIMIT enn comment cheyyoo?')

duo('gd200', 'service_pro', 'B', 'metro', '3 വർഷം റിട്ടേൺ മുടങ്ങിയോ?\nപോർട്ടലിൽ പുതിയ വഴി!', [('A', 'wide', 'കിരണേ, മൂന്ന് വർഷമായി റിട്ടേൺ കൊടുക്കാൻ പറ്റിയില്ല, ലൈസൻസ് പോയോ?'), ('V', 'V', 'അഞ്ജലീ, ഇനി ഒന്നും ചെയ്യാൻ കഴിയില്ലേ?'), ('A', 'A', 'പോർട്ടലിൽ അൺബാറിംഗ് റിട്ടേൺസ് അപേക്ഷ നൽകാം.'), ('V', 'wide', 'ഓഫീസറുടെ വിവേചനാധികാരം അനുസരിച്ച് തീരുമാനം വരും.')],
 'മുടങ്ങിയ റിട്ടേൺ\nപോർട്ടലിൽ അപേക്ഷിക്കാം', topics.CTAS['gst'][0], theme='new',
 cap_ml='മൂന്ന് വർഷത്തിലധികമായി റിട്ടേണുകൾ ബ്ലോക്ക് ആയവർക്ക് ജി.എസ്.ടി പോർട്ടലിൽ അപേക്ഷ നൽകാൻ സംവിധാനമുണ്ട്. അൺബാറിംഗ് റിട്ടേൺസ് വഴി അപേക്ഷ നൽകി ഓഫീസറുടെ അനുമതി തേടാം. കൂടുതൽ വിവരങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ?',
 cap_en='If your GST returns are blocked after 3 years, you can now raise an Application for Unbarring Returns on the portal. The decision rests with the officer. Comment GST for assistance.',
 cap_mg='3 varshamayi return block aaya GST accounts unbar cheyyan portalil puthiya option und. Portal vazhi request nalkam. Kooduthal ariyan GST enn comment cheyyoo?')

duo('gd201', 'new_company', 'A', 'library', 'GST അപേക്ഷയിൽ നോട്ടീസ്?\n7 ദിവസം മാത്രം സമയം!', [('A', 'wide', 'അനൂപേ, അപേക്ഷ നൽകിയപ്പോൾ REG-03 നോട്ടീസ് വന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഏഴ് പ്രവൃത്തിദിവസത്തിനകം REG-04 വഴി മറുപടി നൽകണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ നൽകിയാൽ വിഷയം പരിഹരിക്കാം.')],
 'നോട്ടീസ് വന്നാൽ\nകൃത്യമായി മറുപടി നൽകൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ജി.എസ്.ടി അപേക്ഷയിൽ ഉദ്യോഗസ്ഥർ നൽകുന്ന REG-03 നോട്ടീസിന് ഏഴ് ദിവസത്തിനകം മറുപടി നൽകേണ്ടതുണ്ട്. തെറ്റായ വിവരങ്ങൾ തിരുത്താനും ആവശ്യമായ രേഖകൾ നൽകാനും REG-04 ഉപയോഗിക്കാം. നിങ്ങളുടെ അപേക്ഷയിൽ സംശയങ്ങളുണ്ടോ?',
 cap_en='When a GST officer issues a query in Form REG-03, you must reply within 7 working days using Form REG-04. Timely response prevents application rejection. Need help with your GST query?',
 cap_mg='GST applicationil REG-03 query vannal 7 working daysinullil REG-04 vazhi reply nalkanam. Correct documents koduthal problem solve cheyyam. Ningalkku doubts undo?')

duo('gd202', 'trader', 'B', 'beach', 'GST ഓഫീസറുടെ നോട്ടീസ്?\nകാരണം വ്യക്തമാക്കണം!', [('A', 'wide', 'നിഖിലേ, ജി.എസ്.ടി ഓഫീസർ കാരണം പറയാതെ നോട്ടീസ് തന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ദിവ്യേ, അങ്ങനെ തരാൻ പറ്റുമോ?'), ('A', 'A', 'പുതിയ സർക്കുലർ പ്രകാരം വ്യക്തമായ തെളിവുകളും കാരണങ്ങളും കാണിക്കണം.'), ('V', 'wide', 'നിങ്ങളുടെ മറുപടിക്ക് വ്യക്തമായ ഉത്തരം ഉത്തരവിൽ ഉണ്ടാകണം.')],
 'വ്യക്തമായ കാരണം\nനിങ്ങളുടെ അവകാശമാണ്', topics.CTAS['gst'][0], theme='new',
 cap_ml='ജി.എസ്.ടി ഉദ്യോഗസ്ഥർ നൽകുന്ന ഷോ കോസ് നോട്ടീസുകളിൽ വ്യക്തമായ വിവരങ്ങളും കാരണങ്ങളും കാണിക്കണമെന്ന് പുതിയ നിർദ്ദേശമുണ്ട്. നികുതിദായകന്റെ മറുപടിക്ക് കൃത്യമായ വിശദീകരണം ഉത്തരവിൽ ഉണ്ടാകണം. ജി.എസ്.ടി വിവരങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ?',
 cap_en='According to recent guidelines, GST show cause notices and orders must clearly detail facts, evidence, and reasons. Vague demands can be legally challenged. Comment GST to learn more.',
 cap_mg='GST officers nalkunna noticesil vyakthamaya karanavum thelivukalum kanikkanam ennannu puthiya circular. Business niyamangale kurichu kooduthal ariyan GST enn comment cheyyoo?')

duo('gt203', 'service_pro', 'B', 'gym', '3 കാര്യം:\nGST എടുത്തവർ അറിയാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, കച്ചവടം ഇല്ലാത്ത മാസത്തിലും ജി.എസ്.ടി റിട്ടേൺ നൽകണോ?'), ('V', 'V', 'റിയാ, വൈകിയാൽ വലിയ പിഴ വരുമോ?'), ('A', 'A', 'സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ ദിവസേന പിഴ വരും, നിൽ റിട്ടേണിന് പരിധിയുണ്ട്.')],
 'നിൽ റിട്ടേൺ മുടക്കരുത്\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['gst'][0], theme='tip',
 cap_ml='കച്ചവടം നടക്കാത്ത മാസങ്ങളിലും നിൽ റിട്ടേണുകൾ നൽകാൻ മറക്കരുത്. വൈകുന്ന ഓരോ ദിവസത്തിനും പിഴ ചുമത്തപ്പെടും. ജി.എസ്.ടി റിട്ടേണുകളെ കുറിച്ചുള്ള കൂടുതൽ വിവരങ്ങൾക്ക് ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ?',
 cap_en='Even in months with zero sales, filing Nil GST returns is compulsory. Delaying returns attracts daily late fees up to the specified cap. Comment GST for compliance tips.',
 cap_mg='Business onnum illathha masathilum Nil GST return file cheyyanam. Late aayal daily penalty varum. Kooduthal ariyan GST enn comment cheyyoo?')

