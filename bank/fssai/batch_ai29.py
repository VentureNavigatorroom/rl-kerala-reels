# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd166', 'cloud_kitchen', 'B', 'office', 'രണ്ടാമത്തെ കിച്ചൺ തുടങ്ങിയാൽ\nപഴയ FSSAI മതിയോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ഔട്ട്ലെറ്റ് തുടങ്ങുകയാണ്. പഴയ ലൈസൻസ് നമ്പർ അവിടെയും ഉപയോഗിക്കാമോ?'), ('V', 'V', 'നേഹ, അത് പറ്റില്ല. ഓരോ പ്രിമിസിസിനും പ്രത്യേകം ലൈസൻസോ രജിസ്ട്രേഷനോ വേണം.'), ('A', 'A', 'ഒരേ ബിസിനസ് പേരാണെങ്കിലും ഓരോ സ്ഥലത്തിനും വെവ്വേറെ എടുക്കണമെന്നാണോ?'), ('V', 'wide', 'അതെ. ഒരു ലൊക്കേഷനിൽ ഒരു ലൈസൻസ് മാത്രമേ പാടുള്ളൂ. FoSCoS വഴി അപേക്ഷിക്കാം.')],
 'ഓരോ യൂണിറ്റിനും\nപ്രത്യേകം FSSAI വേണം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ ക്ലൗഡ് കിച്ചൺ വിപുലീകരിക്കുകയാണോ? ഓരോ പുതിയ യൂണിറ്റിനും പ്രത്യേകം FSSAI രജിസ്ട്രേഷൻ അല്ലെങ്കിൽ ലൈസൻസ് എടുക്കേണ്ടത് നിർബന്ധമാണ്. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ വീഡിയോ ചെയ്യാം.',
 cap_en='Are you expanding your cloud kitchen? Each new unit must have its own FSSAI registration or licence. What questions do you have about this? Comment below, and we will make reels for the best questions.',
 cap_mg='Ningalude cloud kitchen expand cheyyukayano? Oro puthiya unitynum prathyekam FSSAI registration allenkil licence edukkendi varum. Iniyum enthenkilum samshayam undo? Comment cheyyu, nalla chodyangalkku njangal reel cheyyam.')

duo('fsd168', 'packaged_food', 'B', 'metro', 'ലേബലിൽ FSSAI നമ്പർ ഇല്ലേ?\n5 ലക്ഷം വരെ പിഴ വരാം', [('A', 'wide', 'കിരണേ, ഈ പാക്കറ്റിൽ 14 അക്ക FSSAI നമ്പർ ഇല്ലല്ലോ. ഇത് വലിയ റിസ്ക് ആണ്.'), ('V', 'V', 'അഞ്ജലീ, ചെറിയ ബിസിനസ് അല്ലേ? നമ്പർ നിർബന്ധമാണോ? സ്റ്റിക്കർ അടിക്കാൻ മറന്നു.'), ('A', 'A', 'വിൽപ്പന നടത്തുമ്പോൾ നമ്പർ നിർബന്ധമാണ്. ഇല്ലെങ്കിൽ 5 ലക്ഷം വരെ പിഴ വരാം.'), ('V', 'wide', 'ജയിൽ ശിക്ഷ വരെ കിട്ടാവുന്ന കാര്യമാണ്. ഉടനെ നമ്പർ വാങ്ങി ലേബലിൽ പ്രിന്റ് ചെയ്യൂ.')],
 'FSSAI നമ്പർ ഇല്ലാതെ\nഭക്ഷണം വിൽക്കുന്നത് കുറ്റമാണ്', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങൾ വിൽക്കുമ്പോൾ 14 അക്ക FSSAI നമ്പർ ലേബലിൽ ഉണ്ടായിരിക്കണം. ഇത് ലംഘിച്ചാൽ വലിയ പിഴയും ശിക്ഷയും ലഭിക്കാം. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Packaged food must display a 14-digit FSSAI number on the label. Selling without it can lead to heavy penalties and imprisonment. Send this to your friend.',
 cap_mg='Pack cheytha bhakshana sadhanangal vilkkumpol 14-digit FSSAI number labelil undayirikkanam. Ithu illenkil valiya pizha varum. Ee video ningalude koottukaaranu ayachu kodukku.')

