# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd024', 'cloud_kitchen', 'B', 'office', '3 കാര്യം:\nക്ലൗഡ് കിച്ചൺ\nFSSAI ചെക്ക്', [('A', 'wide', 'രാഹുലേ, ക്ലൗഡ് കിച്ചണിൽ FSSAI വേണോ?'), ('V', 'V', 'നേഹ, പിന്നെന്താ, മറ്റിടങ്ങൾ പോലെ തന്നെ വേണം.'), ('A', 'A', 'ഫോസ്കോസ് പോർട്ടലിൽ കൃത്യമായി അപ്ലൈ ചെയ്യണം.'), ('V', 'wide', 'ഓരോ യൂണിറ്റിനും ഓരോന്ന് വേണം.')],
 'വ്യത്യസ്ത യൂണിറ്റുകൾക്ക്\nപ്രത്യേകം ലൈസൻസ് വേണം.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചണുകൾക്ക് FSSAI ലൈസൻസ് എങ്ങനെ എടുക്കണം എന്ന് നോക്കാം. ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Cloud kitchens need proper FSSAI licensing just like any other food business. Each separate premises requires its own unique registration or licence. Comment FOOD to know more.',
 cap_mg='Cloud kitchens fssai licence engane edukkanam? Oru unitil kooduthal undel ithu ariyane. Comment FOOD for details.')

duo('fsd025', 'packaged_food', 'B', 'library', 'പാക്കറ്റ് ഫുഡ് വിൽപ്പന:\nFSSAI നമ്പർ നിർബന്ധം', [('A', 'wide', 'അനൂപേ, പാക്കറ്റിൽ നമ്പർ ഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ഗ്രീഷ്മേ, വിൽക്കാൻ പറ്റില്ല, പെനാൽറ്റി വരാം.'), ('A', 'A', '14 അക്ക FSSAI നമ്പർ ലേബലിൽ വേണം.'), ('V', 'wide', 'നിയമങ്ങൾ പാലിച്ച് ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ.')],
 'പാക്കറ്റുകളിൽ\n14 അക്ക നമ്പർ വേണം.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ 14 അക്ക FSSAI നമ്പർ ലേബലിൽ ചേർക്കാൻ മറക്കരുത്. നിയമങ്ങൾ പാലിക്കുന്നത് ബിസിനസിന് സുരക്ഷിതമാണ്. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Selling packaged food requires the 14-digit FSSAI number clearly printed on the label. Make sure you follow all regulations to avoid issues. Comment FSSAI.',
 cap_mg='Packaged food vilkkumbol 14 digit fssai number labelil undayirikkanam. Comment FSSAI for guidance.')

duo('fsd026', 'spice_exporter', 'A', 'rooftop', 'കയറ്റുമതി ചെയ്യുന്നവർക്ക്\nഏത് FSSAI?', [('A', 'wide', 'ശ്യാമേ, ഇറക്കുമതിക്കാർക്കും കയറ്റുമതിക്കാർക്കും ഏത് ലൈസൻസ്?'), ('V', 'V', 'ആര്യേ, ടേൺഓവർ നോക്കാതെ സെൻട്രൽ ലൈസൻസ് വേണം.'), ('A', 'A', 'ഫോസ്കോസ് പോർട്ടൽ വഴി അപ്ലൈ ചെയ്യാം.'), ('V', 'wide', 'ശരിയായ കാറ്റഗറി തിരഞ്ഞെടുക്കാൻ ശ്രദ്ധിക്കൂ.')],
 'ഇറക്കുമതിക്കാർക്ക്\nസെൻട്രൽ ലൈസൻസ് വേണം.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഇറക്കുമതി, കയറ്റുമതി ബിസിനസ് ചെയ്യുന്നവർക്ക് ടേൺഓവർ പരിധി നോക്കാതെ സെൻട്രൽ ലൈസൻസ് ആണ് വേണ്ടത്. ഫോസ്കോസ് പോർട്ടൽ വഴി ഇത് ചെയ്യാം. FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Importers and exporters need a central FSSAI licence regardless of their annual turnover. Always verify your category on FoSCoS. Comment FOOD.',
 cap_mg='Importers and exporters fssai central licence edkkanam turn over nokkathe. Comment FOOD for details.')

