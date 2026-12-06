# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd037', 'home_baker', 'B', 'home', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നു.\nFSSAI നമ്പർ വേണോ?', [('A', 'wide', 'അരുണേ, അമ്പത് ലക്ഷം വരെ വിറ്റുവരവുണ്ട്.\nഏത് എടുക്കണം?'), ('V', 'V', 'സ്നേഹേ, ഒന്നരക്കോടി വരെ വിറ്റുവരവിന്\nബേസിക് രജിസ്ട്രേഷൻ മതി.'), ('A', 'A', 'നമ്പർ പതിനാല് അക്കമാണ്,\nപാക്കറ്റിൽ കൃത്യം ചേർക്കണം.'), ('V', 'wide', 'ലൈസൻസും രജിസ്ട്രേഷനും\nനിയമങ്ങൾ അറിഞ്ഞു ചെയ്യൂ.')],
 'കൃത്യമായ രേഖകൾ\nവ്യാപാരത്തിന് കരുത്ത്', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നവർക്ക് FSSAI രജിസ്ട്രേഷൻ എങ്ങനെ എടുക്കാം എന്ന് നോക്കാം. ഒന്നരക്കോടി വരെ വിറ്റുവരവുള്ളവർക്ക് ബേസിക് രജിസ്ട്രേഷൻ മതി.',
 cap_en='Check how home bakers can get FSSAI registration. Basic registration is enough for turnover up to one and a half crore.',
 cap_mg='Veetil cake undakkunnavarkku FSSAI registration engane edukkaam ennu nokkaam. Onnarakodi vare vittuvaravullavarkku basic registration mathi.')

duo('fsd038', 'cloud_kitchen', 'A', 'office', 'രണ്ട് കിച്ചണുകൾ.\nFSSAI ലൈസൻസ് ഒന്നു മതിയോ?', [('A', 'wide', 'രാഹുലേ, ഒരു പ്രിമിസിസിന് ഒരു ലൈസൻസ്\nഎന്നതാണ് നിയമം.'), ('V', 'V', 'നേഹ, രണ്ട് യൂണിറ്റുകൾക്കും വെവ്വേറെ\nരജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', 'ഫുഡ് സേഫ്റ്റി പോർട്ടലിൽ\nഅപേക്ഷ നൽകിയാൽ മതി.'), ('V', 'wide', 'ഓരോ യൂണിറ്റും നിയമപരമായി\nനടത്താൻ ശ്രദ്ധിക്കൂ.')],
 'ഓരോ യൂണിറ്റിനും\nവേണം അനുമതി', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='രണ്ട് വ്യത്യസ്ത സ്ഥലങ്ങളിൽ കിച്ചൺ ഉണ്ടെങ്കിൽ FSSAI ലൈസൻസ് എങ്ങനെയെന്ന് അറിയാമോ? ഓരോ പ്രിമിസിസിനും വെവ്വേറെ ലൈസൻസ് വേണം.',
 cap_en='Did you know how FSSAI license works for two different kitchen locations? Each premises needs a separate license.',
 cap_mg='Randu vyathyastha sthalangalil kitchen undengil FSSAI license enganeyennu അറിയാമോ? Oru premises-um vevvere license venam.')

