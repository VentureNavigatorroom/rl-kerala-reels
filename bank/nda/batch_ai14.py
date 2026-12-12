# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd100', 'vendor_supplier', 'A', 'office', 'പരസ്യമായ കാര്യത്തിന് NDA ഒപ്പിടാമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ഡിസൈൻ പബ്ലിക് ആണ്.'), ('V', 'V', 'നേഹ, എന്നിട്ടും ക്ലയന്റ് NDA ചോദിക്കുന്നു.'), ('A', 'A', 'പൊതുവായി ഉള്ള വിവരങ്ങൾ ഇതിൽ വരില്ല.'), ('V', 'wide', 'പബ്ലിക്കായ വിവരങ്ങൾ NDA ബാധകമല്ല.')],
 'പൊതുവായ കാര്യങ്ങൾ\nഒഴിവാക്കുക', topics.CTAS['nda'][0], theme='faq',
 cap_ml='പബ്ലിക്കായ വിവരങ്ങൾക്ക് NDA ബാധകമല്ല എന്ന് അറിയാമോ? പൊതുവായി കിട്ടുന്ന കാര്യങ്ങൾ ഇതിൽ പെടില്ല. ഇതുപോലെയുള്ള സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Did you know publicly available info is excluded from an NDA? Check what can be protected. What are your doubts about contracts?',
 cap_mg='Public aaya karyangalkku NDA badhakamallennu ariyamo? Pothuvayi kittunna karyangal ithil pedilla. Ithupole ulla samshayangal entokkeyanu?')

duo('ndd103', 'freelancer_nda', 'A', 'home', 'ഒരു വശത്ത് മാത്രം ഉള്ള NDA.', [('A', 'wide', 'അരുണേ, എന്റെ വിവരങ്ങൾ മാത്രം സംരക്ഷിക്കണം.'), ('V', 'V', 'സ്നേഹേ, അവരുടെ ഭാഗത്ത് നിബന്ധനകൾ ഇല്ല.'), ('A', 'A', 'ഇത് രണ്ട് തരത്തിൽ ആകാം.'), ('V', 'wide', 'പരസ്പരമുള്ള കരാറും സാധ്യമാണ്.')],
 'പരസ്പരമുള്ള കരാർ\nപരിഗണിക്കുക', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ഒരു വശത്ത് മാത്രം ഉള്ള NDA ആണോ നിങ്ങൾക്ക് കിട്ടിയത്? പരസ്പരമുള്ളതും ഏകപക്ഷീയവുമായ കരാറുകൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Is it a one-way or mutual NDA? Understand the difference between both types. What are your thoughts on this?',
 cap_mg='Oru vasathu mathram ulla NDA ano ningalukku kittiyathu? Parasparam ullathum ekapakshiyavumaya kararangal entokkeyanu? Ningalude abhiprayam enthanu?')

duo('ndd104', 'employee_nda', 'B', 'metro', 'പോയ ജീവനക്കാരൻ രേഖകൾ എടുത്തു.', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ വിവരങ്ങൾ പുറത്തുപോയി.'), ('V', 'V', 'അഞ്ജലീ, ഇനി കോടതിയെ സമീപിക്കാമോ?'), ('A', 'A', 'ഇഞ്ചങ്ഷൻ പോലുള്ളവ നേടാം.'), ('V', 'wide', 'ശരിയായി തയ്യാറാക്കിയ കരാർ വേണം.')],
 'നിയമപരമായ പരിഹാരം\nതേടുക', topics.CTAS['nda'][1], theme='crm',
 cap_ml='കമ്പനി വിവരങ്ങൾ ചോർന്നാൽ കോടതിയിൽ നിന്ന് പരിഹാരം തേടാം. ശരിയായ രീതിയിൽ തയ്യാറാക്കിയ കരാർ വേണം. ഇതിനെക്കുറിച്ച് എന്താണ് തോന്നുന്നത്?',
 cap_en='Legal remedies like injunctions are available if confidentiality is breached with a proper contract. What do you think about this?',
 cap_mg='Company vivarangal chornal kodathiyil ninnu pariharam thedam. Sariyaya reethiyil thayarakiya kararam venam. Ithinekkurichu enthanu thonnnunnathe?')

