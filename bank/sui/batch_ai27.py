# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud197', 'tech_founder', 'A', 'office', 'DPIIT കിട്ടിയാൽ\nടാക്സ് ഒഴിവാകുമോ?\nതെറ്റിദ്ധാരണ മാറ്റാം', [('A', 'wide', 'രാഹുലേ, DPIIT അംഗീകാരം കിട്ടിയാൽ വരുമാനനികുതി പൂർണ്ണമായി ഒഴിവാകുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ ടാക്സ് ഇളവ് ഓട്ടോമാറ്റിക്കായി ലഭിക്കില്ല.'), ('A', 'A', 'ടാക്സ് ഇളവിനായി ഇൻ്റർ മിനിസ്റ്റീരിയൽ ബോർഡിൽ പ്രത്യേക അപേക്ഷ നൽകണം.'), ('V', 'wide', 'അംഗീകാരവും ടാക്സ് ഇളവും രണ്ട് വേറെ കാര്യങ്ങളാണ്.')],
 'അംഗീകാരം വേറെ\nടാക്സ് ഇളവ് വേറെ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചാൽ ഉടൻ ടാക്സ് ഇളവ് ലഭിക്കില്ല. ഇതിനായി ഇൻ്റർ മിനിസ്റ്റീരിയൽ ബോർഡിൽ വേറെ തന്നെ അപേക്ഷിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കുറിക്കൂ. DPIIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="DPIIT recognition doesn't give an automatic tax holiday. A separate application to the Inter-Ministerial Board is required. Comment DPIIT for details.",
 cap_mg='DPIIT angheekaram kittiyal udan tax ilavu kittilla. Idhinayi Inter Ministerial Boardil vere apekshikkanam. DPIIT enn comment cheyyu.')

duo('ud198', 'grant_seeker', 'A', 'rooftop', 'പ്രൊപ്രൈറ്റർഷിപ്പിന്\nDPIIT അംഗീകാരം\nകിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ വ്യക്തിഗത ബിസിനസിന് DPIIT അംഗീകാരം അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, വ്യക്തിഗത പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഇത് ലഭിക്കില്ല.'), ('A', 'A', 'പൈവറ്റ് ലിമിറ്റഡ്, LLP അല്ലെങ്കിൽ പാർട്ട്ണർഷിപ്പ് ആയിരിക്കണം.'), ('V', 'wide', 'നിയമപരമായ കമ്പനി ഘടന ഉള്ളവർക്ക് മാത്രമേ അപേക്ഷിക്കാനാകൂ.')],
 'കമ്പനി ഘടന പ്രധാനം\nപ്രൊപ്രൈറ്റർഷിപ്പ് മാറ്റൂ', topics.CTAS['sui'][1], theme='crm',
 cap_ml='വ്യക്തിഗത പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് DPIIT അംഗീകാരം ലഭിക്കില്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആയി രജിസ്റ്റർ ചെയ്യണം. കൂടുതൽ അറിയാൻ BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Sole proprietorships are not eligible for DPIIT recognition. You need a Private Limited, LLP, or registered partnership. Comment BENEFITS to learn more.',
 cap_mg='Sole proprietorship sthapanangalkk DPIIT angheekaram kittilla. Pvt Ltd allenkil LLP aakanam. BENEFITS enn comment cheyyu.')

duo('ud200', 'investor_ready', 'A', 'metro', '10 വർഷം കഴിഞ്ഞാൽ\nDPIIT അംഗീകാരം\nനഷ്ടപ്പെടുമോ?', [('A', 'wide', 'കിരണേ, കമ്പനി തുടങ്ങി 10 വർഷം കഴിഞ്ഞാൽ DPIIT ആനുകൂല്യം നിൽക്കുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, രജിസ്ട്രേഷൻ കഴിഞ്ഞ് 10 വർഷം വരെയേ DPIIT പദവി ലഭിക്കൂ.'), ('A', 'A', 'ഡിപ് ടെക് കമ്പനികൾക്ക് ഇത് 20 വർഷം വരെ ലഭ്യമാണ്.'), ('V', 'wide', 'കാലാവധി കഴിയുന്നതിന് മുൻപ് തന്നെ ആനുകൂല്യങ്ങൾ ഉപയോഗിക്കുക.')],
 'കാലാവധി ഓർക്കുക\nകൃത്യമായി വിനിയോഗിക്കൂ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനി തുടങ്ങി 10 വർഷം വരെയാണ് സാധാരണ DPIIT സ്റ്റാറ്റസ് ലഭിക്കുക. ഡിപ് ടെക് സ്ഥാപനങ്ങൾക്ക് ഇത് 20 വർഷമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് DPIIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='DPIIT startup recognition is valid for up to 10 years from incorporation, or 20 years for Deep Tech startups. Comment DPIIT to know details.',
 cap_mg='Company thudanghi 10 varsham vareyanu DPIIT status labhikkuka. Kooduthal vivarangalkk DPIIT enn comment cheyyu.')

