# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd172', 'new_company_roc', 'B', 'office', 'കമ്പനി തുടങ്ങി 180 ദിവസത്തിനുള്ളിൽ\nഇൻകോർപ്പറേഷൻ ഫോം നൽകിയില്ലേ?', [('A', 'wide', 'രാഹുലേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു കഴിഞ്ഞു.'), ('V', 'V', 'നേഹ, ഇൻകോർപ്പറേഷൻ ഫോം നൽകാൻ സമയമുണ്ടോ?'), ('A', 'A', 'നൂറ്റിഎൺപത് ദിവസത്തിനകം കൊടുത്തിരിക്കണം.'), ('V', 'wide', 'തുടക്കത്തിലെ ഈ കടമ്പ മറക്കരുത്.')],
 'സമയപരിധി പാലിക്കുക\nപിഴ ഒഴിവാക്കുക', topics.CTAS['roc'][0], theme='crm',
 cap_ml='പുതിയ കമ്പനി തുടങ്ങിയ ഉടൻ ചെയ്യേണ്ട പ്രധാന കാര്യമാണിത്. സമയപരിധിക്ക് മുൻപ് ഈ ഫോം സമർപ്പിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Make sure to complete this important step after starting your new company. Submit the required form on time. Drop your questions in the comments.',
 cap_mg='Puthiya company thudangiya udan cheyyenda karyamitha. Samayaparadhikku munpu form samarpikkuka. Ningalude sathyangal comment cheyyoo.')

duo('rcd174', 'dormant_company', 'A', 'metro', 'പൂട്ടിക്കിടക്കുന്ന കമ്പനിക്ക് വാർഷിക\nഫയലിംഗ് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'കിരണേ, കമ്പനി അടച്ചിട്ടിട്ട് രണ്ട് വർഷമായി.'), ('V', 'V', 'അഞ്ജലീ, ഇനി റിട്ടേണുകൾ നൽകേണ്ടി വരുമോ?'), ('A', 'A', 'പ്രവർത്തിച്ചില്ലെങ്കിലും റിട്ടേൺ വേണം.'), ('V', 'wide', 'തുടർച്ചയായി മൂന്ന് വർഷം മുടങ്ങിയാൽ പണി കിട്ടും.')],
 'പ്രവർത്തിച്ചില്ലെങ്കിലും\nഫയലിംഗ് മറക്കരുത്', topics.CTAS['roc'][0], theme='crm',
 cap_ml='പ്രവർത്തനം ഇല്ലാത്ത കമ്പനികളും നിയമപരമായ വാർഷിക ഫയലിംഗുകൾ നടത്തേണ്ടതുണ്ട്. ROC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even non-operating companies need to complete their mandatory annual filings. Comment ROC.',
 cap_mg='Pravarthanam illatha companikalum niyamaparamaya varshika filings nadathendathundu. Comment ROC.')

duo('rct175', 'late_filer', 'B', 'classroom', '3 കാര്യം: വാർഷിക ഫയലിംഗിലെ പ്രധാന\nതീയതികൾ', [('A', 'wide', 'ആദർശേ, ഓഡിറ്റും എജിവിയും സമയത്ത് തീർക്കണം.'), ('V', 'V', 'നിമ്മീ, അതിന് ശേഷം കൃത്യം ദിവസങ്ങൾ ഉണ്ട്.'), ('A', 'A', 'ഫോമുകൾ വൈകാതെ ഓൺലൈൻ വഴി നൽകുക.'), ('V', 'wide', 'പിഴ ഒഴിവാക്കാൻ കലണ്ടർ നോക്കി ചെയ്യാം.')],
 'സമയം പാലിക്കുക\nസമാധാനത്തോടെ മുന്നോട്ട്', topics.CTAS['roc'][1], theme='tip',
 cap_ml='വാർഷിക ഫയലിംഗ് കൃത്യസമയത്ത് തീർക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. FILING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these key timelines in mind to complete your annual corporate filings smoothly. Comment FILING.',
 cap_mg='Varshika filing krithyasamayathu theerkkan ee karyangal shraddikkuka. Comment FILING.')

duo('rcd176', 'new_company_roc', 'A', 'beach', 'പുതിയ കമ്പനി തുടങ്ങിയ സുഹൃത്തിന് ഇത്\nഅയച്ചു കൊടുക്കൂ', [('A', 'wide', 'നിഖിലേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തുവല്ലേ?'), ('V', 'V', 'ദിവ്യേ, ആദ്യത്തെ ഓഡിറ്ററെ നിയമിച്ചോ?'), ('A', 'A', 'മുപ്പത് ദിവസത്തിനകം നിയമിക്കണം.'), ('V', 'wide', 'ഈ നിയമം പലരും മറന്നുപോകാറുണ്ട്.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തുക്കൾക്ക് അയക്കൂ', topics.CTAS['roc'][1], theme='new',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്ത നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ. FILING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share this important corporate filing update with a friend who just started a company. Comment FILING.',
 cap_mg='Puthiya company register cheytha ningalude koottukarkku ee vivaram ayachu kodukkoo. Comment FILING.')

desk('rck001', 'late_filer', 'A', 'ROC ഫയലിംഗ് മറന്നോ?\nഡയറക്ടർ സ്ഥാനം പോകുമോ?', [('W', 'wide', 'സത്യം പറ, ROC ഫയലിംഗ് മൂന്ന് വർഷം മുടങ്ങിയാൽ കമ്പനി പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നിന്നെ അഞ്ച് വർഷത്തേക്ക് ഡയറക്ടർ സ്ഥാനത്ത് നിന്ന് നീക്കിയേക്കാം.'), ('W', 'close', 'അയ്യോ! അത്രയും വലിയ പ്രശ്നമാണോ?'), ('K', 'panel:rejected', 'വീണ ജോലി തിരക്കിൽ കമ്പനി ഫയലിംഗ് മറന്നു, അവസാനം പുറത്തായി.'), ('K', 'panel:cross', 'തുടർച്ചയായി മൂന്ന് വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ കമ്പനി തന്നെ റദ്ദാക്കാം.'), ('W', 'think:shield', 'ഇനി ഇത് ശരിയാക്കാൻ എന്തെങ്കിലും വഴി ഉണ്ടോ?'), ('K', 'panel:calendar', 'ഓരോ ഫോമിനും ദിവസം 100 രൂപ വച്ച് വലിയ പിഴ അടക്കേണ്ടി വരും.'), ('K', 'react:laugh', 'അതുകൊണ്ട് ഫയലിംഗ് ഡേറ്റുകൾ എപ്പോഴും ഓർത്തു വയ്ക്കണം.'), ('W', 'close', 'ഇനി ഒട്ടും വൈകിക്കില്ല, ഇന്നുതന്നെ എല്ലാം ശരിയാക്കണം.')],
 'മൂന്ന് വർഷം മുടങ്ങിയാൽ\nഡയറക്ടർ സ്ഥാനം പോകും', topics.CTAS['roc'][1], example='വീണ', theme='new', opener='warning',
 cap_ml='തുടർച്ചയായി 3 വർഷം ROC ഫയലിംഗ് ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർമാരെ 5 വർഷത്തേക്ക് അയോഗ്യരാക്കാം. ഓരോ ഫോമിനും ദിവസം 100 രൂപ പിഴയും വരും. വിവരങ്ങൾക്ക് FILING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Non-filing for 3 consecutive years can disqualify directors for 5 years and the company may be struck off. Comment FILING to know more.',
 cap_mg='3 varsham filing marannal director sthanam pokam. Comment FILING.')

