# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd177', 'cloud_kitchen', 'B', 'office', 'കിച്ചണിലെ വെള്ളം\nപരിശോധിച്ചില്ലെങ്കിൽ?', [('A', 'wide', 'രാഹുലേ, വെള്ളത്തിന്റെ പരിശോധന എപ്പോഴാ നടത്തിയത്?'), ('V', 'V', 'നേഹ, മുനിസിപ്പൽ വെള്ളമല്ലേ, പിന്നെ എന്ത് പരിശോധന?'), ('A', 'A', 'ബില്ല് വെച്ചില്ലെങ്കിൽ ഐ.എസ്. 10500 പ്രകാരം വർഷത്തിലൊരിക്കൽ വേണം.'), ('V', 'wide', 'ഭക്ഷ്യ സുരക്ഷാ നിയമത്തിൽ ഇത് നിർബന്ധമാണ്.')],
 'വെള്ളത്തിന്റെ പരിശോധന\nവർഷത്തിലൊരിക്കൽ വേണം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഭക്ഷ്യ നിർമ്മാണ യൂണിറ്റുകളിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിന്റെ പരിശോധന എക്സ്പ്ലെയിൻ ചെയ്യുന്നു. മുനിസിപ്പൽ സപ്ലൈ അല്ലെങ്കിൽ ഐ.എസ്. 10500 പ്രകാരമുള്ള പരിശോധന നിർബന്ധമാണ്.\nനിങ്ങളുടെ കിച്ചണിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Explaining water testing requirements for food businesses. Municipal supply or yearly IS 10500 testing is mandatory.\nDo you check this in your kitchen?',
 cap_mg='Food businessil water testing eppozhum sradhikkuka. Municipal supply allel yearly IS 10500 testing vendathanu.\nNingal ithu sradhikkunundo?')

duo('fsd178', 'packaged_food', 'B', 'library', 'പാക്കറ്റിൽ വെജ് സിംബൽ\nവെച്ചില്ലെങ്കിൽ?', [('A', 'wide', 'അനൂപേ, പച്ചക്കറി ചിഹ്നം പാക്കറ്റിൽ കണ്ടില്ലല്ലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് വേണമെന്നുണ്ടോ, പിന്നെ പുറത്തെ ലേബൽ മതിയാവില്ലേ?'), ('A', 'A', 'മുൻപാനലിൽ പച്ചയോ തവിട്ടോ ആയ വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ചിഹ്നം വേണം.'), ('V', 'wide', 'ഇത് പാക്കേജ്ഡ് ഭക്ഷണങ്ങൾക്ക് നിയമമാണ്.')],
 'പാക്കേജ്ഡ് ഫുഡിൽ\nചിഹ്നം നിർബന്ധം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്കേജ്ഡ് ഭക്ഷണങ്ങളിൽ വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ചിഹ്നം നൽകേണ്ടതിന്റെ ആവശ്യകത വ്യക്തമാക്കുന്നു. ഇത് ഫ്രണ്ട് പാനലിൽ തന്നെ ഉണ്ടായിരിക്കണം.\nഈ ചിഹ്നം കൃത്യമായി നൽകിയിട്ടുണ്ടോ?',
 cap_en='Explaining the necessity of veg or non-veg symbols on packaged foods. This must be clearly visible on the front panel.\nDid you check your product labels?',
 cap_mg='Packaged foodil veg or non-veg symbol nalkendathinte avasayakata vyakthamakkunnu. Ithu front panelil thanne undayirikanam.\nInth kootty chinthikkuka?')

duo('fst180', 'home_baker', 'A', 'home', '3 കാര്യം: ലേബലിൽ ചേേർക്കേണ്ട\nവിവരങ്ങൾ', [('A', 'wide', 'അരുണേ, ഹോം മെയ്ഡ് കേക്ക് ബോക്സിൽ എന്തൊക്കെ എഴുതണം?'), ('V', 'V', 'സ്നേഹേ, വിലയും ഫോൺ നമ്പറും മാത്രം പോരെ?'), ('A', 'A', 'ഇഗ്രീഡിയൻസ്, അലർജൻ വിവരം, തീയതി എന്നിവയും വേണം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള ലേബലിംഗ് വളരെ പ്രധാനമാണ്.')],
 'കൃത്യമായ ലേബൽ\nഉപഭോക്താവിന് സുരക്ഷിതം', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='ഹോം മെയ്ഡ് ഫുഡ് ലേബലുകളിൽ ഉൾപ്പെടുത്തേണ്ട പ്രധാന വിവരങ്ങൾ എന്തൊക്കെയാണെന്ന് പരിശോധിക്കുന്നു. ചേരുവകളും തീയതികളും കൃത്യമായി നൽകുക.\nനിങ്ങൾ ഈ വിവരങ്ങൾ നൽകുന്നുണ്ടോ?',
 cap_en='Checking the essential details needed on homemade food labels. Ingredients, allergens, and dates are mandatory.\nDo you include all these?',
 cap_mg='Homemade food labelil ulppadendathu enthellanu. Ingredientsum datesum kootty sradhikkuka.\nNingal ithu cheyyunundo?')

