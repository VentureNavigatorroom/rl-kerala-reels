# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd090', 'home_baker', 'A', 'home', 'വീട്ടിലെ കേക്കിന് FSSAI വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ടേൺഓവർ ഒന്നര കോടിയിൽ താഴെയാണോ?'), ('A', 'A', 'എങ്കിൽ ബേസിക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് എടുക്കുക.')],
 'വലിയ കടയാകാൻ\nതുടക്കം സുരക്ഷിതം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട FSSAI നിയമങ്ങൾ. ഒന്നര കോടി വരെ ടേൺഓവർ ഉള്ളവർക്ക് ബേസിക് രജിസ്ട്രേഷൻ മതിയാകും. നിങ്ങളുടെ ബിസിനസിൽ FSSAI നമ്പർ എടുത്തിട്ടുണ്ടോ?',
 cap_en='FSSAI rules for home bakers with turnover up to one and a half crore. Basic registration is enough. Do you have FSSAI for your home business?',
 cap_mg='Veettil cake undakki vilkkunnavar arinjirikkanam FSSAI niyamangal. Onnara kodi vare turnover ullavarkku basic registration mathiyakum.')

duo('fsd091', 'spice_exporter', 'B', 'rooftop', 'സുഗന്ധവ്യഞ്ജനങ്ങൾ കയറ്റുമതി ചെയ്യുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, കയറ്റുമതിക്ക് ഏത് ലൈസൻസ് വേണം?'), ('V', 'V', 'ആര്യേ, ടേൺഓവർ നോക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ഇംപോർട്ടർമാർക്ക് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('V', 'wide', 'FoSCoS പോർട്ടലിൽ കാറ്റഗറി നോക്കൂ.')],
 'കയറ്റുമതിക്ക് വേണം\nസെൻട്രൽ ലൈസൻസ്', topics.CTAS['fssai'][1], theme='new',
 cap_ml='കയറ്റുമതി ബിസിനസ് ചെയ്യുന്നവർക്ക് എന്ത് FSSAI ലൈസൻസ് വേണം? ഇംപോർട്ടറുടെ ടേൺഓവർ എന്തുതന്നെയായാലും സെൻട്രൽ ലൈസൻസ് നിർബന്ധമാണ്. കയറ്റുമതി ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What FSSAI license is needed for export? Importers always need a central license. Send this to a friend who exports.',
 cap_mg='Kayatumathi business cheyyunnavarkku entu FSSAI license venam? Importer-ude turnover entu thanne ayalum central license nirbandamanu. Send this to your friend.')

duo('fsd092', 'cafe_owner', 'B', 'library', 'കഫേയിൽ FSSAI ഡിസ്പ്ലേ ചെയ്യണോ?', [('A', 'wide', 'അനൂപേ, കഫേ തുറന്നു, ബോർഡ് വെച്ചോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, നമ്പർ എവിടെ കാണിക്കണം?'), ('A', 'A', 'എല്ലാ യൂണിറ്റിലും നമ്പർ കാണിക്കണം.'), ('V', 'wide', 'പ്രമുഖ സ്ഥലത്ത് ഡിസ്പ്ലേ വേണം.')],
 'നമ്പർ കാണിക്കുക\nഉപഭോക്താക്കൾക്കായി', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='കഫേയിലോ കടയിലോ FSSAI നമ്പർ എങ്ങനെ ഡിസ്പ്ലേ ചെയ്യണം? ഉപഭോക്താക്കൾക്ക് കാണുന്ന രീതിയിൽ ലൈസൻസ് നമ്പർ വെക്കണം. നിങ്ങളുടെ കടയിൽ ബോർഡ് വെച്ചിട്ടുണ്ടോ?',
 cap_en='How to display FSSAI number in a cafe? Keep it visible for customers. Do you have the board in your shop?',
 cap_mg='Café-yilum kadayilum FSSAI number engane display cheyyanam? Upabhoktakkalukku kaanunna reethiyil license number vekkanam.')