duo('fsd039', 'spice_exporter', 'B', 'library', 'സുഗന്ധവ്യഞ്ജനങ്ങൾ കയറ്റുമതി.\nഏത് FSSAI ലൈസൻസ് വേണം?', [('A', 'wide', 'അനൂപേ, കയറ്റുമതി ചെയ്യുന്നവർക്ക്\nഏത് ലൈസൻസാണ് വേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇംപോർട്ടേഴ്സ് എപ്പോഴും\nസെൻട്രൽ ലൈസൻസ് വേണം.'), ('A', 'A', 'വിറ്റുവരവ് എത്രയായാലും\nഇത് നിർബന്ധമാണ്.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞ്\nബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ.')],
 'കയറ്റുമതിയിൽ വേണം\nസെൻട്രൽ ലൈസൻസ്', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='കയറ്റുമതി നടത്തുമ്പോൾ FSSAI ലൈസൻസ് ഏത് എടുക്കണം? ഇംപോർട്ടേഴ്സ് ആയാലും കയറ്റുമതിക്കാർ ആയാലും സെൻട്രൽ ലൈസൻസ് ആണ് വേണ്ടത്.',
 cap_en='Which FSSAI license is needed for export? Importers and exporters always need a central license.',
 cap_mg='Kayatumathi nadathumbol FSSAI license ethu edukkanam? Importers aayaalum kayatumathikaar aayaalum central license aanu vendathu.')

duo('fsd040', 'packaged_food', 'A', 'classroom', 'പാക്കറ്റ് ഫുഡ് വിൽപ്പന.\nനമ്പർ ഇല്ലെങ്കിൽ എന്ത്?', [('A', 'wide', 'ആദർശേ, പതിനാല് അക്ക നമ്പർ\nപാക്കറ്റിൽ ഇല്ല.'), ('V', 'V', 'നിമ്മീ, ലൈസൻസ് ഇല്ലാതെ വിറ്റാൽ\nവലിയ പ്രശ്നമാകും.'), ('A', 'A', 'ഡെലിവറി ആപ്പുകൾ പോലും\nനമ്പർ ചോദിക്കാറുണ്ട്.'), ('V', 'wide', 'നിയമങ്ങൾ പാലിച്ച് മാത്രം\nഉൽപ്പന്നങ്ങൾ വിപണിയിലിറക്കൂ.')],
 'നമ്പർ നിർബന്ധം\nവ്യാപാരം സുരക്ഷിതം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ FSSAI നമ്പർ എത്രത്തോളം പ്രധാനമാണ്? ഡെലിവറി ആപ്പുകൾ പോലും നമ്പർ പരിശോധിക്കുന്നതിനെക്കുറിച്ച് അറിയാം.',
 cap_en='How important is the FSSAI number when selling packaged food? Learn why delivery apps check for the number.',
 cap_mg='Packet food vilkkumbol FSSAI number ethraത്തolam pradhanamanu? Delivery apps polum number parisohikkunnathinekkurichu അറിയാം.')

duo('fsd041', 'home_baker', 'B', 'beach', 'പുതിയ ഉൽപ്പന്നങ്ങൾ.\nലൈസൻസ് മാറ്റേണ്ടതുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ പലഹാരങ്ങൾ കൂടി\nഉണ്ടാക്കാൻ തുടങ്ങുകയാണ്.'), ('V', 'V', 'ദിവ്യേ, ലൈസൻസിൽ മാറ്റം വരുത്താൻ\nഎന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഫോസ്കോസ് പോർട്ടലിലൂടെ\nമോഡിഫിക്കേഷൻ നൽകണം.'), ('V', 'wide', 'അംഗീകാരം ലഭിച്ച ശേഷം മാത്രം\nപുതിയവ വിൽക്കൂ.')],
 'ഉൽപ്പന്നങ്ങൾ മാറ്റുമ്പോൾ\nലൈസൻസ് പുതുക്കൂ', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പുതിയ ഉൽപ്പന്നങ്ങൾ നിർമ്മിക്കുമ്പോൾ FSSAI ലൈസൻസിൽ എന്തുമാറ്റമാണ് വരുത്തേണ്ടത്? പോർട്ടൽ വഴി എങ്ങനെ മോഡിഫിക്കേഷൻ ചെയ്യാം.',
 cap_en='What changes are needed in the FSSAI license when making new products? How to do modification through the portal.',
 cap_mg='Puthiya ulppannangal nirmikkumbol FSSAI license-il entumaattamanu varuthendathu? Portal vazhi engane modification cheyyaam.')