duo('fsd181', 'cafe_owner', 'B', 'classroom', 'കഫേയിൽ ശുചിത്വ റേറ്റിംഗ് വെച്ചോ?', [('A', 'wide', 'ആദർശേ, സ്മൈലി റേറ്റിംഗ് ബോർഡ് എങ്ങനയാ വെക്കുക?'), ('V', 'V', 'നിമ്മീ, അതൊക്കെ തനിയെ വരുന്നതല്ലേ?'), ('A', 'A', 'അംഗീകൃത ഓഡിറ്റ് ഏജൻസി വഴി ഓഡിറ്റ് ചെയ്താണ് റേറ്റിംഗ് എടുക്കേണ്ടത്.'), ('V', 'wide', 'ഇത് രണ്ട് വർഷത്തേക്ക് സാധുവാണ്.')],
 'ഹൈജീൻ റേറ്റിംഗ്\nരണ്ട് വർഷം സാധു', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഹൈജീൻ റേറ്റിംഗ് എടുക്കുന്ന വിധവും അതിന്റെ കാലാവധിയും വ്യക്തമാക്കുന്നു. അംഗീകൃത ഓഡിറ്റ് ഏജൻസി വഴി ഇത് നേടാം.\nനിങ്ങളുടെ കഫേയിൽ ഈ റേറ്റിംഗ് ഉണ്ടോ?',
 cap_en='Explaining hygiene rating process and validity for eateries. Recognised audit agencies conduct this audit.\nDoes your cafe have this rating?',
 cap_mg='Hygiene rating edukkaanaulla vazhiyum kalavadhiyum vyakthamakkunnu. Audit agency vazhi ithu nedam.\nNingalude cafe-il ithu undo?')

duo('fsd182', 'home_baker', 'A', 'metro', 'ഫുഡ് ട്രക്കിന് പുതിയ ലൈസൻസ് വേണോ?', [('A', 'wide', 'കിരണേ, തെരുവ് കച്ചവടത്തിന് ലൈസൻസ് എടുക്കണോ?'), ('V', 'V', 'അഞ്ജലീ, സ്ട്രീറ്റ് വെൻഡേഴ്സ് ആക്ട് പ്രകാരം രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ?'), ('A', 'A', 'അങ്ങനെയാണെങ്കിൽ പ്രത്യേകം രജിസ്ട്രേഷൻ ആവശ്യമില്ല.'), ('V', 'wide', 'എങ്കിലും ശുചിത്വ നിയമങ്ങൾ നിർബന്ധമായും പാലിക്കണം.')],
 'സ്ട്രീറ്റ് വെൻഡേഴ്സ്\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='സ്ട്രീറ്റ് വെൻഡേഴ്സ് ആക്ട് പ്രകാരമുള്ള കടകൾക്ക് വരുന്ന ഇളവുകളെക്കുറിച്ച് വ്യക്തമാക്കുന്നു. ശുചിത്വ നിയമങ്ങൾ എല്ലാവർക്കും ബാധകമാണ്.\nനിങ്ങളുടെ വാഹനം രജിസ്റ്റർ ചെയ്തതാണോ?',
 cap_en='Explaining exemptions for street vendors registered under the Street Vendors Act. Hygiene rules still apply.\nIs your food cart registered?',
 cap_mg='Street vendors actil register cheytha kadaikkulla ilavukal vyakthamakkunnu. Hygiene rules ellarkum badhakam.\nNingal ithu sradhikkunundo?')

duo('fsd183', 'packaged_food', 'B', 'hospital', 'മാനുഫാക്ചറർ അല്ലാത്തവർക്ക് ആനുവൽ\nറിട്ടേണോ?', [('A', 'wide', 'ജോസഫേ, ചെറുകിട റീട്ടെയ്\u200cലേഴ്സ് റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ലൈസൻസ് ഉള്ളവരും ചെയ്യേണ്ടതല്ലേ?'), ('A', 'A', 'ഇല്ല, ലൈസൻസുള്ള നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും മാത്രമാണ് ചെയ്യേണ്ടത്.'), ('V', 'wide', 'റീട്ടെയ്\u200cലേഴ്സിന് ഇപ്പോൾ ഇത് ബാധകമല്ല.')],
 'ഫോം ഡി വൺ\nനിർമ്മാതാക്കൾക്ക് മാത്രം', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ഫോം ഡി വൺ വാർഷിക റിട്ടേൺ ആരെല്ലാം ഫയൽ ചെയ്യണമെന്ന് വ്യക്തമാക്കുന്നു. ലൈസൻസുള്ള നിർമ്മാതാക്കൾക്കും ഇറക്കുമതിക്കാർക്കുമാണ് ഇത് ബാധകം.\nനിങ്ങളുടെ ബിസിനസ്സ് ഈ വിഭാഗത്തിൽ വരുമോ?',
 cap_en='Explaining who needs to file the Form D-1 annual return. Licensed manufacturers and importers must file this.\nDoes your business fall under this category?',
 cap_mg='Form D-1 annual return aarellam file cheyyanamennu vyakthamakkunnu. Licensed manufacturersum importersum aanu ithu cheyyendathu.\nNingalude business ithil varumo?')