duo('ud201', 'traditional_innovator', 'B', 'home', 'ബിസിനസ് തുടങ്ങുന്ന\nഗൾഫ് സുഹൃത്തിന്\nഇതൊന്ന് അയക്കൂ', [('A', 'wide', 'അരുണേ, നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് DPIIT ഉപകാരപ്പെടുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ഇന്നൊവേഷനും വിപുലീകരണ സാധ്യതയുമുള്ള പദ്ധതിയാണെങ്കിൽ അപേക്ഷിക്കാം.'), ('A', 'A', 'തൊഴിൽ നിയമങ്ങളിലും പരിസ്ഥിതി നിയമങ്ങളിലും സ്വയം സാക്ഷ്യപ്പെടുത്തൽ നടത്താം.'), ('V', 'wide', 'പുതിയ ടെൻഡറുകളിലും കേന്ദ്ര സ്കീമുകളിലും മുൻഗണന ലഭിക്കും.')],
 'പുതിയ സംരംഭകർക്കായി\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['sui'][1], theme='crm',
 cap_ml='നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസി സുഹൃത്തുക്കൾക്കായി DPIIT അംഗീകാരത്തിൻ്റെ വിവരങ്ങൾ പങ്കുവെക്കൂ. ഈ പോസ്റ്റ് അവർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Share this with your friends planning to launch a business in Kerala. DPIIT recognition offers self-certification and tender benefits. Send this to them now.',
 cap_mg='Naattil puthiya business thudanghan agrahikkunna pravasi suhruthukalkkayi idh ayachu kodukkoo. Idh avarkk share cheyyu.')

duo('ud202', 'grant_seeker', 'A', 'beach', 'ടേൺഓവർ പരിധി\n200 കോടിയായി\nഉയർത്തിയത് അറിഞ്ഞോ?', [('A', 'wide', 'നിഖിലേ, DPIIT അംഗീകാരത്തിനുള്ള വാർഷിക ടേൺഓവർ പരിധി എത്രയാണ്?'), ('V', 'V', 'ദിവ്യേ, ഏതെങ്കിലും വർഷം ടേൺഓവർ 200 കോടി കവിയാൻ പാടില്ല.'), ('A', 'A', 'ഡിപ് ടെക് ബിസിനസുകൾക്ക് ഈ പരിധി 300 കോടിയാണ്.'), ('V', 'wide', 'നിശ്ചിത പരിധി കഴിഞ്ഞാൽ DPIIT സ്റ്റാറ്റസ് മാറുന്നതാണ്.')],
 'ടേൺഓവർ പരിധി കാണൂ\nനിയമങ്ങൾ മനസ്സിലാക്കൂ', topics.CTAS['sui'][0], theme='new',
 cap_ml='DPIIT അംഗീകാരത്തിന് ബിസിനസിൻ്റെ ഒരു വർഷത്തെയും ടേൺഓവർ 200 കോടി കവിയരുത്. ഡിപ് ടെക് കമ്പനികൾക്ക് ഇത് 300 കോടിയാണ്. DPIIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The turnover threshold for DPIIT recognition is up to Rs 200 crore in any financial year, and Rs 300 crore for Deep Tech. Comment DPIIT for clarity.',
 cap_mg='DPIIT angheekarathin valarchayude turnover paridhi 200 crore aanu. Kooduthal ariyan DPIIT enn comment cheyyu.')

duo('ut203', 'tech_founder', 'B', 'classroom', '3 കാര്യം:\nDPIIT അംഗീകാരത്തിന്\nആവശ്യമായ യോഗ്യതകൾ', [('A', 'wide', 'ആദർശേ, DPIIT അപേക്ഷ സമർപ്പിക്കുന്നതിന് മുൻപ് നോക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നിമ്മീ, ഒന്ന്, പൈവറ്റ് ലിമിറ്റഡ്, LLP അല്ലെങ്കിൽ പാർട്ട്ണർഷിപ്പ് ആയിരിക്കണം.'), ('A', 'A', 'രണ്ട്, ഉൽപ്പന്നത്തിലോ സേവനത്തിലോ ഇന്നൊവേഷൻ അല്ലെങ്കിൽ മെച്ചപ്പെടുത്തൽ വേണം.'), ('V', 'wide', 'മൂന്ന്, വളർച്ചാ സാധ്യതയുള്ള ബിസിനസ് മോഡൽ തെളിയിക്കണം.')],
 'മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ\nDPIIT അപേക്ഷിക്കൂ', topics.CTAS['sui'][1], theme='tip',
 cap_ml='DPIIT അപേക്ഷിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ ബിസിനസ് മോഡൽ, കമ്പനി ഘടന, ഇന്നൊവേഷൻ എന്നിവ പരിശോധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Here are 3 key criteria for DPIIT startup recognition: legal entity structure, innovation in product/service, and scalability. Comment BENEFITS for details.',
 cap_mg='DPIIT apekshikkunnadhin munp 3 karyangal shraddhikkuka. Kooduthal ariyan BENEFITS enn comment cheyyu.')

