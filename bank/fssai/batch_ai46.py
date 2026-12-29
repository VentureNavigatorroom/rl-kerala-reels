# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd258', 'packaged_food', 'B', 'office', 'പാക്കറ്റിൽ ഈ 14 അക്കം\nഇല്ലെങ്കിൽ 5 ലക്ഷം\nപിഴ വരുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സ്നാക്സ് പാക്കറ്റിൽ FSSAI നമ്പർ പ്രിന്റ് ചെയ്തിട്ടില്ല.'), ('V', 'V', 'നേഹ, അത് വലിയ തെറ്റാണ്, 5 ലക്ഷം വരെ പിഴ വരാം.'), ('A', 'A', '14 അക്കമുള്ള ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ നമ്പർ വേണം.'), ('V', 'wide', 'ലേബലിൽ ഈ നമ്പർ നിർബന്ധമായും വെക്കണം.')],
 'ലേബലിൽ FSSAI നമ്പർ\nനിർബന്ധമാണ്', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങളിൽ 14 അക്ക FSSAI നമ്പർ പ്രിന്റ് ചെയ്തിരിക്കണം. ഇത് ഇല്ലാതെ വിൽക്കുന്നത് വലിയ പിഴ ശിക്ഷ ലഭിക്കാവുന്ന കുറ്റമാണ്. നിങ്ങളുടെ പാക്കറ്റുകളിൽ ഈ നമ്പർ ഉണ്ടോ?',
 cap_en='The 14-digit FSSAI number must be printed on all packaged food. Selling without it can lead to a penalty of up to 5 lakh. Is the number printed on your food packs?',
 cap_mg='Pack cheytha bhakshana sadhanangalil 14 akka FSSAI number print cheythirikkanam. Ithu illathe vilkkunnath valiya pizha shiksha labhikkaavunna kuttamanu. Ningalude packetukalil ee number undo?')

duo('fsd259', 'cafe_owner', 'A', 'rooftop', 'ലൈസൻസ് ഇനി\nഎല്ലാ കൊല്ലവും\nപുതുക്കേണ്ടതില്ലേ?', [('A', 'wide', 'ശ്യാമേ, കഫേ ലൈസൻസ് പുതുക്കാൻ സമയമായോ എന്ന് നോക്കട്ടെ.'), ('V', 'V', 'ആര്യേ, 2026 ഏപ്രിൽ ഒന്നിന് ശേഷം എടുത്തതാണോ ഇത്?'), ('A', 'A', 'അതെ, പുതിയ നിയമപ്രകാരം ഇതിന് കാലാവധി തീരില്ല.'), ('V', 'wide', 'പക്ഷേ എല്ലാ കൊല്ലവും വാർഷിക അടവ് നടത്തണം.')],
 'പുതിയ ലൈസൻസുകൾക്ക്\nസ്ഥിര കാലാവധി', topics.CTAS['fssai'][1], theme='new',
 cap_ml='2026 ഏപ്രിൽ 1 മുതൽ നൽകുന്ന FSSAI ലൈസൻസുകൾക്ക് കാലാവധി നിശ്ചയിച്ചിട്ടില്ല. ഇത് റദ്ദാക്കുന്നത് വരെ നിലനിൽക്കും. പഴയ ലൈസൻസ് ഉള്ളവർ എക്സ്പയറി ഡേറ്റ് ചെക്ക് ചെയ്യണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='FSSAI licences issued on or after 1 April 2026 have perpetual validity. Older licence holders must check their expiry on FoSCoS. What doubts do you have about this? Comment below and we will make a reel for the best questions.',
 cap_mg='2026 April 1 muthal nalkunna FSSAI licencukalkku kaalavadhi nishchayichittilla. Ithu raddakkunnath vare nilanilkkum. Pazhaya licence ullavar expiry date check cheyyanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('fsd260', 'cloud_kitchen', 'B', 'metro', 'ക്ലൗഡ് കിച്ചണിന്\nലൈസൻസ് വേണോ അതോ\nരജിസ്ട്രേഷൻ മതിയോ?', [('A', 'wide', 'കിരണേ, ക്ലൗഡ് കിച്ചൺ തുടങ്ങാൻ ഏത് FSSAI ആണ് വേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, നിങ്ങളുടെ വർഷത്തെ കച്ചവടം എത്രയാകുമെന്ന് നോക്കണം.'), ('A', 'A', 'ഒന്നര കോടിക്ക് താഴെയാണെങ്കിൽ രജിസ്ട്രേഷൻ മതിയാകും.'), ('V', 'wide', 'അതിന് മുകളിൽ പോയാൽ സ്റ്റേറ്റ് ലൈസൻസ് എടുക്കണം.')],
 'ടേൺഓവർ നോക്കി\nകാറ്റഗറി തീരുമാനിക്കാം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചൺ തുടങ്ങുന്നവർക്കും FSSAI നിർബന്ധമാണ്. നിങ്ങളുടെ വാർഷിക ടേൺഓവർ അനുസരിച്ചാണ് രജിസ്ട്രേഷൻ വേണോ ലൈസൻസ് വേണോ എന്ന് തീരുമാനിക്കുന്നത്. ഈ വിവരം ഒരു കിച്ചൺ തുടങ്ങുന്ന ഫ്രണ്ടിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='FSSAI is mandatory for cloud kitchens. Whether you need a registration or a licence depends on your annual turnover. Send this to a friend starting a kitchen.',
 cap_mg='Cloud kitchen thudangunnavarkkum FSSAI nirbandhamanu. Ningalude varshika turnover anusarichanu registration veno licence veno ennu theerumanikkunnath. Ee vivaram oru kitchen thudangunna friendinu ayachu kodukkoo.')

