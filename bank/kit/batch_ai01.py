# kit: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd001', 'food_business', 'B', 'home', 'ഫുഡ് ബിസിനസ് തുടങ്ങാൻ\nഎവിടെ തുടങ്ങണം?', [('A', 'wide', 'അരുണേ, ഫുഡ് ബിസിനസ് തുടങ്ങണം പക്ഷേ ഇതിന്റെ ആദ്യത്തെ സ്റ്റെപ്പ് എന്താണെന്ന് ഒരു രൂപവുമില്ല.'), ('V', 'V', 'സ്നേഹേ, നമ്മൾ ആദ്യം പേര് ചെക്ക് ചെയ്ത് സ്ട്രക്ചർ ഏതാണെന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'പാർട്ണർഷിപ്പ് ആണെങ്കിൽ അഗ്രിമെന്റ് വേണം പിന്നെ FSSAI രജിസ്ട്രേഷനും വേണം.'), ('V', 'wide', 'അളവും സ്ഥലവും അനുസരിച്ച് ലൈസൻസുകൾ മാറും എന്ന കാര്യം മറക്കണ്ട.')],
 'തുടങ്ങും മുൻപ്\nകൃത്യമായി അറിയൂ', topics.CTAS['kit'][0], theme='crm',
 cap_ml='ഒരു ഫുഡ് ബിസിനസ് തുടങ്ങുമ്പോൾ പേര് തീരുമാനിക്കുന്നത് മുതൽ FSSAI രജിസ്ട്രേഷൻ വരെ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ പലതാണ്. നിങ്ങളുടെ ബിസിനസ്സിന്റെ വലുപ്പത്തിന് അനുസരിച്ച് നിയമങ്ങൾ മാറും. ഫുഡ് ബിസിനസ് തുടങ്ങാൻ നിങ്ങൾക്ക് എന്ത് സഹായമാണ് വേണ്ടത്?',
 cap_en='Starting a food business involves steps from naming to getting your FSSAI registration. Requirements change based on the size and location of your unit. What help do you need to start your food business?',
 cap_mg='Oru food business thudangumbol peru theerumanikkunnath muthal FSSAI registration vare shraddhikkyenda karyangal palathaanu. Ningalude businessinte valuppathinu anusarichu niyamangal maarum. Food business thudangan ningalkku enthu sahayam aanu vendath?')

duo('ktd002', 'retail_shop', 'A', 'office', 'ഷോപ്പ് തുടങ്ങാൻ\nGST നിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, ഷോപ്പ് തുടങ്ങുമ്പോൾ തന്നെ GST എടുക്കേണ്ടി വരുമോ അതോ ലാഭം വന്നാലോ?'), ('V', 'V', 'നേഹ, സാധാരണ വിറ്റുവരവ് പരിധി കഴിഞ്ഞാൽ മതി പക്ഷേ ചില ഓൺലൈൻ വിൽപനയ്ക്ക് ഇത് നേരത്തെ വേണം.'), ('A', 'A', 'അപ്പോൾ ആദ്യം ഷോപ്പ്സ് ആന്റ് എസ്റ്റാബ്ലിഷ്മെന്റ് രജിസ്ട്രേഷൻ എടുത്താൽ പോരെ?'), ('V', 'wide', 'ജീവനക്കാർ ഉണ്ടെങ്കിൽ അത് വേണം കൂടെ ഉദ്യം കൂടി ഉണ്ടെങ്കിൽ ലോണിന് എളുപ്പമാണ്.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nഷോപ്പ് തുടങ്ങാം', topics.CTAS['kit'][1], theme='faq',
 cap_ml='പുതിയ ഷോപ്പ് തുടങ്ങുന്നവർക്ക് GST എടുക്കുന്ന കാര്യത്തിലും ഷോപ്പ്സ് രജിസ്ട്രേഷനിലും പലപ്പോഴും സംശയമുണ്ടാകാറുണ്ട്. ഓരോ ബിസിനസ്സിനും അതിന്റെ രീതി അനുസരിച്ചാണ് നിയമങ്ങൾ ബാധകമാകുന്നത്. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='New shop owners often have doubts about GST and Shop registration. Rules apply differently based on your specific business model. Do you have any questions about this?',
 cap_mg='Puthiya shop thudangunnavarkku GST edukkyunna karyathilum shops registrationilum palappozhum samshayam undakkarundu. Oro businessinum athinte reethi anusarichaanu niyamangal badhakamaakunnath. Ithinekkurichu ningalkku enthengilum samshayam undo?')

