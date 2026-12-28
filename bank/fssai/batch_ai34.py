# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd194', 'cloud_kitchen', 'B', 'office', 'റിസ്ക് ബേസ്ഡ് ഇൻസ്പെക്ഷൻ:\nറസ്റ്റോറന്റുകളിൽ FSSAI\nപരിശോധന എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, കംപ്ലയൻസ് ഹിസ്റ്ററി നോക്കിയാണ് FSSAI പരിശോധന.'), ('V', 'V', 'നേഹ, അതായത് എല്ലാ ദിവസവും റെയ്ഡ് വരുമോ?'), ('A', 'A', 'ഇല്ല, കൃത്യമായി നിയമങ്ങൾ പാലിക്കുന്നവരെ കുറച്ചേ പരിശോധിക്കൂ.'), ('V', 'wide', 'വിശ്വാസ്യത ഉണ്ടെങ്കിൽ പരിശോധനകളുടെ എണ്ണം കുറയും.')],
 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക,\nപരിശോധനകളിൽ ടെൻഷൻ കുറയ്ക്കാം.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='FSSAI റിസ്ക് ബേസ്ഡ് ഇൻസ്പെക്ഷൻ രീതി എങ്ങനെയാണെന്ന് നോക്കാം. നിയമങ്ങൾ പാലിക്കുന്ന സ്ഥാപനങ്ങൾക്ക് പരിശോധനകൾ കുറവായിരിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Know how FSSAI risk-based inspection works for food businesses. Compliant businesses face fewer audits. Share this with someone who needs to know.',
 cap_mg='FSSAI risk-based inspection eanganeyaannennu nokkaam. Niyamangal paalikkunna sthaapanangalkku parishodhanakal kuravaayirikkum. Share this with someone who needs to know.')