duo('fsd093', 'packaged_food', 'A', 'metro', 'പാക്കറ്റ് ഫുഡിൽ നമ്പർ ഇല്ലേ?', [('A', 'wide', 'കിരണേ, സൂപ്പർമാർക്കറ്റിൽ പാക്കറ്റ് വെച്ചു.'), ('V', 'V', 'അഞ്ജലീ, നമ്പർ ഇല്ലെങ്കിൽ പ്രശ്നമുണ്ടോ?'), ('A', 'A', 'പതിനാലക്ക നമ്പർ ലേബലിൽ വേണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വലിയ പിഴ വരാം.')],
 'പാക്കറ്റ് ഫുഡിൽ\nവേണം നമ്പർ', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ FSSAI നമ്പർ നിർബന്ധമാണ്. പതിനാലക്ക നമ്പർ ലേബലിൽ കൃത്യമായി നൽകിയിരിക്കണം. പാക്കറ്റ് ഫുഡ് വിൽക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='FSSAI number is mandatory on packaged food. The 14-digit number must be on the label. Send this to a friend who sells packaged food.',
 cap_mg='Packaged food vilkkumbol FSSAI number nirbandamanu. Pathinalakka number label-il krithyamayi nalkiyirikkanam. Send this to your friend.')

duo('fsd094', 'home_baker', 'A', 'hospital', 'FSSAI ലൈസൻസ് പുതുക്കേണ്ടി വരുമോ?', [('A', 'wide', 'ജോസഫേ, പുതിയ നിയമപ്രകാരം മാറ്റങ്ങൾ വന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇനി പുതുക്കൽ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഏപ്രിൽ ഒന്നിന് ശേഷമുള്ളവയ്ക്ക് ആജീവനാന്തം.'), ('V', 'wide', 'പോർട്ടലിൽ സ്റ്റാറ്റസ് പരിശോധിക്കൂ.')],
 'പുതിയ നിയമങ്ങൾ\nശ്രദ്ധയോടെ അറിയുക', topics.CTAS['fssai'][0], theme='new',
 cap_ml='FSSAI ലൈസൻസ് പുതുക്കുന്നതിൽ വന്ന പുതിയ മാറ്റങ്ങൾ എന്തൊക്കെയാണ്? പുതിയ ലൈസൻസുകൾക്ക് ആജീവനാന്ത സാധുതയുണ്ട്. നിങ്ങളുടെ ലൈസൻസ് കാലാവധി പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='What are the new changes in FSSAI license renewal? New licenses have perpetual validity. Have you checked your license expiry?',
 cap_mg='FSSAI license puthukkunnathil vanna puthiya maatangal entokkeyanu? Puthiya licenses-ukku aajeevanantha sadhuthayundu.')

