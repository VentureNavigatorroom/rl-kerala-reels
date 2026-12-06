# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fst042', 'home_baker', 'B', 'home', '3 കാര്യം:\nവീട്ടു പലഹാരത്തിന്\nFSSAI ലേബൽ', [('A', 'wide', 'അരുണേ, വീട്ടിൽ ഉണ്ടാക്കുന്ന ലേബലിൽ 14 അക്ക FSSAI നമ്പർ കൊടുക്കണമോ?'), ('V', 'V', 'സ്നേഹേ, നിർബന്ധമാണോ അത്?'), ('A', 'A', '2-ൽ തുടങ്ങുന്ന 14 അക്ക രജിസ്ട്രേഷൻ നമ്പർ ലേബലിൽ വേണം.'), ('V', 'wide', 'ചെറിയ ബിസിനസിനും ഈ നിയമമുണ്ട്.')],
 'ലേബലിൽ നമ്പർ\nനിർബന്ധമാണ്', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='വീട്ടിൽ ഉണ്ടാക്കുന്ന പലഹാരങ്ങളുടെ ലേബലിലും FSSAI നമ്പർ അടിക്കണം. 2-ൽ തുടങ്ങുന്ന 14 അക്ക രജിസ്ട്രേഷൻ നമ്പറാണ് ഇതിനായി ഉപയോഗിക്കുന്നത്. നിയമപരമായ ലേബൽ മാനദണ്ഡങ്ങൾ പാലിക്കുന്നുണ്ടോ എന്ന് ഉറപ്പാക്കുക. സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Even home-baked products require the 14-digit FSSAI registration number starting with 2 on their labels. Ensure your food business complies with labelling norms. What questions do you have?',
 cap_mg='Veettil undakkunna palaharangalil 14 akkulla FSSAI registration number venam. Label norms palikkanam. Ningalude doubts enthaanu?')

duo('fsd045', 'packaged_food', 'B', 'library', 'മെയ് 31:\nആരൊക്കെ റിട്ടേൺ കൊടുക്കണം?', [('A', 'wide', 'അനൂപേ, മെയ് 31-ന് മുമ്പ് എല്ലാവരും ഫോം D-1 റിട്ടേൺ നൽകണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ചെറുകിട ബിസിനസിനും വേണോ?'), ('A', 'A', 'ലൈസൻസുള്ള നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും മാത്രം കൊടുത്താൽ മതി.'), ('V', 'wide', 'കടക്കാർക്ക് ഈ റിട്ടേൺ വേണ്ട.')],
 'ഫോം D-1\nനിർമ്മാതാക്കൾക്ക് മാത്രം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='എല്ലാ വർഷവും മെയ് 31-ന് മുമ്പ് FoSCoS പോർട്ടൽ വഴി ഫോം D-1 വാർഷിക റിട്ടേൺ നൽകേണ്ടത് ലൈസൻസുള്ള ഫുഡ് മാനുഫാക്ചറർമാരും ഇമ്പോർട്ടർമാരുമാണ്. റീട്ടെയിലർമാർക്കോ രജിസ്ട്രേഷൻ ഉള്ളവർക്കോ ഇത് വേണ്ട. സംശയമുണ്ടെങ്കിൽ FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Form D-1 annual return by May 31 is mandatory for licensed manufacturers and importers on FoSCoS. Retailers and petty registration holders are exempt. Comment FSSAI to learn more.',
 cap_mg='May 31-nu mumbu Form D-1 annual return nalkendathu licensed manufacturers matram aanu. Retailers-nu ithu venda. Sandehamenkil FSSAI enn comment cheyyu.')

duo('fsd046', 'spice_exporter', 'A', 'rooftop', 'പുതിയ ഉൽപ്പന്നം:\nലൈസൻസിൽ മാറ്റം വേണോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ മസാലക്കൂട്ട് ഉണ്ടാക്കുമ്പോൾ FSSAI ലൈസൻസിൽ മാറ്റം വരുത്തണോ?'), ('V', 'V', 'ആര്യേ, ഉണ്ടാക്കിയ ശേഷം അറിയിച്ചാൽ പോരേ?'), ('A', 'A', 'ഫോസ്കോസ് വഴി പുതിയ ഉൽപ്പന്നം ലൈസൻസിൽ ചേർത്ത ശേഷമേ ഉണ്ടാക്കാവൂ.'), ('V', 'wide', 'മുൻകൂട്ടി അംഗീകാരം വാങ്ങണം.')],
 'ലൈസൻസിൽ ചേർക്കൂ\nഎന്നിട്ട് നിർമ്മിക്കൂ', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഭക്ഷണ നിർമ്മാതാക്കൾ പുതിയ ഉൽപ്പന്നം വിപണിയിൽ ഇറക്കുന്നതിന് മുമ്പ് അത് FoSCoS വഴി ലൈസൻസിൽ മോഡിഫിക്കേഷൻ ചെയ്ത് ചേർക്കേണ്ടതുണ്ട്. അംഗീകാരമില്ലാതെ പുതിയ ഐറ്റംസ് ഉണ്ടാക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Food manufacturers must get new products endorsed on their licence via FoSCoS before manufacturing. Never introduce items without endorsement. Comment FOOD to know more.',
 cap_mg='Puthiya food products thudangum mumbu FoSCoS vazhi licence-il add cheyyanam. Label ariyan FOOD enn comment cheyyu.')

duo('fsd047', 'cafe_owner', 'B', 'gym', 'അഞ്ച് സ്മൈലി:\nഹൈജീൻ റേറ്റിംഗ് എന്ത്?', [('A', 'wide', 'ജസ്റ്റിനേ, ബോർഡിലെ അഞ്ച് സ്മൈലി ഹൈജീൻ റേറ്റിംഗ് എങ്ങനെ വാങ്ങാം?'), ('V', 'V', 'റിയാ, റേറ്റിംഗ് ആര് തരും?'), ('A', 'A', 'അംഗീകൃത ഏജൻസി പരിശോധന നടത്തി തരുന്നതാണ് റേറ്റിംഗ്.'), ('V', 'wide', 'രണ്ട് വർഷം കാലാവധിയുണ്ട്.')],
 'ഹൈജീൻ റേറ്റിംഗ്\nഉപഭോക്താക്കൾക്ക് വിശ്വാസം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='റസ്റ്റോറന്റുകൾക്കും കഫേകൾക്കും FSSAI അംഗീകൃത ഏജൻസിയുടെ പരിശോധനയിലൂടെ 1 മുതൽ 5 വരെയുള്ള സ്മൈലി ഹൈജീൻ റേറ്റിംഗ് സ്വന്തമാക്കാം. ഇത് ഉപഭോക്താക്കൾക്ക് ശുചിത്വ ഉറപ്പ് നൽകുന്നു. സംശയങ്ങൾക്ക് FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Eateries can obtain a 1 to 5 smiley Hygiene Rating through an audit by an FSSAI-recognised agency, valid for 2 years. Comment FSSAI for details.',
 cap_mg='Eateries-nu FSSAI recognised agency vazhi Hygiene Rating nedam. Ithu 2 years valid aanu. Ariyaan FSSAI enn comment cheyyu.')

