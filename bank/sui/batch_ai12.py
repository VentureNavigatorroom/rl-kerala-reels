# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud115', 'traditional_innovator', 'B', 'home', 'പത്ത് വർഷം കഴിഞ്ഞാൽ\nDPIIT അംഗീകാരം\nകിട്ടുമോ?', [('A', 'wide', 'അരുണേ, പത്ത് വർഷം മുൻപ് തുടങ്ങിയ കമ്പനിയാണ്. DPIIT അപേക്ഷിക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, പത്ത് വർഷം കഴിഞ്ഞാൽ സാധാരണ അപേക്ഷിക്കാൻ കഴിയില്ല.'), ('A', 'A', 'തുടക്കം മുതൽ പത്ത് വർഷം വരെയുള്ള കമ്പനികൾക്കാണ് യോഗ്യത.'), ('V', 'wide', 'നിശ്ചിത സമയപരിധിക്കുള്ളിൽ തന്നെ അപേക്ഷ പൂർത്തിയാക്കണം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്ത് പത്ത് വർഷത്തിനുള്ളിൽ തന്നെ DPIIT അംഗീകാരത്തിന് അപേക്ഷിക്കണം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ.',
 cap_en='DPIIT recognition is only for companies within 10 years of incorporation. Send this to a friend who is starting a business.',
 cap_mg='Company register cheythu pathu varshathinnullil thanne DPIIT angikarathinnu apekshikkanam. Puthiya business thudangunna koottukaranu ee vivarangal ayachu kodukkoo.')

