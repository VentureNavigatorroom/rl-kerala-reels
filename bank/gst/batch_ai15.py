# gst: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd175', 'online_seller', 'A', 'home', 'ഓൺലൈൻ കച്ചവടത്തിന് \nGST നിർബന്ധമാണോ? \nപുതിയ മാറ്റം ഇതാ', [('A', 'wide', 'അരുണേ, കേരളത്തിനകത്ത് മാത്രം മീഷോ വഴി വിൽക്കാൻ GST വേണോ?'), ('V', 'V', 'സ്നേഹേ, ലിമിറ്റിന് താഴെയാണെങ്കിൽ ഇപ്പോൾ നിർബന്ധമില്ല.'), ('A', 'A', 'അപ്പോൾ പാൻ കാർഡ് മാത്രം മതിയോ?'), ('V', 'wide', 'അതെ, പാൻ ഉപയോഗിച്ച് എൻറോൾമെന്റ് ഐഡി എടുത്താൽ മതി.')],
 'നിയമങ്ങൾ മാറുന്നു \nശ്രദ്ധിച്ചു തുടങ്ങാം', topics.CTAS['gst'][0], theme='new',
 cap_ml='ഓൺലൈൻ കച്ചവടം തുടങ്ങുന്നവർക്ക് ഒരു സന്തോഷവാർത്ത. കേരളത്തിനകത്ത് മാത്രമാണ് വിൽപ്പനയെങ്കിൽ പുതിയ ഇളവുകൾ ലഭ്യമാണ്. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ ഇതിന് അനുയോജ്യമാണോ?',
 cap_en='New GST relaxation for online sellers. If you sell only within Kerala and stay below the limit, a PAN-based enrollment might be enough. Is your business eligible?',
 cap_mg='Online kachavadam thudangunnavarkku oru santhoshavaartha. Kerala-thinakathu mathramanu vilpanayenkil puthiya ilavukal labhyamanu. Ningalude business plan ithinu anuyojyamano?')

duo('gd178', 'nri_business', 'B', 'hospital', 'ഗൾഫിൽ ഇരുന്നു \nനാട്ടിലെ ബിസിനസ്: \nGST വേണോ?', [('A', 'wide', 'ജോസഫേ, നാട്ടിൽ ഒരു ട്രേഡിംഗ് ബിസിനസ് തുടങ്ങുകയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ടേൺഓവർ 40 ലക്ഷം കടക്കാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഇല്ല, പക്ഷേ തുടക്കത്തിലേ GST എടുക്കണോ?'), ('V', 'wide', 'നിർബന്ധമില്ല, പക്ഷേ B2B ക്ലയന്റ്സ് ചോദിച്ചേക്കാം.')],
 'ആവശ്യം അറിഞ്ഞു \nരജിസ്റ്റർ ചെയ്യാം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='പ്രവാസികൾ നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ GST എപ്പോൾ എടുക്കണം? ലിമിറ്റ് കടന്നാലോ അന്തർസംസ്ഥാന കച്ചവടം ഉണ്ടെങ്കിലോ മാത്രം മതി. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='When should NRIs register for GST for their Kerala business? It depends on your turnover and nature of trade. Do you have a business plan ready?',
 cap_mg='Pravasikal nattil business thudangumpol GST eppol edukkanam? Limit kadannalo antharsamsthana kachavadam undenkiloo mathram mathi. Ningalude samshayangal comment cheyuu.')

duo('gd179', 'new_company', 'B', 'library', 'GST അപേക്ഷയിൽ \nചോദ്യങ്ങൾ വന്നാൽ \nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'അനൂപേ, അപേക്ഷ നൽകി, ഇപ്പോൾ നോട്ടീസ് വന്നിരിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, REG-03 ഫോമിൽ ചോദിച്ച കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.'), ('A', 'A', 'ഇതിൽ എന്തൊക്കെ മാറ്റാൻ സാധിക്കും?'), ('V', 'wide', 'രേഖകൾ നൽകാം, പക്ഷേ പാൻ മാറ്റാൻ കഴിയില്ല.')],
 'ഏഴ് ദിവസത്തിനുള്ളിൽ \nമറുപടി നൽകണം', topics.CTAS['gst'][1], theme='new',
 cap_ml='GST അപേക്ഷയിൽ നോട്ടീസ് വന്നാൽ പരിഭ്രമിക്കേണ്ട. 7 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ കൃത്യമായ മറുപടി REG-04 വഴി നൽകണം. കൂടുതൽ വിവരങ്ങൾക്കായി താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Got a notice for your GST application? You have 7 working days to reply via FORM REG-04. Do you need help understanding the query?',
 cap_mg='GST apekshayil notice vannal paribhramikkenda. 7 pravruthi divasathinu-llil krithyamaya marupadi REG-04 vazhi nalkanam. Kooduthal vivarangalkkayi thazhe comment cheyuu.')

duo('gt181', 'trader', 'B', 'classroom', '3 കാര്യം: \nGST എടുക്കും മുൻപ് \nഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ആദർശേ, ആദ്യം നിങ്ങളുടെ ടേൺഓവർ ലിമിറ്റ് പരിശോധിക്കൂ.'), ('V', 'V', 'നിമ്മീ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ കയ്യിൽ കരുതുക.'), ('A', 'A', 'ബാങ്ക് രേഖകളും പാൻ കാർഡും നിർബന്ധമാണ്.'), ('V', 'wide', 'എല്ലാ മാസവും റിട്ടേൺ വേണമെന്ന് മറക്കരുത്.')],
 'തുടങ്ങും മുൻപേ \nതയ്യാറെടുക്കാം', topics.CTAS['gst'][1], theme='tip',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് GST എടുക്കുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. രേഖകൾ കൃത്യമാണോ എന്ന് ഉറപ്പുവരുത്തുക. കൂടുതൽ അറിയാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to check before applying for GST registration. Ensure your documents like registered rent agreement and bank proofs are ready. Comment LIMIT to know more.',
 cap_mg='Puthiya business thudangunnavarkku GST edukkunnathinu munpu arinjirikkenda 3 pradhana karyangal. Rekhakal krithyamano ennu urappuvaruthuka. Kooduthal ariyan LIMIT ennu comment cheyuu.')