toon('fsy20', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ\nലേബലിൽ എങ്ങനെ കാണിക്കും?', [('A', 'അമ്മൂമ്മേ, കേക്കിൽ അണ്ടിപ്പരിപ്പ് ചേർത്താൽ ലേബലിൽ പ്രത്യേകമായി കാണിക്കണോ?'), ('B', 'അതെ സുമാ, അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ ലേബലിൽ പ്രത്യേകം വ്യക്തമാക്കണം.'), ('A', 'പച്ച അല്ലെങ്കിൽ ബ്രൗൺ അടയാളവും ലേബലിൽ വയ്ക്കണോ?'), ('B', 'അതെ, വെജ് ആണെങ്കിൽ പച്ച അടയാളവും നോൺ-വെജ് ആണെങ്കിൽ ബ്രൗൺ അടയാളവും മുൻവശത്ത് നൽകണം.')],
 {'title': 'ലേബലിംഗ് നിയമങ്ങൾ', 'rows': [('അലർജി വിവരങ്ങൾ', 'പ്രത്യേകം കാണിക്കണം'), ('ചിഹ്നങ്ങൾ', 'വെജ് പച്ച / നോൺ-വെജ് ബ്രൗൺ'), ('മറ്റു വിവരങ്ങൾ', 'തീയതിയും ബാച്ച് നമ്പറും')], 'total': ('ശ്രദ്ധിക്കുക', 'പാക്ക് ചെയ്ത ഭക്ഷണത്തിന് നിർബന്ധം')},
 ['അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ ലേബലിൽ പ്രത്യേകം എടുത്തു കാണിക്കണം.', 'ഭക്ഷണ പാക്കറ്റിന്റെ മുൻവശത്ത് വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് സൂചന വ്യക്തമായി പ്രിന്റ് ചെയ്യണം.'],
 'കൃത്യമായ ലേബലിംഗ് ഉപഭോക്താക്കളുടെ സുരക്ഷ ഉറപ്പാക്കുന്നു.\nനിയമപ്രകാരമുള്ള വിവരങ്ങൾ പാക്കറ്റിൽ രേഖപ്പെടുത്താൻ ഓർക്കുക.', topics.CTAS['fssai'][1], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=20, next='സ്ഥാപനത്തിൽ എത്ര ജീവനക്കാരുണ്ടെങ്കിൽ ഫുഡ് സേഫ്റ്റി സൂപ്പർവൈസർ വേണം?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 20: പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങളുടെ ലേബലിൽ അലർജി വിവരങ്ങളും വെജ് നോൺ-വെജ് അടയാളങ്ങളും വ്യക്തമായി നൽകണം. ഉപഭോക്താക്കളുടെ സുരക്ഷയ്ക്കും നിയമപരമായ അനുസരണത്തിനും ഇത് അത്യാവശ്യമാണ്.\n\nനിങ്ങളുടെ ഫുഡ് ബിസിനസ് ലേബൽ ശരിയായ രീതിയിലാണോ?\n\nതുടർന്നുള്ള എപ്പിസോഡുകൾ കാണാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Suma's Home Bakery, episode 20: Pre-packaged food items must clearly state allergen details and display the green veg or brown non-veg symbol on the front panel. Proper labelling ensures food safety compliance.\n\nAre your food product labels compliant with FSSAI rules?\n\nFollow us for more updates!",
 cap_mg="Suma's Home Bakery, episode 20: Pack cheytha food items-il allergens prathyekam kanikkanam. Veg allekil non-veg symbol front panel-il veykkanam. Regulatory rules strictly follow cheyyanam.\n\nNingalude label correct aano?\n\nFollow for next episode!")

desk('fsk002', 'home_baker', 'A', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിറ്റാൽ\nലൈസൻസ് വേണോ?', [('W', 'wide', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിറ്റാൽ ലൈസൻസ് നിർബന്ധമാണോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ഒന്നര കോടി വരെ ടേൺഓവർ ഉണ്ടെങ്കിൽ രജിസ്ട്രേഷൻ വേണം.'), ('W', 'close', 'അതറിയാതെ ഓൺലൈൻ വഴി ഡെലിവറി കൊടുത്താലോ?'), ('K', 'panel:docs', 'അനൂപ് ഫുഡ് സേഫ്റ്റി പോർട്ടലിൽ കൃത്യമായി രജിസ്ട്രേഷൻ എടുത്തു.'), ('K', 'panel:tick', 'പതിനാലക്ക രജിസ്ട്രേഷൻ നമ്പർ പാക്ക് ചെയ്ത കേക്കിന്മേൽ പതിച്ചു.'), ('W', 'think:notice', 'പുതിയ നിയമപ്രകാരം പോർട്ടലിൽ എന്തെങ്കിലും ചെയ്യണോ?'), ('K', 'panel:phone', 'ഫോസ്കോസ് പോർട്ടലിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ വഴി മാറാം.'), ('K', 'panel:certificate', 'രജിസ്ട്രേഷൻ നമ്പർ മാറില്ല, അടച്ച നിരക്ക് തനിയെ ക്രമീകരിക്കും.'), ('W', 'gag:papers', 'ഇത്രയും ലളിതമായ കാര്യങ്ങൾ ഞാൻ അറിയാതെ പോയല്ലോ!'), ('K', 'react:laugh', 'നിയമം കൃത്യമായി പാലിച്ചാൽ പേടികൂടാതെ ബിസിനസ് ചെയ്യാം.'), ('W', 'close', 'ഇനി ഇതെല്ലാം ശരിയായി ചെയ്തു മുന്നോട്ട് പോകാം.')],
 'നിയമം പാലിക്കൂ\nധൈര്യമായി വളരൂ', topics.CTAS['fssai'][1], example='അനൂപ്', theme='faq', opener='bakery',
 cap_ml='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട FSSAI നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are the FSSAI rules home bakers should know for their business?',
 cap_mg='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നവർ FSSAI രജിസ്ട്രേഷൻ എടുക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ?')