duo('ud116', 'tech_founder', 'A', 'metro', 'തൊഴിൽ നിയമങ്ങളിൽ\nസ്വയം സാക്ഷ്യപ്പെടുത്തൽ\nഅറിയാമോ?', [('A', 'wide', 'കിരണേ, സ്റ്റാർട്ടപ്പിൽ പല നിയമ പരിശോധനകളും വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'അഞ്ജലീ, DPIIT ഉണ്ടെങ്കിൽ സ്വയം സാക്ഷ്യപ്പെടുത്താം എന്ന് അറിയില്ലേ?'), ('A', 'A', 'തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം രേഖ നൽകാൻ അവസരമുണ്ട്.'), ('V', 'wide', 'ഇത് പരിശോധനകളുടെ സങ്കീർണ്ണത വളരെയധികം കുറയ്ക്കും.')],
 'നിയമപരമായ ഇളവ്\nശരിയായി ഉപയോഗിക്കൂ', topics.CTAS['sui'][0], theme='new',
 cap_ml='DPIIT അംഗീകാരമുള്ള കമ്പനികൾക്ക് തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങളിൽ സെൽഫ് സർട്ടിഫിക്കേഷൻ സൗകര്യമുണ്ട്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണമെന്നുണ്ടോ?',
 cap_en='DPIIT startups enjoy self-certification benefits under labour and environmental laws. Do you want to learn more about this?',
 cap_mg='DPIIT angikaramulla companykalkk thozhil, paristhithi niyamangalil self-certification saukaryamund. Ishinekkurichu kooduthal ariyanamundo?')

duo('ut117', 'student_founder', 'B', 'beach', '3 കാര്യം:\nDPIIT കിട്ടാൻ\nവേണ്ട യോഗ്യതകൾ', [('A', 'wide', 'നിഖിലേ, DPIIT അംഗീകാരം കിട്ടാൻ പ്രധാനമായും എന്താണ് വേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ മതിയാകും.'), ('A', 'A', 'രജിസ്റ്റേർഡ് കമ്പനി, പത്ത് വർഷത്തിൽ താഴെ പ്രായം, ഇന്നൊവേഷൻ.'), ('V', 'wide', 'ഈ യോഗ്യതകൾ ഉണ്ടെങ്കിൽ പോർട്ടൽ വഴി അപേക്ഷിക്കാം.')],
 'നിബന്ധനകൾ മനസ്സിലാക്കി\nഅപേക്ഷ സമർപ്പിക്കൂ', topics.CTAS['sui'][1], theme='tip',
 cap_ml='DPIIT അംഗീകാരം നേടാൻ കമ്പനി തരം, ആയുസ്സ്, ഇന്നൊവേഷൻ എന്നിവ പ്രധാനമാണ്. നിങ്ങളുടെ ബിസിനസ് അപേക്ഷിക്കാൻ സജ്ജമാണോ?',
 cap_en='Entity type, company age, and innovation are key for DPIIT recognition. Is your business ready to apply?',
 cap_mg='DPIIT angikaram nedan company tharam, ayussu, innovation enniva pradhanamanu. Ningalude business apekshikkan sajjamano?')

desk('uk003', 'student_founder', 'A', 'ബിസിനസ് മാറ്റിയാൽ\nDPIIT റദ്ദാകുമോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ ബിസിനസ് തുടങ്ങിയാൽ ഞാൻ DPIIT പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പുതിയ മോഡലിൽ ഇന്നൊവേഷൻ വേണം നീ തന്നെ.'), ('W', 'close', 'ആ പേപ്പർ മാറ്റിയാൽ മാത്രം പോരേ?'), ('K', 'panel:laptop', 'ജ്യോതി പഴയ സോഫ്റ്റ്\u200cവെയർ മാറ്റി പുതിയ പ്ലാറ്റ്\u200cഫോം തുടങ്ങി.'), ('K', 'panel:docs', 'അവൾ ഉൽപ്പന്നത്തിന്റെ ഇന്നൊവേഷൻ കാണിച്ച് അപേക്ഷിച്ചു.'), ('W', 'think:idea', 'എന്നാൽ പ്രൊപ്റൈറ്റർഷിപ്പ് ആക്കിയാൽ എളുപ്പമാവില്ലേ?'), ('K', 'panel:cross', 'പ്രൊപ്റൈറ്റർഷിപ്പിന് DPIIT അംഗീകാരം കിട്ടില്ല.'), ('K', 'panel:office', 'പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആകണം.'), ('K', 'panel:shield', 'രൂപീകരിച്ച് പത്ത് വർഷത്തിനുള്ളിൽ ആയിരിക്കണം.'), ('W', 'gag:shake', 'എന്റെ ദൈവമേ, പോർട്ടലിൽ പോയി മാറ്റി എഴുതേണ്ടി വരുമല്ലോ!'), ('K', 'react:laugh', 'കൃത്യമായ വിവരങ്ങൾ നൽകിയാൽ നടപടികൾ എളുപ്പമാണ്.')],
 'ഇന്നൊവേഷൻ തെളിയിക്കൂ\nനല്ല കമ്പനി ഘടന നൽകൂ', topics.CTAS['sui'][0], example='ജ്യോതി', theme='faq', opener='notice',
 cap_ml='DPIIT അംഗീകാരം ലഭിക്കാൻ കമ്പനിക്ക് ഉൽപ്പന്നത്തിലോ സേവനത്തിലോ ഇന്നൊവേഷൻ അല്ലെങ്കിൽ വളർച്ചാ സാധ്യത ഉണ്ടായിരിക്കണം. ഒറ്റയ്ക്കുള്ള പ്രൊപ്റൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഈ അംഗീകാരം ലഭിക്കില്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ LLP ആയിരിക്കണം. കൂടുതൽ സംശയങ്ങളുണ്ടോ?',
 cap_en='DPIIT recognition requires innovation in products or services with a scalable business model. Proprietorships are not eligible for recognition. You must be registered as a Pvt Ltd, LLP, or partnership. Have questions about the eligibility?',
 cap_mg='DPIIT anghikaaram labhikkaan innoveshan ulla business model aavashyamaanu. Proprietorship firmukalkku ithu labhikkilla. Ningalkku sanlayangal undo?')


