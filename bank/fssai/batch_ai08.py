# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd053', 'cafe_owner', 'A', 'office', 'കിണറുവെള്ളത്തിൽ\nജൂസ് ഉണ്ടാക്കിയാൽ\nപ്രശ്നമാകുമോ?', [('A', 'wide', 'രാഹുലേ, കിണറുവെള്ളത്തിലാണ് കഫേയിലെ ലൈം ജ്യൂസ് ഉണ്ടാക്കുന്നത്.'), ('V', 'V', 'നേഹ, വെള്ളത്തിന് വല്ല പരിശോധന സർട്ടിഫിക്കറ്റും വേണമെന്നുണ്ടോ?'), ('A', 'A', 'ചേരുവയാക്കുന്ന വെള്ളം വർഷത്തിൽ ഒരിക്കലെങ്കിലും IS 10500 അനുസരിച്ച് ടെസ്റ്റ് ചെയ്യണം.'), ('V', 'wide', 'വാട്ടർ ടെസ്റ്റ് റിപ്പോർട്ട് കയ്യിൽ വെയ്ക്കണം.')],
 'വെള്ളത്തിന്റെ പരിശോധന\nമറക്കാതിരിക്കുക', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഭക്ഷണത്തിൽ ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളത്തിന് വാർഷിക ടെസ്റ്റിങ് റിപ്പോർട്ട് ആവശ്യമാണ്. മുനിസിപ്പൽ സപ്ലൈ വെള്ളമാണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ മതിയാകും. ഇത് സംബന്ധിച്ച സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Water used as an ingredient in food preparation must be tested annually as per IS 10500 standards. Keep your test reports updated for safety compliance. What doubts do you have about food safety?',
 cap_mg='Bhakshanathil cheruvayaayi upayogikkunna vellathinu vaarshika testing report aavashyamaan. Municipal supply vellamaanenkil bill sookshichaal mathiyaakum. Ithu sambandhicha samshayangalppayi comment cheyyu.')

duo('fsd055', 'packaged_food', 'A', 'home', 'പാക്കറ്റിൽ പേര്\nമാത്രം അച്ചടിച്ചാൽ\nമതിയോ?', [('A', 'wide', 'അരുണേ, പാക്കറ്റിൽ ബ്രാൻഡ് പേരും ഫോൺ നമ്പറും മാത്രം കൊടുത്തു.'), ('V', 'V', 'സ്നേഹേ, ചേരുവകളും അലർജൻ വിവരങ്ങളും എവിടെ കൊടുക്കും?'), ('A', 'A', 'ബ്രാൻഡ് ഉടമയുടെ വിവരവും അലർജൻ മുന്നറിയിപ്പും ലേബലിൽ നിർബന്ധമാണ്.'), ('V', 'wide', 'ലേബൽ വിവരങ്ങൾ പൂർണ്ണമായി നൽകുക.')],
 'പ്രൊഡക്റ്റ് ഉണ്ടാക്കുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങളുടെ ലേബലിൽ ബ്രാൻഡ് വിവരങ്ങളും ചേരുവകളും അലർജൻ മുന്നറിയിപ്പും വ്യക്തമായി ഉൾപ്പെടുത്തണം. ശരിയായ ലേബലിങ് ഇല്ലാതെ വിൽപന നടത്തരുത്. ഫുഡ് പ്രൊഡക്റ്റ് ഉണ്ടാക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Pre-packaged foods must display full ingredient lists, brand owner details, and allergen declarations on the label. Avoid label misbranding issues before launching your products. Send this to a friend starting a food business.',
 cap_mg='Pack cheytha bhakshya saadhanangalude labellil brand vivarangalum cheruvakalum allergen munnariyippum vyakthamaayi ulppetuthanam. Shariyaaya labelling illaathe vilppana nadatharuthu. Food product undaakkunna koottukaaranu ithu ayachukotukkoo.')