duo('fsd261', 'spice_exporter', 'B', 'beach', 'മസാലപ്പൊടി കയറ്റുമതിക്ക്\nഏത് ടൈപ്പ് ലൈസൻസ്\nവേണം?', [('A', 'wide', 'നിഖിലേ, ഞാൻ മസാലപ്പൊടി വിദേശത്തേക്ക് അയക്കാൻ പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'ദിവ്യേ, കയറ്റുമതി ചെയ്യുന്നവർക്ക് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('A', 'A', 'ടേൺഓവർ കുറവാണെങ്കിലും സെൻട്രൽ തന്നെ വേണോ?'), ('V', 'wide', 'അതെ, എക്സ്പോർട്ടർ കാറ്റഗറിയിൽ അത് നിർബന്ധമാണ്.')],
 'എക്സ്പോർട്ട് ചെയ്യാൻ\nസെൻട്രൽ ലൈസൻസ്', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഭക്ഷ്യവസ്തുക്കൾ കയറ്റുമതി ചെയ്യുന്നവർക്ക് FSSAI സെൻട്രൽ ലൈസൻസ് നിർബന്ധമാണ്. ടേൺഓവർ എത്ര കുറവാണെങ്കിലും ഈ നിയമം ബാധകമാണ്. ഗൾഫിലേക്ക് ബിസിനസ് പ്ലാൻ ചെയ്യുന്നവർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='A central FSSAI licence is mandatory for exporters of food products, regardless of turnover. Share this with someone planning a business in the Gulf.',
 cap_mg='Bhakshana vasthukkal kayattumathi cheyyunnavarkku FSSAI central licence nirbandhamanu. Turnover ethra kuravanengilum ee niyamam baadhakamanu. Gulf-ilekku business plan cheyyunnavarkku ithu share cheyyoo.')

duo('fsd262', 'packaged_food', 'A', 'library', 'ലേബലിൽ വെജിറ്റേറിയൻ\nചിഹ്നം നിർബന്ധമാണോ?', [('A', 'wide', 'അനൂപേ, പാക്കറ്റിന്റെ മുൻപിൽ വെജ് സിംബൽ വെക്കാതിരുന്നാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് പാക്കറ്റിന്റെ ഫ്രണ്ട് പാനലിൽ തന്നെ വേണം.'), ('A', 'A', 'വെജിറ്റേറിയൻ ആണെങ്കിൽ പച്ചയും അല്ലെങ്കിൽ ബ്രൗണും വേണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ അത് പാക്കിംഗ് നിയമങ്ങളുടെ ലംഘനമാണ്.')],
 'വെജ് നോൺവെജ്\nചിഹ്നം നിർബന്ധം', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഭക്ഷ്യ ഉൽപ്പന്നങ്ങളുടെ പാക്കറ്റിൽ വെജിറ്റേറിയൻ (പച്ച), നോൺ-വെജിറ്റേറിയൻ (ബ്രൗൺ) ചിഹ്നങ്ങൾ മുൻവശത്ത് തന്നെ ഉണ്ടാകണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ? FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Vegetarian (green) and non-vegetarian (brown) symbols must be displayed on the front panel of food packs. Want to know more? Comment FOOD.',
 cap_mg='Bhakshana ulppannangalude packetil vegetarian (pacha), non-vegetarian (brown) chihnangal munvashathu thanne undakanam. Ithinekkurichu kooduthal ariyano? FOOD ennu comment cheyyoo.')