duo('fsd169', 'cafe_owner', 'A', 'rooftop', '3 കോടി ടേൺഓവർ.\nസ്റ്റേറ്റ് ലൈസൻസ് മതിയോ?', [('A', 'wide', 'ശ്യാമേ, കഫേയുടെ ടേൺഓവർ 3 കോടി കടന്നു. പഴയ രജിസ്ട്രേഷൻ മതിയോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല. 1.5 കോടി മുതൽ 50 കോടി വരെ ടേൺഓവർ ഉണ്ടെങ്കിൽ സ്റ്റേറ്റ് ലൈസൻസ് വേണം.'), ('A', 'A', 'അപ്പോൾ ഞാൻ വീണ്ടും പുതിയ ലൈസൻസിന് അപേക്ഷിക്കണോ? നമ്പർ മാറുമോ?'), ('V', 'wide', 'നമ്പർ മാറില്ല. FoSCoS പോർട്ടലിൽ സെൽഫ് ഡിക്ലറേഷൻ നൽകി കാറ്റഗറി മാറ്റാം.')],
 'ടേൺഓവർ മാറുമ്പോൾ\nകാറ്റഗറി മാറ്റാൻ മറക്കരുത്', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ബിസിനസ് വളരുന്നതിനനുസരിച്ച് FSSAI കാറ്റഗറി മാറ്റേണ്ടതുണ്ട്. 1.5 കോടി മുതൽ 50 കോടി വരെ ടേൺഓവർ ഉള്ളവർ സ്റ്റേറ്റ് ലൈസൻസ് ആണ് എടുക്കേണ്ടത്. ഇതിനായി നമ്പർ മാറാതെ തന്നെ കാറ്റഗറി അപ്ഡേറ്റ് ചെയ്യാം.',
 cap_en='As your business grows, you must update your FSSAI category. For turnover between 1.5 crore and 50 crore, a state licence is required. You can upgrade without changing your number.',
 cap_mg='Business valarunnathinu anusarichu FSSAI category maattanam. 1.5 crore muthal 50 crore vare turnover ullavar state licence aanu edukkaendathu. Number maaraathe category update cheyyam.')

duo('fst172', 'packaged_food', 'A', 'classroom', '3 കാര്യം:\nഭക്ഷണ പാക്കറ്റിലെ ലേബൽ', [('A', 'wide', 'ആദർശേ, നമ്മുടെ സ്നാക്സ് പാക്കറ്റിൽ എന്തൊക്കെ വിവരങ്ങൾ നിർബന്ധമായും വേണം?'), ('V', 'V', 'നിമ്മീ, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഒന്ന്, പച്ചയോ തവിട്ടോ നിറത്തിലുള്ള വെജ്/നോൺ-വെജ് ചിഹ്നം.'), ('A', 'A', 'രണ്ടാമത് എന്താണ്? ചേരുവകൾ എഴുതേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ. ഭാരത്തിനനുസരിച്ച് ചേരുവകളും, 14 അക്ക FSSAI നമ്പറും ലേബലിൽ വേണം.')],
 'ശരിയായ ലേബൽ\nനിയമപരമായ സുരക്ഷയാണ്', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='ഭക്ഷണ സാധനങ്ങൾ പാക്ക് ചെയ്ത് വിൽക്കുമ്പോൾ ലേബലിൽ വെജ്/നോൺ-വെജ് ലോഗോ, ചേരുവകൾ, FSSAI നമ്പർ എന്നിവ കൃത്യമായി ഉണ്ടായിരിക്കണം. ഫുഡ് ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When selling packaged food, ensure the label has the veg/non-veg logo, ingredients list, and FSSAI number. Send this to a friend starting a food business.',
 cap_mg='Bhakshana sadhanangal pack cheythu vilkkumpol labelil veg/non-veg logo, ingredients, FSSAI number enniva krithyamayi undayirikkanam. Food business thudangunna koottukaaranu ayachu kodukku.')

