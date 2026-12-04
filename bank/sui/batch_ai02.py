# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud069', 'tech_founder', 'A', 'office', 'പ്രൊപ്രൈറ്റർഷിപ്പിന് DPIIT കിട്ടുമോ?\nപലർക്കും തെറ്റുന്ന കാര്യം', [('A', 'wide', 'രാഹുലേ, എന്റെ പ്രൊപ്രൈറ്റർഷിപ്പിന് DPIIT കിട്ടുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, അത് പ്രൊപ്രൈറ്റർഷിപ്പിന് കിട്ടില്ല.'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആയിരിക്കണം.'), ('V', 'wide', 'അംഗീകാരം വേണമെങ്കിൽ സ്ട്രക്ചർ മാറ്റണം.')],
 'ശരിയായ ബിസിനസ് സ്ട്രക്ചർ\nആദ്യമേ തിരഞ്ഞെടുക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് DPIIT അംഗീകാരം ലഭിക്കില്ല. പ്രൈവറ്റ് ലിമിറ്റഡ്, LLP, പാർട്ണർഷിപ്പ് അല്ലെങ്കിൽ കോഓപ്പറേറ്റീവ് സൊസൈറ്റി എന്നിവയ്ക്കാണ് അർഹത. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ കമ്പനി സ്ട്രക്ചർ ഏതാണ്?',
 cap_en='Proprietorships are not eligible for DPIIT recognition. Private limited companies, LLPs, registered partnerships, or cooperative societies can apply. Comment for details. What is your business structure?',
 cap_mg='Proprietorship sthapanangalkku DPIIT anangeekaram labhikkilla. Private limited company, LLP, registered partnership allenkil cooperative society ennivaykkannu arhatha. Kooduthal vivarangalkku comment cheyyu. Ningalude company structure ethanu?')

duo('ud070', 'student_founder', 'A', 'library', 'DPIIT കിട്ടിയാൽ\nടാക്സ് ഇളവ് ഓട്ടോമാറ്റിക്കാണോ?', [('A', 'wide', 'അനൂപേ, DPIIT കിട്ടി, ഇനി ടാക്സ് അടയ്ക്കേണ്ടല്ലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ടാക്സ് ഇളവ് ഓട്ടോമാറ്റിക്കല്ല.'), ('A', 'A', 'അതിന് പ്രത്യേക ആപ്ലിക്കേഷൻ നൽകണം.'), ('V', 'wide', 'അംഗീകാരവും ടാക്സ് ഇളവും രണ്ടാണ്.')],
 'ഇളവുകൾ ലഭിക്കാൻ\nവേറെ അപേക്ഷിക്കണം', topics.CTAS['sui'][1], theme='faq',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചതുകൊണ്ട് മാത്രം ടാക്സ് ഹോളിഡേ ലഭിക്കില്ല. ഇതിനായി ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിന് പ്രത്യേക അപേക്ഷ നൽകണം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. നിങ്ങൾ അപേക്ഷ നൽകിയിട്ടുണ്ടോ?',
 cap_en='DPIIT recognition does not automatically grant a tax holiday. A separate application to the Inter-Ministerial Board is required. Comment for details. Have you applied for the tax holiday?',
 cap_mg='DPIIT anangeekaram labhichathukondu mathram tax holiday labhikkilla. Ithinayi Inter-Ministerial Board-inullil prathyeka apeksha nalkanam. Kooduthal vivarangalkku comment cheyyu. Ningal apeksha nalkiyittundo?')

duo('ud073', 'grant_seeker', 'B', 'home', 'ലേബർ നിയമങ്ങളിൽ\nസ്വയം സാക്ഷ്യപ്പെടുത്തൽ', [('A', 'wide', 'അരുണേ, ലേബർ പരിശോധനകൾ പേടിയാണോ?'), ('V', 'V', 'സ്നേഹേ, DPIIT ഉണ്ടെങ്കിൽ പേടിക്കേണ്ടതില്ല.'), ('A', 'A', 'തൊഴിൽ പരിസ്ഥിതി നിയമങ്ങൾ സ്വയം സാക്ഷ്യപ്പെടുത്താം.'), ('V', 'wide', 'തുടക്കത്തിൽ ഇത് വലിയ ആശ്വാസമാണ്.')],
 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ\nസൗകര്യം ഉപയോഗിക്കൂ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='DPIIT അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ സൗകര്യമുണ്ട്. പരിശോധനകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ. ഈ സൗകര്യം ഉപയോഗിച്ചിട്ടുണ്ടോ?',
 cap_en='DPIIT recognised startups get self-certification benefits under labour and environmental laws. This reduces compliance burdens. Comment for details. Have you used this feature?',
 cap_mg='DPIIT anangeekaramulla startups-nnu thozhil paristhithi niyamangalil swayam sakshyapedduthal soukaryamundu. Parisodhanakal ozhivakkan ithu sahayikkum. Kooduthal ariyan comment cheyyu. Ee soukaryam upayogichittundo?')

duo('ut075', 'tech_founder', 'B', 'beach', '3 കാര്യം:\nDPIIT അംഗീകാരത്തിന്', [('A', 'wide', 'നിഖിലേ, DPIIT കിട്ടാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ദിവ്യേ, ഇന്നൊവേഷൻ അല്ലെങ്കിൽ മാറ്റങ്ങൾ വേണം.'), ('A', 'A', 'വളരാൻ സാധ്യതയുള്ള ബിസിനസ് ആകണം.'), ('V', 'wide', 'പ്രൊപ്രൈറ്റർഷിപ്പ് ആയിരിക്കരുത്.')],
 'ശരിയായ മാനദണ്ഡങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['sui'][0], theme='tip',
 cap_ml='DPIIT അംഗീകാരം ലഭിക്കാൻ ഇന്നൊവേഷൻ, ബിസിനസ് സ്കേലബിലിറ്റി, ശരിയായ കമ്പനി സ്ട്രക്ചർ എന്നിവ അത്യാവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ ബിസിനസ് റെഡിയാണോ?',
 cap_en='Innovation, business scalability, and an eligible legal entity are essential for DPIIT recognition. Comment for more details. Is your business ready?',
 cap_mg='DPIIT anangeekaram labhikkan innovation, business scalability, sarijaya company structure ennivayathyaavasyamannu. Kooduthal vivarangalkku comment cheyyu. Ningalude business ready-aano?')
