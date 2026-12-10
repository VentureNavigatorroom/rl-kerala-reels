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


duo('fsd092', 'cafe_owner', 'B', 'library', 'കഫേയിൽ FSSAI ഡിസ്പ്ലേ ചെയ്യണോ?', [('A', 'wide', 'അനൂപേ, കഫേ തുറന്നു, ബോർഡ് വെച്ചോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, നമ്പർ എവിടെ കാണിക്കണം?'), ('A', 'A', 'എല്ലാ യൂണിറ്റിലും നമ്പർ കാണിക്കണം.'), ('V', 'wide', 'പ്രമുഖ സ്ഥലത്ത് ഡിസ്പ്ലേ വേണം.')],
 'നമ്പർ കാണിക്കുക\nഉപഭോക്താക്കൾക്കായി', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='കഫേയിലോ കടയിലോ FSSAI നമ്പർ എങ്ങനെ ഡിസ്പ്ലേ ചെയ്യണം? ഉപഭോക്താക്കൾക്ക് കാണുന്ന രീതിയിൽ ലൈസൻസ് നമ്പർ വെക്കണം. നിങ്ങളുടെ കടയിൽ ബോർഡ് വെച്ചിട്ടുണ്ടോ?',
 cap_en='How to display FSSAI number in a cafe? Keep it visible for customers. Do you have the board in your shop?',
 cap_mg='Café-yilum kadayilum FSSAI number engane display cheyyanam? Upabhoktakkalukku kaanunna reethiyil license number vekkanam.')


duo('fsd094', 'home_baker', 'A', 'hospital', 'FSSAI ലൈസൻസ് പുതുക്കേണ്ടി വരുമോ?', [('A', 'wide', 'ജോസഫേ, പുതിയ നിയമപ്രകാരം മാറ്റങ്ങൾ വന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇനി പുതുക്കൽ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഏപ്രിൽ ഒന്നിന് ശേഷമുള്ളവയ്ക്ക് ആജീവനാന്തം.'), ('V', 'wide', 'പോർട്ടലിൽ സ്റ്റാറ്റസ് പരിശോധിക്കൂ.')],
 'പുതിയ നിയമങ്ങൾ\nശ്രദ്ധയോടെ അറിയുക', topics.CTAS['fssai'][0], theme='new',
 cap_ml='FSSAI ലൈസൻസ് പുതുക്കുന്നതിൽ വന്ന പുതിയ മാറ്റങ്ങൾ എന്തൊക്കെയാണ്? പുതിയ ലൈസൻസുകൾക്ക് ആജീവനാന്ത സാധുതയുണ്ട്. നിങ്ങളുടെ ലൈസൻസ് കാലാവധി പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='What are the new changes in FSSAI license renewal? New licenses have perpetual validity. Have you checked your license expiry?',
 cap_mg='FSSAI license puthukkunnathil vanna puthiya maatangal entokkeyanu? Puthiya licenses-ukku aajeevanantha sadhuthayundu.')



