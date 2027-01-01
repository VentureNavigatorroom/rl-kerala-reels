# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd184', 'key_hire', 'A', 'office', 'കമ്പനി ഷെയർ വാങ്ങാൻ\nഓപ്ഷൻ തരുമ്പോൾ\nഅത് ഷെയർ അല്ല!', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിന് ESOP കൊടുക്കുമ്പോൾ\nഅത് ഷെയർ അല്ലേ എന്ന് ചോദ്യം.'), ('V', 'V', 'നേഹ, അല്ല, ഇത് ഭാവിയിൽ വാങ്ങാനുള്ള\nഒരു ഓപ്ഷൻ മാത്രമാണ്.'), ('A', 'A', 'ഗ്രാൻ്റ് തീയതി മുതൽ ഒരു വർഷം\nകഴിഞ്ഞേ വെസ്റ്റിംഗ് നടക്കൂ.'), ('V', 'wide', 'ഉടൻ ഷെയർ ഉടമയാകില്ല,\nഓപ്ഷൻ മാത്രമാണ് കിട്ടുന്നത്.')],
 'ഓപ്ഷൻ എന്നാൽ ഓഹരിയല്ല\nവ്യക്തത വേണം', topics.CTAS['esop'][0], theme='faq',
 cap_ml='കമ്പനി സ്റ്റാഫിന് ESOP നൽകുമ്പോൾ അത് നേരിട്ട് ഷെയർ അല്ല. ഭാവിയിൽ വാങ്ങാനുള്ള ഓപ്ഷൻ മാത്രമാണ്. ഇതിനെക്കുറിച്ച് അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Giving ESOP is not giving shares directly. It is an option to buy later. Comment below to know more.',
 cap_mg='Kompaniyile staffinu ESOP kodukumpol athu nerittu share alla. Bhaviyil vanguvanulla option mathramanu. Ithinekkurichu ariyian comment cheyoo.')