duo('fsd056', 'spice_exporter', 'B', 'metro', 'കടയിൽ സ്റ്റോക്ക്\nരജിസ്റ്റർ വെക്കാൻ\nമറന്നോ?', [('A', 'wide', 'കിരണേ, ഗ്രോസറി ഷോപ്പിൽ FIFO സ്റ്റോക്ക് രജിസ്റ്റർ വെച്ചില്ലെന്ന് ഇൻസ്പെക്ടർ.'), ('V', 'V', 'അഞ്ജലീ, റീട്ടെയിൻ ചെയ്യുന്നവർക്കും ഈ നിയമം ബാധകമാണോ?'), ('A', 'A', 'FIFO അല്ലെങ്കിൽ FEFO റെക്കോർഡുകൾ നിർമ്മാതാക്കൾക്ക് മാത്രമേ നിർബന്ധമുള്ളൂ.'), ('V', 'wide', 'കട ഉടമകൾക്ക് ഇതിൽ ഒഴിവാക്കലുണ്ട്.')],
 'നിയമങ്ങൾ കൃത്യമായി\nമനസ്സിലാക്കൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഭക്ഷ്യ നിർമ്മാതാക്കൾക്ക് മാത്രമാണ് FIFO അല്ലെങ്കിൽ FEFO സ്റ്റോക്ക് റെക്കോർഡുകൾ നിർബന്ധമാക്കിയിട്ടുള്ളത്. റീട്ടെയ്\u200cലർമാർക്ക് ഈ നിബന്ധനയിൽ ഇളവുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Maintenance of FIFO or FEFO stock records is mandatory only for food manufacturing units. Retailers and traders are exempted from this specific requirement. Do you have questions about business compliance?',
 cap_mg='Bhakshya nirmaathaakkalkku maathramaanu FIFO allenkil FEFO stock recordukal nirbandhamaakkiyittullathu. Retailermaarkku ee nibandhanayil ilavundu. Ningalude samshayangal ariyaan comment cheyyu.')

duo('fsd057', 'cafe_owner', 'A', 'gym', 'ഫ്രണ്ട് ബോർഡിൽ\nഈ 14 ഡിജിറ്റ്\nഎഴുതിയില്ലെങ്കിൽ?', [('A', 'wide', 'ജസ്റ്റിനേ, കൗണ്ടറിന്റെ മുന്നിൽ FSSAI നമ്പർ ഒട്ടിച്ചിട്ടില്ല.'), ('V', 'V', 'റിയാ, ഇത് കടയുടെ ഉള്ളിൽ വെച്ചാൽ പോരേ?'), ('A', 'A', 'സ്ഥാപനത്തിൽ കാണാവുന്ന സ്ഥലത്ത് രജിസ്ട്രേഷൻ നമ്പർ പ്രദർശിപ്പിക്കണം.'), ('V', 'wide', 'നോട്ടീസ് വരാതെ നോക്കുക.')],
 'നമ്പർ മുന്നിൽ\nപ്രദർശിപ്പിക്കൂ', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യ സ്ഥാപനങ്ങളുടെ മുന്നിലോ കാണാവുന്ന പ്രധാന സ്ഥലത്തോ 14 ഡിജിറ്റ് FSSAI നമ്പർ വ്യക്തമായി പ്രദർശിപ്പിക്കേണ്ടതാണ്. നിയമപരമായ ബാധ്യതകൾ ഒഴിവാക്കാൻ ഇത് കൃത്യമായി പാലിക്കുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Displaying your 14-digit FSSAI registration or licence number at a prominent place in the premises is mandatory for all food businesses. Ensure your shop meets all display guidelines. Do you need help checking your compliance?',
 cap_mg='Bhakshya sthaapanangalude munnilo kaanaavunna pradhaana sthalatho 14 digit FSSAI number vyakthamaayi pradharsippikkendathaannu. Niyamaparamaaya baadhyathakal ozhivaakkaan ithu krithyamaayi paalikkuka. Samshayangalkku comment cheyyu.')