duo('ktd003', 'online_seller', 'A', 'rooftop', 'ഓൺലൈൻ വിൽപനയ്ക്ക്\nട്രേഡ്മാർക്ക് വേണോ?', [('A', 'wide', 'ശ്യാമേ, സ്വന്തം ബ്രാൻഡിൽ ഓൺലൈൻ വിൽപന തുടങ്ങുമ്പോൾ ട്രേഡ്മാർക്ക് അത്യാവശ്യമാണോ?'), ('V', 'V', 'ആര്യേ, ബ്രാൻഡ് പേര് മറ്റാരും ഉപയോഗിക്കാതിരിക്കാൻ ട്രേഡ്മാർക്ക് എടുക്കുന്നത് നല്ലതാണ്.'), ('A', 'A', 'പിന്നെ പോളിസികളും GST രജിസ്ട്രേഷനും ഒക്കെ വേറെ ചെയ്യേണ്ടി വരും അല്ലേ?'), ('V', 'wide', 'അതെ റിട്ടേൺ പോളിസിയും പ്രൈവസി പോളിസിയും വെബ്സൈറ്റിൽ കൃത്യമായിരിക്കണം.')],
 'ഓൺലൈൻ ബ്രാൻഡ്\nസുരക്ഷിതമാക്കാം', topics.CTAS['kit'][1], theme='new',
 cap_ml='ഓൺലൈൻ ബിസിനസ് തുടങ്ങുമ്പോൾ ബ്രാൻഡ് പേര് സുരക്ഷിതമാക്കാൻ ട്രേഡ്മാർക്ക് സഹായിക്കും. കൂടെ വെബ്സൈറ്റിലെ പോളിസികളും കൃത്യമായിരിക്കണം. ഈ ഇൻഫർമേഷൻ നിങ്ങളുടെ ഓൺലൈൻ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Trademarking helps protect your brand name when starting an online business. Website policies must also be accurate. Send this information to a friend who wants to start an online business.',
 cap_mg='Online business thudangumbol brand peru surakshithamaakkan trademark sahayikkum. Koode website-ile policiesum krithyamayirikkyanam. Ee information ningalude online business thudangan agrahikkunna suhruthinu ayachu kodukkyoo.')

duo('ktd004', 'clinic_owner', 'B', 'hospital', 'ക്ലിനിക്ക് തുടങ്ങാൻ\nഎവിടെയാണ് അപേക്ഷിക്കേണ്ടത്?', [('A', 'wide', 'ജോസഫേ, പുതിയ ക്ലിനിക്ക് തുടങ്ങുമ്പോൾ കേരള ക്ലിനിക്കൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് പ്രകാരം രജിസ്റ്റർ ചെയ്യണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അതെ അത് നിർബന്ധമാണ് കൂടാതെ മലിനീകരണ നിയന്ത്രണ ബോർഡിന്റെ അനുമതിയും വേണം.'), ('A', 'A', 'ബയോ മെഡിക്കൽ വേസ്റ്റ് മാനേജ്മെന്റിന് പ്രത്യേകം പേപ്പർ കൊടുക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'അതെ ക്ലിനിക്കിന്റെ വലുപ്പം അനുസരിച്ച് മറ്റ് ലോക്കൽ ബോഡി ലൈസൻസുകളും എടുക്കണം.')],
 'ക്ലിനിക്ക് തുടങ്ങാൻ\nരജിസ്ട്രേഷൻ നിർബന്ധം', topics.CTAS['kit'][1], theme='faq',
 cap_ml='ക്ലിനിക്കുകൾ തുടങ്ങുമ്പോൾ ക്ലിനിക്കൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് പ്രകാരമുള്ള രജിസ്ട്രേഷനും മലിനീകരണ നിയന്ത്രണ ബോർഡിന്റെ അനുമതിയും ഉറപ്പാക്കണം. ഇത് നിങ്ങളുടെ ക്ലിനിക്ക് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ഡോക്ടർ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When starting clinics, ensure registration under the Clinical Establishments Act and approval from the Pollution Control Board. Send this to your doctor friend who plans to start a clinic.',
 cap_mg='Clinickukal thudangumbol Clinical Establishments Act prakaramulla registrationum malineekkarana niyanthrana boardinte anumathiyum urappakkanam. Ithu ningalude clinic thudangan agrahikkunna doctor suhruthinu ayachu kodukkyoo.')

duo('ktt005', 'manufacturer', 'A', 'office', 'ഫാക്ടറി തുടങ്ങുമ്പോൾ\nശ്രദ്ധിക്കാൻ 3 കാര്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ഫാക്ടറി തുടങ്ങുമ്പോൾ ആദ്യം ചെയ്യേണ്ടത് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുക എന്നതാണ്.'), ('V', 'V', 'നേഹ, രണ്ടാമത് K-SWIFT പോർട്ടൽ വഴി ആവശ്യമായ ക്ലിയറൻസുകൾക്ക് അപേക്ഷിക്കണം.'), ('A', 'A', 'മലിനീകരണ നിയന്ത്രണ ബോർഡിന്റെ സമ്മതപത്രവും ഫയർ ക്ലിയറൻസും ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'wide', 'ഓരോ ഇൻഡസ്ട്രിക്കും മാറ്റങ്ങൾ വരാം അതുകൊണ്ട് കൃത്യമായി അന്വേഷിക്കണം.')],
 'ഫാക്ടറി തുടങ്ങാൻ\nകൃത്യമായ അനുമതി', topics.CTAS['kit'][0], theme='tip',
 cap_ml='നിങ്ങൾ ഒരു മാനുഫാക്ചറിംഗ് യൂണിറ്റ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നുണ്ടെങ്കിൽ ഉദ്യം രജിസ്ട്രേഷനും K-SWIFT ക്ലിയറൻസുകളും വളരെ പ്രധാനമാണ്. വ്യവസായത്തിന്റെ രീതി അനുസരിച്ച് നിയമങ്ങളിൽ മാറ്റം വരാം. മാനുഫാക്ചറിംഗ് തുടങ്ങുന്നതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമാണുള്ളത്?',
 cap_en='If you want to start a manufacturing unit, Udyam registration and K-SWIFT clearances are very important. Rules may change depending on the type of industry. What doubts do you have about starting manufacturing?',
 cap_mg='Ningal oru manufacturing unit thudangan agrahikkunnundengil Udyam registrationum K-SWIFT clearancesum valare pradhanamanu. Vyavasayathinte reethi anusarichu niyamangalil mattam varam. Manufacturing thudangunnathinekkurichu ningalkku enthu samshayam aanulla th?')

