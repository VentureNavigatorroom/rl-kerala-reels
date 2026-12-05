# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd031', 'cafe_owner', 'A', 'library', 'FSSAI പരിശോധന\nഎല്ലാവർക്കും ഒരുപോലെയാണോ?', [('A', 'wide', 'അനൂപേ, കഫേയിൽ FSSAI റെയ്ഡ് അടിക്കടി വരുമോ എന്ന് പേടിയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, കമ്പ്യൂട്ടർ സിസ്റ്റം വഴി റിസ്ക് നോക്കിയാണ് ഇപ്പോൾ പരിശോധനകൾ.'), ('A', 'A', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുന്ന സ്ഥാപനങ്ങളിൽ പരിശോധന കുറവായിരിക്കും.'), ('V', 'wide', 'കൃത്യതയുള്ള റെക്കോർഡുകൾ ബിസിനസ്സ് സുഗമമാക്കും.')],
 'നിയമം പാലിച്ചാൽ\nപരിശോധന കുറയും', topics.CTAS['fssai'][1], theme='new',
 cap_ml='സ്ഥാപനത്തിന്റെ റെക്കോർഡുകളും നിയമപാലനവും അടിസ്ഥാനമാക്കിയാണ് FSSAI പരിശോധനകൾ തീരുമാനിക്കുന്നത്. കൃത്യമായി നിയമങ്ങൾ പാലിക്കുന്ന സ്ഥാപനങ്ങളിൽ പരിശോധനകൾ കുറവായിരിക്കും. കൂടുതൽ അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='FSSAI uses a risk-based inspection system based on compliance history. Compliant food businesses face fewer inspections. Comment FOOD to learn more.',
 cap_mg='Sthapanathinte compliance history nokkiyannu FSSAI parisodhana theerumanikkunnath. Kooduthal vivarangalkku FOOD enn comment cheyyu.')

duo('fsd033', 'cafe_owner', 'A', 'rooftop', 'കഫേയുടെ ചുമരിൽ\nFSSAI നമ്പർ വേണോ?', [('A', 'wide', 'ശ്യാമേ, FSSAI നമ്പർ സർട്ടിഫിക്കറ്റിൽ മാത്രം സൂക്ഷിച്ചാൽ പോരേ?'), ('V', 'V', 'ആര്യേ, ഭക്ഷണം ഉണ്ടാക്കുന്നതും വിൽക്കുന്നതുമായ എല്ലാ സ്ഥലത്തും നമ്പർ കാണിക്കണം.'), ('A', 'A', 'ഉപഭോക്താക്കൾക്ക് വ്യക്തമായി കാണാവുന്ന രീതിയിൽ രജിസ്ട്രേഷൻ നമ്പർ പതിക്കണം.'), ('V', 'wide', 'ബോർഡ് പ്രദർശിപ്പിക്കുന്നത് ഉപഭോക്താക്കളുടെ വിശ്വാസം കൂട്ടും.')],
 'വ്യക്തമായ വിവരങ്ങൾ\nഉയർന്ന വിശ്വാസം', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷണം വിൽക്കുന്നതോ സൂക്ഷിക്കുന്നതോ ആയ സ്ഥാപനങ്ങളിൽ FSSAI നമ്പറോ ഡിസ്പ്ലേ ബോർഡോ കാണാവുന്ന രീതിയിൽ പ്രദർശിപ്പിക്കണം. ഉപഭോക്താക്കളുടെ വിശ്വാസം വളർത്താൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Every food business must display its FSSAI licence or registration number prominently at the premises. Comment FOOD for guidance.',
 cap_mg='Food business sthapanangalil FSSAI number prominent aayi display cheyyanam. Kooduthal ariyan FOOD enn comment cheyyu.')

duo('fsd034', 'packaged_food', 'A', 'beach', 'പാക്കറ്റ് ഭക്ഷണത്തിൽ\nഅലർജി വിവരങ്ങൾ വേണോ?', [('A', 'wide', 'നിഖിലേ, ചിപ്സ് പാക്കറ്റ് ചെയ്യുമ്പോൾ ചേരുവകൾ മാത്രം എഴുതിയാൽ മതിയോ?'), ('V', 'V', 'ദിവ്യേ, അലർജി ഉണ്ടാക്കുന്ന സാധനങ്ങൾ ഉണ്ടെങ്കിൽ പ്രത്യേകം കാണിക്കണം.'), ('A', 'A', 'ഒപ്പം വെജ് അല്ലെങ്കില്\u200d നോൺ വെജ് അടയാളവും നിർബന്ധമാണ്.'), ('V', 'wide', 'കൃത്യമായ ലേബൽ ഉപഭോക്താക്കൾക്ക് സുരക്ഷ നൽകും.')],
 'ശരിയായ ലേബൽ\nസുരക്ഷിത ഭക്ഷണം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='പാക്കറ്റ് ഭക്ഷണങ്ങളിൽ ചേരുവകൾക്ക് പുറമേ അലർജി വിവരങ്ങളും വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ചിഹ്നങ്ങളും വ്യക്തമാക്കണം. ലേബലിംഗ് നിയമങ്ങൾ ശരിയായി പാലിക്കുന്നത് ബിസിനസിന് സഹായകരമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Food packaging regulations require listing ingredients, allergen warnings, and veg or non-veg symbols clearly. Comment FSSAI to know more.',
 cap_mg='Packaged food label-il ingredients, allergen warning, veg non-veg symbol എന്നിവ vyakthamakkanam. Kooduthal ariyan FSSAI enn comment cheyyu.')