duo('fst058', 'cloud_kitchen', 'A', 'beach', '3 കാര്യം:\nFSSAI മാറിയ\nകാര്യങ്ങൾ അറിയാം', [('A', 'wide', 'നിഖിലേ, ടേൺഓവർ ഒന്നര കോടി വരെ ബേസിക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'V', 'ദിവ്യേ, പുതിയതായി എടുക്കുന്നവയ്ക്ക് പെർപെക്ച്വൽ വാലിഡിറ്റിയുണ്ട്.'), ('A', 'A', 'പുതിയ പ്രൊഡക്റ്റ് ചേർക്കുമ്പോൾ FoSCoS വഴി മോഡിഫിക്കേഷൻ ചെയ്യണം.'), ('V', 'wide', 'നിബന്ധനകൾ ശരിയായി പാലിക്കുക.')],
 'പുതിയ നിയമങ്ങൾ\nകൃത്യമായി അറിയാം', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഭക്ഷ്യ സുരക്ഷാ നിയമങ്ങളിൽ വന്നിട്ടുള്ള മാറ്റങ്ങൾ കൃത്യമായി മനസ്സിലാക്കി ബിസിനസ്സ് നടത്തുക. FoSCoS പോർട്ടൽ വഴി ആവശ്യമായ തിരുത്തലുകൾ വരുത്താം. ബിസിനസ്സ് സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Stay updated with the latest FSSAI regulations regarding turnover thresholds and FoSCoS modifications to keep your food unit compliant. Keep your product list updated online. Do you have any questions about this process?',
 cap_mg='Bhakshya suraksha niyamangalil vannittulla maattangal krithyamaayi manassilaakki business nadathuka. FoSCoS portal vazhi aavashyamaaya thiruthalukal varuthhaam. Business samshayangalkku comment cheyyu.')

toon('fsy17', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'ലേബലിൽ പച്ചയോ തവിട്ടോ?\nഡേറ്റ് എങ്ങനെ എഴുതും?', [('A', 'അമ്മൂമ്മേ, കേക്കിന്റെ പാക്കറ്റിൽ എന്തൊക്കെ കാര്യങ്ങൾ വ്യക്തമായി എഴുതണം?'), ('B', 'പച്ചയോ തവിട്ടോ ചിഹ്നം, ചേരുവകൾ, നിർമ്മാണ തീയതി, കാലാവധി എന്നിവ നിർബന്ധമാണ്.'), ('A', 'നിർമ്മാണ തീയതി എഴുതിയാൽ കാലാവധി തീയതിയും വേണമെന്നുണ്ടോ?'), ('B', 'ഏഴു ദിവസത്തിൽ കൂടുതൽ കാലാവധിയുള്ള ഭക്ഷണ സാധനങ്ങൾക്ക് അവസാന തീയതിയും ബാച്ച് നമ്പറും വേണം.')],
 {'title': 'പാക്ക് ചെയ്ത ഭക്ഷണത്തിന്റെ ലേബൽ', 'rows': [('ചിഹ്നം', 'വെജ് പച്ച / നോൺ വെജ് തവിട്ട്'), ('ചേരുവകൾ', 'കൂടുതലുള്ളത് ആദ്യ ക്രമത്തിൽ'), ('തീയതികൾ', 'നിർമ്മാണം, കാലാവധി അല്ലെങ്കിൽ യൂസ് ബൈ')], 'total': ('ബ്രാൻഡ് വിവരങ്ങൾ', 'പേര്, വിലാസം, FSSAI നമ്പർ')},
 ['പച്ച അല്ലെങ്കിൽ തവിട്ട് ചിഹ്നവും ചേരുവകളും ലേബലിൽ വേണം.', 'ഏഴു ദിവസത്തിൽ കൂടുതൽ കാലാവധിയുള്ളവയ്ക്ക് നിർമ്മാണ തീയതിയും ബാച്ച് നമ്പറും വേണം.'],
 'ലേബൽ വിവരങ്ങൾ ശരിയായി കൊടുത്താൽ\nഉപഭോക്താക്കൾക്ക് വിശ്വാസം കൂടും.', topics.CTAS['fssai'][0], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=17, next='അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ എങ്ങനെ ലേബലിൽ കാണിക്കും?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 17: പാക്ക് ചെയ്ത കേക്കുകളും ഭക്ഷണ സാധനങ്ങളും വിൽക്കുമ്പോൾ ലേബലിൽ വ്യക്തമായ വിവരങ്ങൾ ഉണ്ടായിരിക്കണം. പച്ച അല്ലെങ്കിൽ തവിട്ട് ചിഹ്നം, ചേരുവകൾ, ബാച്ച് നമ്പർ, തീയതികൾ എന്നിവ കൃത്യമായി കാണിക്കണം. നിയമപരമായ വിവരങ്ങൾ ലേബലിൽ ഉണ്ടെന്ന് എങ്ങനെ ഉറപ്പാക്കാം?\n\nനിങ്ങളുടെ ഹോം ബേക്കറി ഉൽപ്പന്നങ്ങളുടെ ലേബൽ ശരിയാണോ?\n\nഅടുത്ത എപ്പിസോഡ് കാണാൻ ഇപ്പോൾ തന്നെ ഫോളോ ചെയ്യൂ!',
 cap_en="Suma's Home Bakery, Episode 17: Packaged food items must have clear labels specifying the green or brown symbol, ingredients, batch number, and expiry dates. Are your product labels compliant with food safety standards?\n\nAre your bakery product labels correctly printed?\n\nFollow us now so you do not miss the next episode!",
 cap_mg="Suma's Home Bakery, Episode 17: Packaged food items vilkkumbol label-il veg/non-veg symbol, ingredients, batch number, dates clear aayi undakanam. Niyamaparamaya karyangal label-il undennu engane urappaakam?\n\nNingalude home bakery products-inte label shariyano?\n\nAdutha episode kaanan ippol thanne follow cheyyu!")