duo('ndd105', 'agency_client', 'B', 'office', 'NDA-യിൽ കാലാവധി പറഞ്ഞിട്ടില്ല.', [('A', 'wide', 'രാഹുലേ, എത്ര കാലം ഇത് ബാധകമാണ്?'), ('V', 'V', 'നേഹ, വർഷങ്ങൾ കഴിഞ്ഞാലും ബാധകമോ?'), ('A', 'A', 'കരാറിൽ കൃത്യമായ കാലം വേണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്തത് പ്രശ്നമാണ്.')],
 'കാലാവധി വ്യക്തമായി\nഎഴുതുക', topics.CTAS['nda'][0], theme='faq',
 cap_ml='NDA കരാറിൽ കാലാവധി വ്യക്തമായി എഴുതിയിട്ടുണ്ടോ? എത്ര കാലം വിവരങ്ങൾ രഹസ്യമായി സൂക്ഷിക്കണം എന്ന് അതിൽ പറയണം. നിങ്ങളുടെ കരാറുകളിൽ ഇത് ഉണ്ടോ?',
 cap_en='Does your NDA specify a duration for confidentiality? Make sure the timeframe is clear. Is this included in your contracts?',
 cap_mg='NDA kararil kalavadhi vyaktamayi ezhuthittundo? Ethra kalam vivarangal rahasyamayi sookshikkanam ennu athil parayanam. Ningalude kararangalil ithu undo?')

desk('ndk005', 'freelancer_nda', 'A', 'ഡിസൈൻ അയച്ചു. എതിരാളിയുടെ\nകടയിൽ കാണാമോ?', [('W', 'wide', 'സത്യം പറ, എൻഡിഎ ഒപ്പിടാതെ ഡിസൈൻ കൊടുത്താൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ വിഷ്ണു ചെയ്തതുപോലെ രേഖകൾ കൃത്യമായി തയ്യാറാക്കണം.'), ('W', 'close', 'സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാതെ ഒപ്പിട്ടാൽ കോടതിയിൽ നിൽക്കുമോ?'), ('K', 'panel:docs', 'സംസ്ഥാനത്തെ സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്തെങ്കിൽ മാത്രമേ നടപ്പിലാക്കാൻ കഴിയൂ.'), ('K', 'panel:shield', 'രഹസ്യ വിവരങ്ങൾ എന്തൊക്കെയാണെന്ന് കരാറിൽ കൃത്യമായി നിർവചിച്ചിരിക്കണം.'), ('W', 'think:search', 'പൊതുവായി അറിയാവുന്ന കാര്യങ്ങൾ ഇതിൽ വരുമോ?'), ('K', 'panel:cross', 'ഇല്ല, പബ്ലിക്കായതോ സ്വതന്ത്രമായി വളർന്നതോ ആയ വിവരങ്ങൾ സംരക്ഷിക്കാൻ കഴിയില്ല.'), ('K', 'panel:scale', 'ലംഘനം ഉണ്ടായാൽ കോടതി വഴി ഇൻജങ്ഷൻ പോലുള്ള നിയമപരമായ പരിഹാരങ്ങൾ നേടാം.'), ('W', 'gag:papers', 'എല്ലാം പേപ്പറിൽ എഴുതി വെക്കേണ്ട അവസ്ഥയായി!'), ('K', 'react:laugh', 'സുരക്ഷിതമായി ബിസിനസ് നടത്താൻ നിയമം കൃത്യമായി അറിഞ്ഞിരിക്കണം.')],
 'കരാർ കൃത്യമാക്കുക\nസേഫ് ആകുക', topics.CTAS['nda'][0], example='വിഷ്ണു', theme='faq', opener='notice',
 cap_ml='എൻഡിഎ കരാർ നിയമപരമായി നിലനിൽക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം എന്ന് നോക്കാം.',
 cap_en='Important points to make your NDA enforceable under Indian law.',
 cap_mg='എൻഡിഎ കരാറിനെക്കുറിച്ച് എന്തെങ്കിലും സംശയങ്ങൾ ഉണ്ടോ?')
