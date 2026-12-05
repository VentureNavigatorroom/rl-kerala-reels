# sk: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md075', 'idea_stage', 'A', 'office', 'KSUM പോർട്ടലിൽ\nആദ്യം അക്കൗണ്ട്\nപിന്നെ അപേക്ഷ', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പ് ഐഡിയ ഉണ്ട്. ഗ്രാന്റിന് എവിടെയാണ് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'V', 'നേഹ, ആദ്യം KSUM സ്റ്റാർട്ടപ്പ് പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്യണം.'), ('A', 'A', 'അവിടെ സ്വന്തമായി ഒരു യൂസർ അക്കൗണ്ട് ഉണ്ടാക്കണം.'), ('V', 'wide', 'പോർട്ടൽ വഴി മാത്രമാണ് അപേക്ഷ സമർപ്പിക്കേണ്ടത്.')],
 'പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്യൂ\nതുടക്കം കുറിക്കൂ', topics.CTAS['sk'][0], theme='new',
 cap_ml='KSUM ഗ്രാന്റുകൾക്ക് അപേക്ഷിക്കാൻ പോർട്ടൽ വഴി രജിസ്റ്റർ ചെയ്യാം. ആദ്യം നിങ്ങളുടെ അക്കൗണ്ട് തുടങ്ങി യൂണീക്ക് ID നേടുക. പോർട്ടലിൽ അക്കൗണ്ട് എടുത്തിട്ടുണ്ടോ?',
 cap_en='Register on the KSUM startup portal before applying for grants. Create your account and get your Unique ID first. Have you created your account yet?',
 cap_mg='KSUM grant-ukalkk apekshikkan portal vazhi register cheyyam. Aadyam ningalude account thudangi Unique ID neduka. Portal-il account eduthittundo?')

duo('md076', 'kerala_registered', 'A', 'metro', 'DPIIT മാത്രം പോരാ\nകേരളത്തിലും വേണം', [('A', 'wide', 'കിരണേ, ഞങ്ങൾക്ക് DPIIT ഉണ്ട്. ഇനി KSUM ഗ്രാന്റ് നേരിട്ട് കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, കമ്പനി കേരളത്തിൽ രജിസ്റ്റർ ചെയ്തതാണോ എന്ന് നോക്കൂ.'), ('A', 'A', 'KSUM ഗ്രാന്റുകൾക്ക് കേരളത്തിലെ വിലാസവും രജിസ്ട്രേഷനും വേണം.'), ('V', 'wide', 'സംസ്ഥാന രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.')],
 'കേരള രജിസ്ട്രേഷൻ നിർബന്ധം\nഗ്രാന്റുകൾ നേടൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='KSUM പദ്ധതികൾക്ക് DPIIT അംഗീകാരം പോലെ തന്നെ പ്രധാനമാണ് കേരളത്തിലെ രജിസ്ട്രേഷൻ. സ്ഥാപനം കേരളത്തിൽ രജിസ്റ്റർ ചെയ്തതാണോ എന്ന് ഉറപ്പാക്കുക. നിങ്ങളുടെ കമ്പനി കേരളത്തിലാണോ രജിസ്റ്റർ ചെയ്തത്?',
 cap_en='Along with DPIIT recognition, KSUM grants require registration in Kerala. Ensure your company is registered within the state. Is your company registered in Kerala?',
 cap_mg='KSUM padhathikalkk DPIIT angeekaram pole thanne pradhanamanu Kerala-yile registration. Sthapanam Kerala-yil register cheythathano enn urappakkuka. Ningalude company Kerala-yilanon register cheythath?')

duo('mt077', 'idea_stage', 'A', 'beach', '3 കാര്യം:\nKSUM ഗ്രാന്റ്\nഅപേക്ഷിക്കും മുമ്പ്', [('A', 'wide', 'നിഖിലേ, KSUM ഗ്രാന്റിന് അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ദിവ്യേ, പോർട്ടലിൽ യൂണീക്ക് ID ഉണ്ടാക്കുക എന്നതാണ് ആദ്യ പടി.'), ('A', 'A', 'അപേക്ഷ സമർപ്പിക്കുന്നതിന് മുമ്പ് നിബന്ധനകൾ വായിക്കുക.'), ('V', 'wide', 'ലൈവ് കോൾ ഉള്ളപ്പോൾ മാത്രം അപേക്ഷിക്കുക.')],
 'നിബന്ധനകൾ മനസിലാക്കൂ\nകൃത്യമായി അപേക്ഷിക്കൂ', topics.CTAS['sk'][0], theme='tip',
 cap_ml='KSUM ഗ്രാന്റിന് അപേക്ഷിക്കുന്നതിന് മുമ്പ് ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. യൂണീക്ക് ID എടുത്ത് ലൈവ് കോളുകൾ വരുമ്പോൾ മാത്രം അപേക്ഷ നൽകുക. നിങ്ങളുടെ അപേക്ഷ തയ്യാറാണോ?',
 cap_en='Keep these 3 things in mind before applying for KSUM grants. Create your Unique ID and apply during active grant calls. Is your application ready?',
 cap_mg='KSUM grant-in apekshikkunnathin munp ee moonn karyangal shraddhikkoo. Unique ID eduth live calls varumbol mathram apeksha nalkuka. Ningalude apeksha thayaarano?')
