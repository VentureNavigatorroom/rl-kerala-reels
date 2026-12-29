# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd241', 'packaged_food', 'B', 'library', 'പാക്കറ്റ് ഫുഡ് ലേബലിൽ\nFSSAI നമ്പർ നിർബന്ധമാണോ?', [('A', 'wide', 'അനൂപേ, പാക്കറ്റ് ഫുഡ് ലേബലിൽ 14 അക്ക FSSAI നമ്പർ ഇല്ലാതെ വിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ചെറിയ തോതിൽ നടത്തുന്ന ബിസിനസ് അല്ലേ?'), ('A', 'A', 'പെറ്റി രജിസ്ട്രേഷൻ എടുത്തവരും 14 അക്ക നമ്പർ ലേബലിൽ അടിക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വലിയ പിഴയും തടവുശിക്ഷയും വരാം.')],
 'ലേബലിൽ നിർബന്ധമായും\nFSSAI നമ്പർ വേണം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പാക്കറ്റ് ഫുഡ് ബിസിനസ് ചെയ്യുന്നവർ നിർബന്ധമായും 14 അക്ക FSSAI നമ്പർ ലേബലിൽ പ്രിന്റ് ചെയ്യണം. പെറ്റി രജിസ്ട്രേഷൻ ഉള്ളവർക്കും ഇത് ബാധകമാണ്. നിയമങ്ങൾ കൃത്യമായി പാലിച്ചു മാത്രം ബിസിനസ് ചെയ്യുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Packaged food businesses must print the 14-digit FSSAI number on their product labels. This applies to petty registration holders as well. Always follow compliance rules carefully. What questions do you have about this? Comment below, we will make reels for good questions.',
 cap_mg='Packaged food business cheyyunnavar nirthambhandhamaayum 14 akka FSSAI number labellil print cheyyanam. Petty registration ullavarkkum ith baadhakamaane. Niyamangal krithyamaayi paalichu maathram business cheyya. Ningalkk ithil endh samshayamaane? Comment cheyyoo, nalla chodyangalkk njangal reel cheyyum.')

duo('fsd242', 'cloud_kitchen', 'B', 'rooftop', 'രണ്ടാമത്തെ ക്ലൗഡ് കിച്ചണിന്\nപഴയ FSSAI ലൈസൻസ് മതിയോ?', [('A', 'wide', 'ശ്യാമേ, രണ്ടാമത്തെ ക്ലൗഡ് കിച്ചണിന് പഴയ FSSAI ലൈസൻസ് മതിയോ?'), ('V', 'V', 'ആര്യേ, രണ്ടു കിച്ചണും ഒരേ സ്ഥലത്താണോ പ്രവർത്തിക്കുന്നത്?'), ('A', 'A', 'അല്ല വേറെ സ്ഥലത്താണ്, ഓരോ സ്ഥലത്തിനും വേറെ ലൈസൻസ് വേണം.'), ('V', 'wide', 'ഒരു കെട്ടിടത്തിന് ഒരു ലൈസൻസ് എന്നതാണ് നിയമം.')],
 'ഓരോ ബ്രാഞ്ചിനും\nവേറെ ലൈസൻസ് വേണം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഓരോ സ്ഥലത്തെ ഭക്ഷണ വിതരണ കേന്ദ്രത്തിനും പ്രത്യേക FSSAI ലൈസൻസോ രജിസ്ട്രേഷനോ വേണം. ഒരു കെട്ടിടത്തിന് ഒരു ലൈസൻസ് എന്നത തത്വമാണ്. നിങ്ങളുടെ കിച്ചൺ പുതിയ ശാഖ തുടങ്ങുകയാണെങ്കിൽ ഓർക്കുക. എന്തെങ്കിലും സംശയങ്ങൾ ഉണ്ടെങ്കിൽ കമന്റ് ചെയ്യൂ.',
 cap_en='Each kitchen or premise requires a separate FSSAI licence or registration. The rule is one licence per premises. Keep this in mind when expanding your business to new locations. Let us know your doubts in the comments.',
 cap_mg='Ooro sthalathe bhakshana vitharana kendrathinum prathyeka FSSAI licenceno registrationo venam. Oru kettidathinn oru licence ennath thathvamaane. Ningalude kitchen puthiya shaakha thudangukayaanenkil orkkuka. Endhenkilum samshayangal undenkil comment cheyyoo.')

duo('fst245', 'packaged_food', 'A', 'gym', '3 കാര്യം: പാക്കറ്റ് ഫുഡ് ലേബൽ\nവിപണിയിലിറക്കും മുമ്പ്', [('A', 'wide', 'ജസ്റ്റിനേ, പാക്കറ്റ് ഫുഡ് ലേബൽ പ്രിന്റ് ചെയ്യും മുമ്പ് 3 കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'റിയാ, ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'FSSAI നമ്പർ, ചേരുവകൾ, വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് സിംബൽ എന്നിവ വേണം.'), ('V', 'wide', 'ബ്രാൻഡ് ഉടമയുടെ വിലാസവും കാലാവധി തീയതിയും മറക്കരുത്.')],
 'ലേബൽ നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കൂ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്കറ്റ് ഫുഡുകൾ വിപണിയിൽ ഇറക്കുമ്പോൾ ലേബലിൽ 14 അക്ക FSSAI നമ്പർ, വെജ്/നോൺ-വെജ് ലോഗോ, കാലാവധി തീയതി തുടങ്ങിയ വിവരങ്ങൾ കൃത്യമായി ഉണ്ടാകണം. ലേബലിംഗ് നിയമങ്ങൾ പാലിക്കാതിരുന്നാൽ ഉൽപ്പന്നങ്ങൾ വിപണിയിൽ നിന്ന് പിൻവലിക്കേണ്ടി വരും. സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='When launching packaged food, ensure the label has the 14-digit FSSAI number, veg/non-veg logo, expiry date, and details of the brand owner. Non-compliance can lead to product rejections. Drop your questions in the comments.',
 cap_mg='Packaged foodukal vipaniyil irakkumpol labellil 14 akka FSSAI number, veg/non-veg logo, kaalaavadhi theeyathi thudangiya vivarangal krithyamaayi undaakanam. Labelling niyamangal paalikkaathirunnaal ulppannangal vipaniyil ninnu pinvalikkendivarum. Samshayangal thaazhe comment cheyyoo.')