duo('esd186', 'investor_pool', 'A', 'rooftop', 'നിക്ഷേപകർ നോക്കുന്നത്\nഈ ഒരു ടേബിൾ!', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാർട്ടപ്പിൽ ESOP പൂൾ\nവെക്കുമ്പോൾ സംശയം.'), ('V', 'V', 'ആര്യേ, ഇത് കമ്പനിയുടെ ക്യാപ്\nടേബിളിൽ മാറ്റങ്ങൾ വരുത്തും.'), ('A', 'A', 'സ്ഥാപകരുടെ ശതമാനം\nഇതുമൂലം കുറയാം.'), ('V', 'wide', 'നിക്ഷേപകർ ഇത് കൃത്യമായി\nപരിശോധിക്കും.')],
 'ക്യാപ് ടേബിൾ ശ്രദ്ധിക്കുക\nപൂൾ കരുതലോടെ വെക്കുക', topics.CTAS['esop'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പിൽ ESOP പൂൾ ഉണ്ടാക്കുമ്പോൾ ക്യാപ് ടേബിളിൽ മാറ്റം വരും. നിക്ഷേപകർ ഇത് പരിശോധിക്കും. വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Creating an ESOP pool changes the cap table. Investors review this carefully. Comment to know more.',
 cap_mg='Startuppil ESOP pool undakkumpol cap table-il matram varum. Nikeshepar ithu parisodikkum. Vivarangalkku comment cheyoo.')

duo('esd188', 'first_hires', 'B', 'metro', 'വാട്സാപ്പിൽ പറഞ്ഞ ഓഫർ\nESOP ആകുമോ?', [('A', 'wide', 'കിരണേ, വാട്സാപ്പിൽ തന്ന വാക്ക്\nESOP ആയി കണക്കാക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, ഔദ്യോഗിക സ്കീമും\nഎഴുതി തയ്യാറാക്കിയ ഗ്രാൻ്റും വേണം.'), ('A', 'A', 'ബോർഡ് തീരുമാനവും\nസ്പെഷ്യൽ റെസല്യൂഷനും വേണം.'), ('V', 'wide', 'വാക്കാലുള്ള വാഗ്ദാനങ്ങൾക്ക്\nനിയമപരമായ സാധുതയില്ല.')],
 'വാട്സാപ്പ് വാഗ്ദാനം പോരാ\nരേഖകൾ വേണം', topics.CTAS['esop'][0], theme='crm',
 cap_ml='വാട്സാപ്പിൽ പറയുന്ന വാഗ്ദാനങ്ങൾ ESOP ആകില്ല. കൃത്യമായ രേഖകളും സ്പെഷ്യൽ റെസല്യൂഷനും വേണം. കമന്റ് ചെയ്ത് കൂടുതൽ അറിയൂ.',
 cap_en='WhatsApp promises are not ESOPs. Proper documents and special resolutions are needed. Comment to learn more.',
 cap_mg='Whatsapp-il parayunna vagdanamkal ESOP akilla. Krithyamaya rekhakalum special resolution-um venam. Comment cheythu kooduthal ariyoo.')

duo('est189', 'esop_employee', 'B', 'classroom', '3 കാര്യം:\nESOP നൽകും മുൻപ്\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ആദർശേ, ഓഫർ ലെറ്ററിൽ ESOP ഉണ്ടെങ്കിൽ\nഈ കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'നിമ്മീ, ഒന്ന്, വെസ്റ്റിംഗ് കാലയളവ്\nകൃത്യമായി മനസ്സിലാക്കുക.'), ('A', 'A', 'രണ്ട്, എക്സർസൈസ് വിലയും\nനികുതി നിയമങ്ങളും നോക്കുക.'), ('V', 'wide', 'മൂന്ന്, സ്കീം രേഖകൾ\nനേരിൽ വായിച്ചു നോക്കുക.')],
 'ഓപ്ഷൻ സ്വീകരിക്കും മുൻപ്\nനിയമങ്ങൾ പരിശോധിക്കുക', topics.CTAS['esop'][1], theme='tip',
 cap_ml='ഓഫർ ലെറ്ററിൽ ESOP കിട്ടുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. കൂടുതൽ അറിയാൻ OPTIONS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Key things to check when you get ESOP in your offer letter. Comment OPTIONS to know more.',
 cap_mg='Offer letter-il ESOP kittumpol shraddikkenda pradhana karyangal. Kooduthal ariyian OPTIONS ennu comment cheyoo.')

desk('esk009', 'key_hire', 'A', 'പ്രധാന ജോലിക്കാരന് ESOP;\nപ്രൊമോട്ടർക്ക് കിട്ടുമോ?', [('W', 'wide', 'സത്യം പറ, ഹേമ കമ്പനിയിൽ ഡയറക്ടറാണ്. അവൾക്ക് ESOP കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഡിപിഐഐടി അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് ചില ഇളവുകളുണ്ട്.'), ('W', 'close', 'പത്ത് ശതമാനത്തിൽ കൂടുതൽ കൈവശം വെച്ചാലോ?'), ('K', 'panel:cross', 'സാധാരണയായി പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഉള്ള പ്രൊമോട്ടർമാർക്ക് ഇത് കിട്ടില്ല.'), ('K', 'panel:shield', 'എന്നാൽ DPIIT അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പിൽ പത്ത് വർഷം വരെ ഇളവ് ലഭിക്കും.'), ('W', 'think:search', 'നികുതി അടയ്ക്കുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('K', 'wide', 'ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ ഫെയർ വാല്യൂവും വിലയും തമ്മിലുള്ള വ്യത്യാസം ശമ്പളമായി കണക്കാക്കും.'), ('K', 'panel:certificate', 'ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ മാത്രമേ നികുതി അടക്കുന്നത് നീട്ടി വെക്കാൻ കഴിയൂ.'), ('W', 'gag:shake', 'എല്ലാം കൃത്യമായി നോക്കിയില്ലെങ്കിൽ പണി കിട്ടും!'), ('K', 'wide', 'ശരിയായ നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.')],
 'ഡിപിഐഐടി അംഗീകാരം മാത്രം\nനികുതി ഇളവിന് പോരാ.', topics.CTAS['esop'][0], example='ഹേമ', theme='faq', opener='office',
 cap_ml='പ്രൊമോട്ടർമാർക്കും ഡയറക്ടർമാർക്കും ESOP കിട്ടുമോ? നികുതി ഇളവുകളും ഐഎംബി സർട്ടിഫിക്കറ്റും അറിയാം. ESOP എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Can promoters and directors get ESOP? Understanding tax deferral and IMB certificates.',
 cap_mg='പ്രൊമോട്ടർമാർക്കും ഡയറക്ടർമാർക്കും ESOP കിട്ടുമോ?')