duo('fsd028', 'packaged_food', 'B', 'classroom', 'പാക്കറ്റ് ഫുഡ് ലേബൽ:\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'ആദർശേ, േബലിൽ എന്തൊക്കെ വിവരങ്ങൾ വേണം?'), ('V', 'V', 'നിമ്മീ, ബ്രാൻഡ് ഉടമയുടെ പേരും വിലാസവും വേണം.'), ('A', 'A', 'അലർജി വിവരങ്ങളും ചേരുവകളും വ്യക്തമാക്കണം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള എല്ലാ വിവരങ്ങളും ചേർക്കണം.')],
 'ബ്രാൻഡ് വിവരങ്ങളും\nചേരുവകളും വ്യക്തമാക്കണം.', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ഭക്ഷണ പാക്കറ്റുകളുടെ ലേബലിൽ ചേരുവകൾ, അലർജി വിവരങ്ങൾ, ബ്രാൻഡ് ഉടമയുടെ വിലാസം എന്നിവ നിർബന്ധമായും ചേർക്കണം. FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Food product labels must clearly display ingredients, allergen details, and the full address of the brand owner. Comment FSSAI.',
 cap_mg='Food labelsil ingredientsyum allergen detailsum clear aayittundakanam. Comment FSSAI.')

toon('fsy15', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'പരിശോധന കുറയ്ക്കാൻ\nഎന്ത് ചെയ്യണം?', [('A', 'അമ്മൂമ്മേ, എല്ലാ കടകളിലും ഒരേ പോലെയാണോ പരിശോധന നടക്കുന്നത്?'), ('B', 'അല്ല മോളേ, അപകടസാധ്യത നോക്കിയുള്ള പരിശോധനാ രീതിയാണ് ഇപ്പോൾ.'), ('A', 'അതായത് എങ്ങനെയ십'), ('B', 'ചട്ടങ്ങൾ കൃത്യമായി പാലിക്കുന്ന സ്ഥാപനങ്ങളെ കുറഞ്ഞ തവണയാണ് പരിശോധിക്കുക.')],
 {'title': 'റിസ്ക് ബേസ്ഡ് ഇൻസ്പെക്ഷൻ', 'rows': [('അടിസ്ഥാനം', 'കമ്പ്യൂട്ടർ സഹായത്തോടെയുള്ള സംവിധാനം'), ('മാനദണ്ഡം', 'പാലിക്കൽ ചരിത്രവും പരിശോധനകളും'), ('ഫലം', 'നിയമങ്ങൾ പാലിച്ചാൽ കുറഞ്ഞ പരിശോധന')], 'total': ('ഉദ്ദേശ്യം', 'സുതാര്യതയും മികച്ച സേവനവും')},
 ['പാലിക്കൽ ചരിത്രം പരിശോധനയെ സ്വാധീനിക്കുന്നു.', 'കൃത്യമായി നിയമങ്ങൾ പാലിക്കുന്നവർക്ക് പരിശോധന കുറവായിരിക്കും.'],
 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.\nസുരക്ഷിതമായ ഭക്ഷണം നൽകുക.', topics.CTAS['fssai'][0], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=15, next='വെള്ളം പരിശോധിക്കേണ്ടത് എപ്പോൾ?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 15: റിസ്ക് ബേസ്ഡ് ഇൻസ്പെക്ഷനെക്കുറിച്ച് അറിയാം. ചട്ടങ്ങൾ പാലിച്ചാൽ എങ്ങനെ പരിശോധനകൾ കുറയ്ക്കാം? FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Suma's Home Bakery, episode 15: Learn how risk-based inspections work for food businesses. Comment FOOD.",
 cap_mg='Sumayude home bakery episode 15: Risk based inspection ariyamo? FOOD ennu comment cheyyoo.')

