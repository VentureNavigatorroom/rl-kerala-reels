# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd235', 'packaged_food', 'A', 'home', 'FSSAI പഴയ ലൈസൻസ്\nപുതുക്കേണ്ടതില്ലേ?', [('A', 'wide', 'അരുണേ, 2026 ഏപ്രിൽ മുമ്പുള്ള FSSAI ലൈസൻസ് പുതുക്കണ്ടേ?'), ('V', 'V', 'സ്നേഹേ, അതെ, പുതിയ നിയമം വന്ന ശേഷമുള്ളവയ്ക്കാണ് പെർപെക്ച്വൽ വാലിഡിറ്റി.'), ('A', 'A', 'പഴയ ലൈസൻസുകൾ FoSCoS പോർട്ടലിൽ എക്സ്പെയറി ഡേറ്റ് ചെക്ക് ചെയ്യണം.'), ('V', 'wide', 'വാർഷിക ഫീസും ഫോം D-1 റിട്ടേണും കൃത്യമായി നൽകുക.')],
 'പഴയ ലൈസൻസ്\nഎക്സ്പെയറി നോക്കുക', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='2026 ഏപ്രിൽ 1-ന് ശേഷമുള്ള ലൈസൻസുകൾക്കാണ് പെർപെക്ച്വൽ വാലിഡിറ്റി ഉള്ളത്. പഴയ ലൈസൻസ് ഉള്ളവർ FoSCoS പോർട്ടലിൽ കാലാവധി പരിശോധിക്കണം. ഇതിൽ എന്തെങ്കിലും സംശയമുണ്ടോ? കമന്റ് ചെയ്യൂ.',
 cap_en='Perpetual validity applies to FSSAI licences issued on or after 1 April 2026. Older licence holders must check their expiry date on FoSCoS. What doubts do you have about FSSAI validity?',
 cap_mg='2026 April 1-nu shesham ulla licences-naanu perpetual validity ullath. Pazhaya licence ullavar FoSCoS-il expiry check cheyyuka. Ningalkk enthaan samshayam? Comment cheyyu.')

duo('fsd237', 'cafe_owner', 'A', 'metro', 'കഫേയിൽ ലൈസൻസ് നമ്പർ\nഎവിടെ വെക്കണം?', [('A', 'wide', 'കിരണേ, കഫേയുടെ FSSAI ലൈസൻസ് നമ്പർ എവിടെ പ്രദർശിപ്പിക്കണം?'), ('V', 'V', 'അഞ്ജലീ, ഉപഭോക്താക്കൾക്ക് കാണാവുന്ന രീതിയിൽ സ്ഥാപനത്തിൽ വെക്കണം.'), ('A', 'A', 'ഓൺലൈൻ ഓർഡർ ആപ്പുകളിലും ഈ 14 ഡിജിറ്റ് നമ്പർ കൊടുക്കണം.'), ('V', 'wide', 'പ്രദർശിപ്പിച്ചില്ലെങ്കിൽ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'ലൈസൻസ് നമ്പർ\nമുന്നിൽ തന്നെ വെക്കുക', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ഭക്ഷണശാലകളിൽ FSSAI ലൈസൻസ് നമ്പർ ഉപഭോക്താക്കൾക്ക് കാണുന്ന രീതിയിൽ പ്രദർശിപ്പിക്കണം. ഓൺലൈൻ ഡെലിവറി പ്ലാറ്റ്\u200cഫോമുകളിലും ഈ നമ്പർ നിർബന്ധമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Food businesses must display their 14-digit FSSAI number at a prominent place on the premises and on online platforms. Comment your questions below for our next video.',
 cap_mg='Food business-il 14-digit FSSAI number kanukunna sthalath vekkanam. Online platforms-ilum idhu venam. Ningalkku ithil enthu samshayamaanu? Comment cheyyuu.')

duo('fsd238', 'home_baker', 'B', 'rooftop', 'ഹോം ബേക്കർമാർക്കും\nFSSAI വേണോ?', [('A', 'wide', 'ശ്യാമേ, വീട്ടിൽ ഉണ്ടാക്കുന്ന കേക്കിന് FSSAI നമ്പർ നിർബന്ധമാണോ?'), ('V', 'V', 'ആര്യേ, അതെ, ഹോം ബേക്കർമാർക്ക് അടിസ്ഥാന രജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', '14 ഡിജിറ്റ് രജിസ്ട്രേഷൻ നമ്പർ പാക്കറ്റ് ലേബലിലും പ്രിന്റ് ചെയ്യണം.'), ('V', 'wide', 'ബിസിനസ് ചെറുതായാലും ഭക്ഷ്യ സുരക്ഷാ നിയമം ബാധകമാണ്.')],
 'ഹോം ബേക്കറിനും\nFSSAI നിർബന്ധം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='വീട്ടിൽ കേക്ക് നിർമ്മിച്ച് വിൽക്കുന്നവർക്കും FSSAI അടിസ്ഥാന രജിസ്ട്രേഷൻ ആവശ്യമാണ്. പ്രോഡക്റ്റ് ലേബലിൽ 2-ൽ തുടങ്ങുന്ന 14 ഡിജിറ്റ് നമ്പർ വെക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Home bakers need a basic FSSAI registration and must display their 14-digit number on packages. What questions do you have about home business rules? Comment below.',
 cap_mg='Veettil cake undakki vilkkunnavarkkum FSSAI basic registration venam. 14 digit number label-il venam. Ningalkk ithil enthu samshayamaanu? Comment cheyyuu, nalla chodyangalkku njangal reel cheyyum.')

duo('fst239', 'packaged_food', 'B', 'beach', '3 കാര്യം: FSSAI ലേബൽ\nചെയ്യുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'നിഖിലേ, ഭക്ഷണ പാക്കറ്റുകളിൽ ലേബൽ ചെയ്യുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ദിവ്യേ, ആദ്യം നിർമ്മാതാവിന്റെ വിവരങ്ങളും FSSAI ലോഗോയും നമ്പറും വെക്കണം.'), ('A', 'A', 'രണ്ടാമത് വെജ്, നോൺ-വെജ് ചിഹ്നങ്ങളും നിർമ്മാണ തീയതിയും നൽകണം.'), ('V', 'wide', 'മൂന്നാമത് ന്യൂട്രീഷ്യൻ വിവരങ്ങളും നെറ്റ് ക്വാണ്ടിറ്റിയും കൊടുക്കുക.')],
 'കൃത്യമായ ലേബലിംഗ്\nബ്രാൻഡ് മൂല്യം കൂട്ടും', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്കേജ്ഡ് ഫുഡ് ബിസിനസിൽ പ്രോഡക്റ്റ് ലേബൽ നിയമങ്ങൾ പാലിക്കുന്നത് അത്യാവശ്യമാണ്. വെജ്/നോൺ-വെജ് ചിഹ്നങ്ങൾ, FSSAI നമ്പർ, എക്സ്പെയറി തീയതി എന്നിവ വ്യക്തമായി നൽകുക. നിങ്ങളുടെ ചോദ്യങ്ങൾ താഴെ കുറിക്കൂ.',
 cap_en='Ensure proper labelling for packaged food products including FSSAI logo, veg/non-veg symbols, and expiry dates. Comment your questions for more compliance advice.',
 cap_mg='Packaged food business-il FSSAI logo, veg/non-veg symbols, expiry dates enniva vyakthamayi nalkanom. Ningalkk ithil enthu samshayamaanu? Comment cheyyu.')