duo('fsd195', 'packaged_food', 'A', 'library', 'വെള്ളം ഉപയോഗിക്കുന്നവർ:\nIS 10500 പ്രകാരം\nടെസ്റ്റ് ചെയ്യേണ്ടത് എപ്പോൾ?', [('A', 'wide', 'അനൂപേ, ഉൽപ്പന്നങ്ങളിൽ ഉപയോഗിക്കുന്ന വെള്ളം എപ്പോഴൊക്കെ പരിശോധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, മുനിസിപ്പൽ വെള്ളത്തിന് ബില്ലുണ്ടെങ്കിൽ മതിയോ?'), ('A', 'A', 'അതെ, മുനിസിപ്പൽ സപ്ലൈ ആണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ മതി.'), ('V', 'wide', 'സ്വകാര്യ സപ്ലയർ ആണെങ്കിൽ വർഷത്തിലൊരിക്കൽ ടെസ്റ്റ് വേണം.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം,\nഉൽപ്പന്ന സുരക്ഷയ്ക്ക് അടിത്തറ.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഭക്ഷ്യ ഉൽപ്പന്നങ്ങളിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിന്റെ പരിശോധനാ നിയമങ്ങൾ എന്തൊക്കെയാണ്? മുനിസിപ്പൽ സപ്ലൈയും പ്രൈവറ്റ് സപ്ലൈയും തമ്മിലുള്ള വ്യത്യാസം അറിയൂ.',
 cap_en='What are the water testing rules for food products? Know the difference between municipal supply and private suppliers.',
 cap_mg='Bhakshya ulppannangalil upayogikkunna vellathinte parishodhana niyamangal enthennokskeyaanu? Municipal supply and private supplier vyathyasam ariyu.')

duo('fsd196', 'spice_exporter', 'B', 'rooftop', 'വെജ് ലോഗോയും തീയതിയും:\nപാക്കറ്റിൽ എന്തെല്ലാം\nനിർബന്ധമായും വേണം?', [('A', 'wide', 'ശ്യാമേ, പ്രീ പാക്ക് ചെയ്ത ഭക്ഷണത്തിൽ എന്തൊക്കെ ലേബൽ വേണം?'), ('V', 'V', 'ആര്യേ, പച്ചയോ ചുവപ്പോ ചിഹ്നവും ചേരുവകളും മാത്രം മതിയോ?'), ('A', 'A', 'അല്ല, പോഷക വിവരങ്ങളും അലർജികളും വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'നിർമ്മാണ തീയതിയും കാലാവധിയും കൃത്യമായി രേഖപ്പെടുത്തണം.')],
 'കൃത്യമായ ലേബലിംഗ്,\nഉപഭോക്താക്കളുടെ വിശ്വാസം.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഭക്ഷ്യ പാക്കറ്റുകളിൽ ലേബൽ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന വിവരങ്ങൾ എന്തൊക്കെയാണ്? വെജ് സിംബൽ മുതൽ തീയതി വരെ കൃത്യമായി ചേർക്കുക.',
 cap_en='What are the essential labeling requirements for food packages? From veg symbols to dates, ensure full compliance.',
 cap_mg='Bhakshya packetukalil label cheyyumbol shraddhikkenda pradhaana vivarangal enthennokskeyaanu? Veg symbol muthal theeyathi vare krtamaayi cherkkuka.')

duo('fsd197', 'cafe_owner', 'A', 'metro', 'ഫുഡ് സേഫ്റ്റി സൂപ്പർവൈസർ:\nഎത്ര ജീവനക്കാർക്ക്\nഒരാൾ വേണം?', [('A', 'wide', 'കിരണേ, സ്ഥാപനത്തിൽ എത്ര ജീവനക്കാർ ഉണ്ടായാൽ സൂപ്പർവൈസർ വേണം?'), ('V', 'V', 'അഞ്ജലീ, ലൈസൻസുള്ള സ്ഥാപനങ്ങൾക്ക് ഇത് ബാധകമാണോ?'), ('A', 'A', 'ഓരോ ഇരുപത്തിയഞ്ച് ജീവനക്കാർക്കും ഒരു ഫോസ്റ്റാക് പരിശീലനം ലഭിച്ചയാൾ വേണം.'), ('V', 'wide', 'ഭക്ഷ്യ സുരക്ഷ ഉറപ്പാക്കാൻ ഈ സർട്ടിഫിക്കേഷൻ അത്യാവശ്യമാണ്.')],
 'ശരിയായ പരിശീലനം,\nസുരക്ഷിതമായ സേവനം.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='എത്ര ജീവനക്കാർ ഉള്ളപ്പോഴാണ് ഫുഡ് സേഫ്റ്റി സൂപ്പർവൈസർ നിർബന്ധമാകുന്നത്? FoSTaC പരിശീലനത്തിന്റെ നിയമങ്ങൾ അറിയൂ.',
 cap_en='How many food handlers require a certified Food Safety Supervisor? Know the FoSTaC training rules for your business.',
 cap_mg='Ethra jeevanakkar ullappozhaanu food safety supervisor nirbandhamaakunnathu? FoSTaC thirinajathinte niyamangal ariyu.')

duo('fst198', 'home_baker', 'B', 'home', '3 കാര്യം:\nവീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നവർ\nഅറിയേണ്ടത്', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് കേക്ക് വിൽക്കുന്നവർക്ക് ലൈസൻസ് വേണോ?'), ('V', 'V', 'സ്നേഹേ, ടേൺഓവർ എത്ര വരെയായാൽ രജിസ്ട്രേഷൻ മതി?'), ('A', 'A', 'ഒന്നര കോടി വരെ ടേൺഓവർ ഉള്ളവർക്ക് അടിസ്ഥാന രജിസ്ട്രേഷൻ എടുത്താൽ മതി.'), ('V', 'wide', 'പാക്കറ്റിൽ പതിനാല് അക്ക നമ്പർ നിർബന്ധമായും പ്രിന്റ് ചെയ്യണം.')],
 'നിയമപരമായ തുടക്കം,\nബിസിനസിന് സുരക്ഷിതത്വം.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='വീട്ടിൽ നിന്ന് ഭക്ഷ്യ ഉൽപ്പന്നങ്ങൾ ഉണ്ടാക്കി വിൽക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? രജിസ്ട്രേഷനും ലേബലിംഗും.',
 cap_en='Three key things home bakers must know about registration and labeling. Start your food business legally.',
 cap_mg='Veettil ninnu bhakshya ulppannangal undakki vilkkunnavar arinjirikkenda moonnu pradhaana kaaryangal enthennokskeyaanu? Registration and labeling.')

duo('fsd199', 'cloud_kitchen', 'B', 'classroom', 'ഹൈജീൻ റേറ്റിംഗ്:\nസ്മൈലി ബോർഡ് എങ്ങനെ\nലഭിക്കും?', [('A', 'wide', 'ആദർശേ, ഭക്ഷ്യ സ്ഥാപനങ്ങളിലെ സ്മൈലി റേറ്റിംഗ് എങ്ങനെയാണ് കിട്ടുന്നത്?'), ('V', 'V', 'നിമ്മീ, ഇതിന് പ്രത്യേക പരിശോധന ഉണ്ടോ?'), ('A', 'A', 'അംഗീകൃത ഓഡിറ്റ് ഏജൻസി പരിശോധന നടത്തിയാണ് ഈ റേറ്റിംഗ് തരുന്നത്.'), ('V', 'wide', 'രണ്ട് വർഷമാണ് ഈ ഹൈജീൻ റേറ്റിംഗിന്റെ കാലാവധി.')],
 'ശുചിത്വം മുഖമുദ്രയാക്കൂ,\nറേറ്റിംഗ് ഉയർത്തൂ.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഹൈജീൻ റേറ്റിംഗ് എങ്ങനെയാണ് ഭക്ഷണശാലകൾക്ക് ലഭിക്കുന്നത്? ഓഡിറ്റിംഗും സ്മൈലി റേറ്റിംഗിന്റെ കാലാവധിയും അറിയൂ.',
 cap_en='How do food businesses get Hygiene Rating smileys? Know about the recognized audit agency and validity.',
 cap_mg='Hygiene rating eanganeyaanu bhakshanaßalakalkku labhikkunnathu? Auditingum smiley ratinginte kaalavadhiyum ariyu.')

duo('fsd200', 'home_baker', 'B', 'beach', 'തെരുവ് കച്ചവടക്കാർ:\nലൈസൻസ് വേണോ അതോ\nഡീംഡ് രജിസ്ട്രേഷനോ?', [('A', 'wide', 'നിഖിലേ, തെരുവ് കച്ചവടക്കാർ വീണ്ടും FSSAI എടുക്കണമോ?'), ('V', 'V', 'ദിവ്യേ, തെരുവ് കച്ചവട നിയമപ്രകാരം രജിസ്റ്റർ ചെയ്തവർക്ക് വേറെ എടുക്കണോ?'), ('A', 'A', 'ഇല്ല, അവർക്ക് പ്രത്യേക FSSAI രജിസ്ട്രേഷൻ ആവശ്യമില്ല.'), ('V', 'wide', 'എങ്കിലും ശുചിത്വ നിയമങ്ങൾ കൃത്യമായി പാലിക്കണം.')],
 'വ്യാപാരം എന്തുമാകട്ടെ,\nശുചിത്വം പ്രധാനം.', topics.CTAS['fssai'][0], theme='new',
 cap_ml='തെരുവ് കച്ചവടക്കാർക്ക് പുതിയ FSSAI രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ? സ്ട്രീറ്റ് വെൻഡേഴ്സ് ആക്ട് പ്രകാരമുള്ള ഡീംഡ് രജിസ്ട്രേഷനെക്കുറിച്ച് അറിയൂ.',
 cap_en='Do street vendors need a separate FSSAI registration? Know how the Street Vendors Act applies to food safety compliance.',
 cap_mg='Theruvu kachavadakkarkku puthiya FSSAI registration aavasyamundo? Street vendors act prakaramulla deemed registrationnekkurichu ariyu.')

desk('fsk003', 'packaged_food', 'A', 'പാക്കറ്റ് തിരിച്ചയച്ചു.\nFSSAI ഇല്ലേ?', [('W', 'wide', 'പാക്കറ്റ് തിരിച്ചയച്ചു. FSSAI നമ്പർ ഇല്ലേ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ രേഷ്മ പാക്കറ്റിൽ 14 അക്ക നമ്പർ നൽകണം.'), ('W', 'close', 'ഇത് നിർബന്ധമാണോ?'), ('K', 'panel:docs', 'പാക്ക് ചെയ്ത ഭക്ഷണത്തിൽ 14 അക്ക നമ്പർ പ്രിന്റ് ചെയ്യണം.'), ('K', 'panel:notice', 'നമ്പർ ഇല്ലാതെ വിറ്റാൽ പിഴയും ശിക്ഷയും വരാം.'), ('W', 'think:search', 'മറ്റ് എന്തൊക്കെ വിവരങ്ങൾ വേണം?'), ('K', 'panel:tick', 'ബ്രാൻഡ് ഉടമയുടെ പേരും അഡ്രസും ലേബലിൽ വേണം.'), ('K', 'panel:shop', 'അലർജി വിവരങ്ങളും തീയതിയും കൃത്യമായി നൽകണം.'), ('W', 'gag:shake', 'പാക്കിംഗ് മാറ്റങ്ങൾ വീണ്ടും ചെയ്യേണ്ടി വരുമല്ലോ.'), ('K', 'react:laugh', 'ചട്ടങ്ങൾ കൃത്യമായി പാലിച്ചാൽ വിപണിയിൽ വിൽക്കാം.'), ('W', 'close', 'ഇനി ലേബൽ ശരിയാക്കി അയക്കാം.')],
 'പാക്കറ്റുകളിൽ\nനമ്പർ വേണം', topics.CTAS['fssai'][1], example='രേഷ്മ', theme='faq', opener='rejected',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണങ്ങളിൽ 14 അക്ക FSSAI നമ്പർ നിർബന്ധമായും പ്രിന്റ് ചെയ്യണം. ലേബലിംഗ് നിയമങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ പാക്കിംഗിൽ ഈ വിവരങ്ങൾ ഉണ്ടോ?',
 cap_en='Pre-packaged food must display the 14-digit FSSAI number and label details clearly.',
 cap_mg='Food packaging and labeling regulations guide.')