duo('fsd035', 'spice_exporter', 'B', 'metro', 'വിദേശത്ത് നിന്ന് കൊണ്ടു വന്നാൽ\nഏത് FSSAI?', [('A', 'wide', 'കിരണേ, പുറത്ത് നിന്ന് സുഗന്ധവ്യഞ്ജനങ്ങൾ ഇറക്കുമതി ചെയ്ത് വിൽക്കാൻ പ്ലാനുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ടേൺഓവർ എത്ര കുറവാണെങ്കിലും ഇറക്കുമതിക്ക് സെൻട്രൽ ലൈസൻസ് വേണം.'), ('A', 'A', 'FoSCoS വഴി ബിസിനസ്സ് കാറ്റഗറി തിരഞ്ഞെടുത്ത് അപേക്ഷ നൽകാം.'), ('V', 'wide', 'കൃത്യമായ കാറ്റഗറി മാറ്റങ്ങൾ ബിസിനസ് നിയമവിധേയമാക്കും.')],
 'ശരിയായ കാറ്റഗറി\nസുരക്ഷിത വ്യാപാരം', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യവസ്തുക്കൾ ഇറക്കുമതി ചെയ്യുന്ന ബിസിനസുകൾക്ക് ടേൺഓവർ നോക്കാതെ സെൻട്രൽ ലൈസൻസ് ആവശ്യമാണ്. FoSCoS പോർട്ടൽ വഴി അപേക്ഷ സമർപ്പിക്കാം. സംശയങ്ങൾ തീർക്കാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Importers of food items require a central FSSAI licence regardless of turnover. Check FoSCoS portal to apply correctly. Comment FOOD to know more.',
 cap_mg='Food import cheyyunna business-ukalkku turnover nokkathe Central Licence avashyamannu. Kooduthal ariyan FOOD enn comment cheyyu.')

duo('fst036', 'home_baker', 'B', 'home', '3 കാര്യം:\nപാക്കറ്റ് ഫുഡ് ലേബൽ', [('A', 'wide', 'അരുണേ, ബേക്കിംഗ് ഉൽപ്പന്നങ്ങൾ പാക്ക് ചെയ്ത് വിൽക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയാമോ?'), ('V', 'V', 'സ്നേഹേ, പതിനാല് അക്ക FSSAI നമ്പറും നിർമ്മാണ തീയതിയും കാലാവധിയും കൊടുക്കണം.'), ('A', 'A', 'നിർമ്മിച്ചയാളുടെ വിവരങ്ങളും അലർജി മുന്നറിയിപ്പും വ്യക്തമാക്കണം.'), ('V', 'wide', 'കൃത്യമായ ലേബലിംഗ് ബിസിനസ്സ് സുഗമമായി നടത്താൻ സഹായിക്കും.')],
 'നിയമങ്ങൾ പാലിക്കാം\nബ്രാൻഡ് വളർത്താം', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്കറ്റ് ഭക്ഷണങ്ങൾ വിൽക്കുമ്പോൾ FSSAI നമ്പറും തീയതികളും നിർമ്മാതാവിന്റെ വിവരങ്ങളും ലേബലിൽ കൃത്യമായി രേഖപ്പെടുത്തണം. ലേബലിംഗ് ചട്ടങ്ങൾ പാലിച്ച് ബ്രാൻഡ് വളർത്തൂ. കൂടുതൽ വിവരങ്ങൾക്ക് FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure your packaged food labels carry the 14-digit FSSAI number, manufacture date, expiry date, and manufacturer details. Comment FSSAI for guidance.',
 cap_mg='Packaged food label-il FSSAI number, dates, manufacturer details കൃത്യമായി ഉണ്ടാകണം. Kooduthal ariyan FSSAI enn comment cheyyu.')
