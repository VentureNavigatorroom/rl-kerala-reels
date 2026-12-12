# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud141', 'grant_seeker', 'A', 'library', 'പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക്\nDPIIT അംഗീകാരം കിട്ടുമോ?\nനോക്കാം.', [('A', 'wide', 'അനൂപേ, നമ്മുടെ കമ്പനി തുടങ്ങി പത്ത് വർഷമായി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി DPIIT സർട്ടിഫിക്കറ്റ് കിട്ടുമോ?'), ('A', 'A', 'പത്ത് വർഷത്തിൽ താഴെയുള്ളവയ്ക്കേ DPIIT കിട്ടൂ.'), ('V', 'wide', 'കാലാവധി കഴിഞ്ഞാൽ പിന്നെ അർഹതയില്ല.')],
 'കാലാവധി നോക്കുക\nമുമ്പോട്ട് പോവുക', topics.CTAS['sui'][0], theme='crm',
 cap_ml='തുടങ്ങി പത്ത് വർഷം കഴിഞ്ഞ കമ്പനികൾക്ക് DPIIT അംഗീകാരത്തിന് അർഹതയില്ല. ഇത് പലപ്പോഴും സംഭവിക്കുന്ന ഒരു തെറ്റാണ്. DPIIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Companies older than ten years are not eligible for DPIIT recognition. This is a common oversight. Comment DPIIT.',
 cap_mg='Thudangi pathu varsham kazhinja kompanikalukku DPIIT angikarathinu arthatayilla. Ithu palappozhum sambhavikkunna oru thettanu. DPIIT ennu comment cheyoo.')

duo('ud142', 'traditional_innovator', 'B', 'rooftop', 'പ്രൊപ്രൈറ്റർഷിപ്പിന് DPIIT കിട്ടുമോ?\nആളുകൾ ചോദിക്കുന്ന സംശയം.\nഉത്തരം ഇതാ.', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ പുതിയ ഷോപ്പിന് DPIIT എടുക്കണം.'), ('V', 'V', 'ആര്യേ, ഒറ്റയ്ക്കുള്ള പ്രൊപ്രൈറ്റർഷിപ്പ് മതിയോ?'), ('A', 'A', 'പ്രൊപ്രൈറ്റർഷിപ്പിന് DPIIT കിട്ടില്ല.'), ('V', 'wide', 'കമ്പനിയോ LLP-യോ ആയി രജിസ്റ്റർ ചെയ്യണം.')],
 'വ്യക്തിഗത ബിസിനസ്\nപോരാത്തത് എന്തുകൊണ്ട്', topics.CTAS['sui'][1], theme='new',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് സംരംഭങ്ങൾക്ക് DPIIT അംഗീകാരം ലഭിക്കില്ല. അതിനായി പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആയി മാറേണ്ടതുണ്ട്. BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Proprietorship ventures are not eligible for DPIIT recognition. You need a private limited company or LLP. Comment BENEFITS.',
 cap_mg='Proprietorship rambhangalkku DPIIT angikaram labhikkilla. Athinayi private limited allengil LLP aayi marandathu undu. BENEFITS ennu comment cheyoo.')

duo('ud144', 'investor_ready', 'B', 'metro', 'ടേൺഓവർ പരിധി കൂടിയാൽ\nDPIIT പോകുമോ?\nനിയമം എന്താണ്?', [('A', 'wide', 'കിരണേ, നമ്മുടെ കമ്പനിയുടെ ടേൺഓവർ കുറെ കൂടി.'), ('V', 'V', 'അഞ്ജലീ, ഇനി DPIIT അംഗീകാരം റദ്ദാകുമോ?'), ('A', 'A', 'വരുമാന പരിധി കടന്നാൽ അംഗീകാരം നഷ്ടപ്പെടും.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 'പരിധി പാലിക്കുക\nസൂക്ഷിച്ചു ചെയ്യുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ വിറ്റുവരവ് നിശ്ചിത പരിധി കടന്നാൽ DPIIT അംഗീകാരം നിലനിൽക്കില്ല. നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക. DPIIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='If turnover exceeds the limit, DPIIT recognition will not apply. Know the rules before proceeding. Comment DPIIT.',
 cap_mg='Kompaniyude vittuvaravu nishchitha paridhi kadannal DPIIT angikaram nilanilkkilla. Niyamakal arinju pravarthikkuka. DPIIT ennu comment cheyoo.')

duo('ud145', 'tech_founder', 'B', 'home', 'ഇന്നൊവേഷൻ ഇല്ലെങ്കിൽ\nDPIIT കിട്ടുമോ?\nറിയൽ കഥ.', [('A', 'wide', 'അരുണേ, നമ്മുടെ ബിസിനസ് ഒരു സാധാരണ കടയാണ്.'), ('V', 'V', 'സ്നേഹേ, ഇതിനും DPIIT കിട്ടുമോ എന്ന് നോക്കാം.'), ('A', 'A', 'വ്യത്യസ്തമായ ഉൽപ്പന്നമോ സേവനമോ വേണം.'), ('V', 'wide', 'സാധാരണ സ്റ്റോറിന് ഇത് കിട്ടില്ല.')],
 'പുതുമ വേണം\nവളർച്ച വേണം', topics.CTAS['sui'][0], theme='crm',
 cap_ml='വളർച്ചയും പുതുമയുമുള്ള ബിസിനസുകൾக்கே DPIIT അംഗീകാരം ലഭിക്കൂ. സാധാരണ വ്യാപാരങ്ങൾക്ക് ഇത് ബാധകമല്ല. DPIIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Only businesses with innovation and scalability get DPIIT recognition. Ordinary shops do not qualify. Comment DPIIT.',
 cap_mg='Vlarchayum puthumayumulla bisnisukalkke DPIIT angikaram labhicchu. Sadharana vyaparangalkku ithu badhakamalla. DPIIT ennu comment cheyoo.')

duo('ud146', 'grant_seeker', 'B', 'office', 'ആദ്യം ട്രേഡ്മാർക്ക് എടുക്കണോ\nഅതോ DPIIT എടുക്കണോ?\nശരിയായ വഴി.', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ബ്രാന്റ് രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'V', 'നേഹ, ഏതാണ് ആദ്യം ചെയ്യേണ്ടതെന്ന് സംശയമുണ്ട്.'), ('A', 'A', 'രണ്ടും വ്യത്യസ്ത നടപടിക്രമങ്ങളാണ്.'), ('V', 'wide', 'ആവശ്യത്തിനനുസരിച്ച് തിരഞ്ഞെടുക്കുക.')],
 'നിങ്ങളുടെ സുഹൃത്ത്\nഇത് കാണുക', topics.CTAS['sui'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്കും DPIIT അംഗീകാരവും വ്യത്യസ്ത ആവശ്യങ്ങൾക്കുള്ളതാണ്. ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Trademark and DPIIT recognition serve different purposes. Send this to that friend who is starting a business.',
 cap_mg='Trademarkum DPIIT angikaravum vithyatha avashyangalkkulla thannanu. Bisnis thudangunna aa suhruthinu ithu ayachu kodukoo.')

