# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd062', 'home_baker', 'B', 'home', 'കേക്ക് ബോക്സിൽ നമ്പർ ഇല്ലെങ്കിൽ പിഴ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി കൊടുക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, പാക്കറ്റിൽ നമ്പർ വെക്കണോ?'), ('A', 'A', 'രജിസ്ട്രേഷൻ നമ്പർ പതിനാല് അക്കമാണ്.'), ('V', 'wide', 'അത് പാക്കറ്റിൽ കൃത്യം കാണിക്കണം.')],
 'പെട്ടിയിൽ നമ്പർ വേണം\nപിഴ ഒഴിവാക്കാം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർ പാക്കറ്റിൽ നമ്പർ വെക്കണം. അല്ലെങ്കിൽ പിഴ വരാം.',
 cap_en='Home bakers must print their registration number on packages to avoid heavy penalties.',
 cap_mg='Veettil cake undakki vilkkunnavar packatil number vekkanam. Allenkil pizha varam.')

duo('fsd063', 'cloud_kitchen', 'B', 'office', 'രണ്ട് കിച്ചൺ. ലൈസൻസ് ഒന്നു മതിയോ?', [('A', 'wide', 'രാഹുലേ, വേറെ സ്ഥലത്ത് പുതിയ കിച്ചൺ തുടങ്ങി.'), ('V', 'V', 'നേഹ, പഴത്തെ ലൈസൻസ് വെച്ച് നടത്താമോ?'), ('A', 'A', 'ഓരോ യൂണിറ്റിനും പ്രത്യേകം വേണം.'), ('V', 'wide', 'സ്ഥലം മാറിയാൽ ലൈസൻസ് വേറെയാണ്.')],
 'ഒരു സ്ഥലം ഒരു ലൈസൻസ്\nമാറി നടക്കില്ല', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഓരോ പുതിയ കിച്ചണും പ്രത്യേകം ലൈസൻസ് എടുക്കണം. ഒരു ലൈസൻസ് എല്ലാത്തിനും പോരാ.',
 cap_en='Each kitchen unit needs its own separate license. One license cannot cover multiple places.',
 cap_mg='Oru puthiya kitchenum prathyekam license edukkanam. Oru license ellathinum pora.')

duo('fsd064', 'spice_exporter', 'B', 'metro', 'ഏത് FSSAI ലൈസൻസ് വേണം?', [('A', 'wide', 'കിരണേ, സുഗന്ധവ്യഞ്ജനങ്ങൾ പുറത്തേക്ക് അയക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ടേൺഓവർ നോക്കിയാണോ ലൈസൻസ്?'), ('A', 'A', 'കയറ്റുമതിക്ക് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('V', 'wide', 'വ്യാപാരികൾ ഇത് നോക്കണം.')],
 'കയറ്റുമതിക്ക് സെൻട്രൽ ലൈസൻസ്\nതുടക്കത്തിലേ അറിയുക', topics.CTAS['fssai'][0], theme='new',
 cap_ml='കയറ്റുമതി ചെയ്യുന്ന എല്ലാ ബിസിനസുകളും സെൻട്രൽ ലൈസൻസ് എടുക്കണം.',
 cap_en='All export businesses must take a central license regardless of their annual turnover.',
 cap_mg='Kayatumathi cheyyunna ella businessukalum central license edukkanam.')

duo('fst066', 'cafe_owner', 'B', 'classroom', '3 കാര്യം: കഫേ നടത്താൻ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ആദർശേ, കഫേയിൽ ഡിസ്പ്ലേ ബോർഡ് വെച്ചിട്ടുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, എല്ലാ കസ്റ്റമേഴ്സും ഇത് കാണണം.'), ('A', 'A', 'നമ്പർ കൃത്യമായി പ്രദർശിപ്പിക്കണം.'), ('V', 'wide', 'പരിശോധനയിൽ ഇത് നോക്കും.')],
 'ബോർഡ് മുന്നിൽ വെക്കുക\nഎല്ലാവരും കാണട്ടെ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='കഫേയിലും കടകളിലും FSSAI നമ്പർ കസ്റ്റമേഴ്സ് കാണുന്ന രീതിയിൽ വെക്കണം.',
 cap_en='Cafes and shops must display their FSSAI registration number prominently.',
 cap_mg='Cafeyilum kadakalilum FSSAI number customers kaanunna reethiyil vekkanam.')

duo('fsd067', 'home_baker', 'B', 'library', 'വെള്ളം പരിശോധിക്കണം എന്ന് കേട്ടു', [('A', 'wide', 'അനൂപേ, ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, മുൻസിപ്പാലിറ്റി വെള്ളത്തിന് ബില്ല് മതിയോ?'), ('A', 'A', 'ബില്ല് ഉണ്ടെങ്കിൽ വേറെ ടെസ്റ്റ് വേണ്ട.'), ('V', 'wide', 'സ്വന്തം കിണറാണെങ്കിൽ ടെസ്റ്റ് വേണം.')],
 'വെള്ളത്തിൻ്റെ ബില്ല് സൂക്ഷിക്കുക\nചെലവ് ഒഴിവാക്കാം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='മുൻസിപ്പൽ വാട്ടർ ആണെങ്കിൽ ബില്ല് മതി. സ്വകാര്യ സ്രോതസ്സ് ആണെങ്കിൽ പരിശോധന വേണം.',
 cap_en='Municipal water supply needs just bills, while private sources need yearly testing.',
 cap_mg='Municipal water aanenkil bill mathi. Swakary srothass aanenkil parishodhana venam.')

duo('fsd068', 'cloud_kitchen', 'A', 'office', 'ലൈസൻസ് പുതുക്കാൻ മറന്നോ?', [('A', 'wide', 'രാഹുലേ, പഴയ ലൈസൻസ് കാലാവധി നോക്കണം.'), ('V', 'V', 'നേഹ, ഫോസ്കോസ് പോർട്ടലിൽ കയറി നോക്കൂ.'), ('A', 'A', 'കൃത്യമായി പരിശോധിച്ചു മുന്നോട്ട് പോവുക.'), ('V', 'wide', 'പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'സുഹൃത്തേ, ഇത് അയച്ചു കൊടുക്കൂ\nകിച്ചൺ തുടങ്ങുന്ന കൂട്ടുകാരന്', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പുതിയ നിയമങ്ങൾ അനുസരിച്ച് ലൈസൻസ് കാലാവധി ഓൺലൈനിൽ പരിശോധിക്കുക. ഇത് കിച്ചൺ തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check your license validity online as per new rules. Send this to a friend starting a kitchen.',
 cap_mg='Puthiya niyamangal അനുസരിച്ച് license kalavadhi onlineil parishodhikkuka. Itthu kitchen thudangunna koottukaran anaychu kodukkoo.')

