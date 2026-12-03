# gtm batch 05 (3 Dec, 16:17 refill, session A; written in parallel with session B's batch04, its 3 near-duplicates dropped): 5 3D reels, new situations (fairs, partner counter, company buying calendar, launch offer, consent list).
# Facts only from topics.FACTS_GTM. Good practice: no statistics, no promised sales, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("jmd024", "local_shop_gtm", "A", "bakery", "മേളയിൽ സ്റ്റാൾ നിറയെ ആള്.\nഒരാൾ പോലും\nതിരിച്ചു വിളിച്ചില്ല", [
 ("A", "wide", "സാബുവേ, ഫുഡ് മേളയിൽ എന്റെ കേക്ക് സ്റ്റാളിൽ നല്ല തിരക്കായിരുന്നു. പിന്നെ ഒരു ഓർഡറും വന്നില്ല."),
 ("V", "V", "ജിഷേ, രുചിച്ചു നോക്കിയവരുടെ നമ്പർ വാങ്ങിയോ?"),
 ("A", "A", "ഇല്ല, കാർഡ് കൊടുത്തു. അവർ വിളിക്കുമെന്ന് കരുതി."),
 ("V", "V", "അടുത്ത തവണ സമ്മതത്തോടെ നമ്പറും അവർ ചോദിച്ചതും എഴുതി വെക്ക്. ഒരാഴ്ചക്കുള്ളിൽ അവർക്ക് വേണ്ടത് പറഞ്ഞ് ഒരു മെസ്സേജ്."),
 ("A", "wide", "കാർഡ് പോക്കറ്റിൽ പോകും, മെസ്സേജ് ഫോണിൽ നിൽക്കും."),
 ("V", "wide", "മേള തുടക്കം മാത്രം. ഫോളോ-അപ്പാണ് കച്ചവടം.")],
 "മേള തുടക്കം,\nഫോളോ-അപ്പ് കച്ചവടം", topics.CTA_FIRSTSALE, theme="new",
 cap_ml="മേളയിലോ എക്സിബിഷനിലോ സ്റ്റാളിൽ തിരക്കുണ്ടായാലും ഫോളോ-അപ്പ് ഇല്ലെങ്കിൽ ഓർഡർ വരില്ല. സമ്മതത്തോടെ നമ്പറും അവർ ചോദിച്ചതും എഴുതി വെക്കൂ, ഒരാഴ്ചക്കുള്ളിൽ അവർക്ക് വേണ്ടത് പറഞ്ഞ് മെസ്സേജ് അയക്കൂ. നിങ്ങൾ അവസാന മേളയിൽ എത്ര നമ്പർ എടുത്തു?",
 cap_en="A busy stall at a fair or exhibition brings no orders without follow-up. Note numbers (with consent) and what each person asked, then message them within a week about exactly that. How many contacts did you collect at your last fair?",
 cap_mg="Melayilo exhibition-ilo stall-il thirakkundaayaalum follow-up illenkil order varilla. Sammathathode number-um avar chodichathum ezhuthi vekku, oraazhchakkullil avarkku vendathu paranju message ayakku. Ningal avasaana melayil ethra number eduthu?")

duo("jmd025", "d2c_launch", "A", "gym", "ജിമ്മിന്റെ കൗണ്ടറിൽ\nഎന്റെ സ്നാക്ക്.\nകണക്ക് ആരും പറഞ്ഞില്ല", [
 ("A", "wide", "ജസ്റ്റിനേ, എന്റെ ഹെൽത്തി സ്നാക്ക് ബാർ ജിമ്മിന്റെ കൗണ്ടറിൽ വെക്കാമെന്ന് ഉടമ പറഞ്ഞു. നല്ല തുടക്കമല്ലേ?"),
 ("V", "V", "റിയാ, നല്ല ചാനലാണ്. അവരുടെ പങ്ക് എത്ര, പണം എപ്പോൾ, വിൽക്കാത്തത് ആര് എടുക്കും?"),
 ("A", "A", "അതൊന്നും സംസാരിച്ചില്ല."),
 ("V", "V", "ഒരു പേജിൽ എഴുത്: അവരുടെ മാർജിൻ, പണം കിട്ടുന്ന ദിവസം, കാലാവധി കഴിഞ്ഞ സാധനം, എത്ര കാലത്തേക്ക്."),
 ("A", "wide", "അവരുടെ പങ്ക് കഴിഞ്ഞും എനിക്ക് ലാഭം വേണം."),
 ("V", "wide", "പങ്കാളി ചാനൽ, എഴുതിയ കണക്ക്.")],
 "പങ്കാളി ചാനൽ,\nഎഴുതിയ കണക്ക്", topics.CTA_GTM, theme="new",
 cap_ml="ജിം, സലൂൺ, കഫേ പോലെ നിങ്ങളുടെ കസ്റ്റമർമാർ ഇതിനകം പോകുന്ന ഒരു ബിസിനസ് നല്ല ചാനലാകാം. പക്ഷേ ഒരു പേജിൽ എഴുതൂ: അവരുടെ മാർജിൻ, പണം കിട്ടുന്ന ദിവസം, വിൽക്കാത്ത സാധനം, കാലാവധി. അവരുടെ പങ്ക് കഴിഞ്ഞും ലാഭം ഉണ്ടോ എന്ന് നോക്കൂ. നിങ്ങളുടെ പങ്കാളി ആരാകും?",
 cap_en="A business your customers already visit, like a gym, salon or cafe, can be a good channel. Put it on one page: their margin, the day you get paid, who takes unsold stock, and how long the deal runs. Check you still make a profit after their share. Who could your partner be?",
 cap_mg="Gym, salon, cafe pole ningalude customers ithinakam pokunna oru business nalla channel aakaam. Pakshe oru page-il ezhuthu: avarude margin, panam kittunna divasam, vilkkaatha saadhanam, kaalaavadhi. Avarude panku kazhinjum laabham undo ennu nokku. Ningalude pankaali aaraakum?")

duo("jmd026", "b2b_service_gtm", "B", "courier", "ഉത്സവത്തിന് രണ്ടാഴ്ച മുമ്പ്\nകമ്പനികളെ വിളിച്ചു.\nഎല്ലാവരും ഓർഡർ കഴിഞ്ഞു", [
 ("A", "wide", "അരവിന്ദേ, കമ്പനികൾക്ക് ഓണം ഗിഫ്റ്റ് ഹാമ്പർ വിൽക്കാൻ വിളിച്ചു. എല്ലാവരും പറഞ്ഞു: ഓർഡർ കഴിഞ്ഞു."),
 ("V", "V", "ജയേ, അവർ എപ്പോഴാ തീരുമാനിക്കുന്നത് എന്ന് ചോദിച്ചോ?"),
 ("A", "A", "ഇല്ല. ഉത്സവത്തിന് തൊട്ടുമുമ്പല്ലേ എന്ന് വിചാരിച്ചു."),
 ("V", "V", "കമ്പനികൾ നേരത്തെ തീരുമാനിക്കും. ആര് തീരുമാനിക്കുന്നു, എപ്പോൾ എന്ന് ചോദിച്ച് അടുത്ത സീസണിന് മാസങ്ങൾ മുമ്പേ സാമ്പിൾ കാണിക്ക്."),
 ("A", "wide", "അടുത്ത വർഷത്തെ ലിസ്റ്റ് ഇന്ന് തന്നെ തുടങ്ങാം."),
 ("V", "wide", "അവരുടെ കലണ്ടറാണ് നിന്റെ കലണ്ടർ.")],
 "അവരുടെ കലണ്ടർ,\nനിന്റെ കലണ്ടർ", topics.CTA_FIRSTSALE, theme="new",
 cap_ml="കമ്പനികൾക്ക് ഗിഫ്റ്റുകളോ സർവീസോ വിൽക്കുമ്പോൾ അവർ എപ്പോഴാണ് തീരുമാനിക്കുന്നത്, ആരാണ് തീരുമാനിക്കുന്നത് എന്ന് ആദ്യം ചോദിക്കൂ. പലപ്പോഴും തീരുമാനം സീസണിന് വളരെ മുമ്പാണ്. ഇത്തവണ മിസ്സായാൽ അടുത്ത സീസണിന്റെ ലിസ്റ്റ് ഇന്ന് തുടങ്ങൂ. നിങ്ങളുടെ കസ്റ്റമർ എപ്പോഴാണ് തീരുമാനിക്കുന്നത്?",
 cap_en="When you sell gifts or services to companies, first ask when they decide and who decides. Often it's well before the season. If you missed it this time, start next season's list today. When does your customer decide?",
 cap_mg="Companies-nu gifts-o service-o vilkkumpol avar eppozhaanu theerumaanikkunnathu, aaraanu theerumaanikkunnathu ennu aadyam chodikku. Palappozhum theerumaanam season-inu valare mumbaanu. Ithavana miss aayaal aduttha season-inte list innu thudangu. Ningalude customer eppozhaanu theerumaanikkunnathu?")

duo("jmd027", "first_customers", "A", "textile", "ലോഞ്ച് ഓഫർ തീർന്നു.\nകസ്റ്റമർമാരും തീർന്നു", [
 ("A", "wide", "പ്രകാശേ, എന്റെ ഓൺലൈൻ സാരി പേജിൽ ലോഞ്ച് ഓഫർ ഇട്ടപ്പോൾ ഒരുപാട് ഓർഡർ. ഓഫർ തീർന്നപ്പോൾ ആരുമില്ല."),
 ("V", "V", "രമ്യേ, ആ ഓഫറിൽ നിനക്ക് ലാഭം ഉണ്ടായിരുന്നോ?"),
 ("A", "A", "കഷ്ടിച്ച്. ആളുകൾ വരട്ടെ എന്ന് കരുതി."),
 ("V", "V", "ഓഫർ തേടി വന്നവർ ഓഫറിനൊപ്പം പോകും. ഓഫർ ചെലവിന് മുകളിൽ വെക്ക്, അവസാന തീയതി ആദ്യമേ പറ, പിന്നെ ആര് തിരിച്ചു വന്നു എന്ന് നോക്ക്."),
 ("A", "wide", "സാധാരണ നിരക്കിൽ തിരിച്ചു വരുന്നവരാണ് എന്റെ കസ്റ്റമർ."),
 ("V", "wide", "ഓഫർ വാതിലാണ്, ഉൽപ്പന്നമാണ് വീട്.")],
 "ഓഫർ വാതിൽ,\nഉൽപ്പന്നം വീട്", topics.CTA_FIRSTSALE, theme="faq",
 cap_ml="ലോഞ്ച് ഓഫർ ആളുകളെ കൊണ്ടുവരും, പക്ഷേ ഓഫർ തേടി വന്നവർ ഓഫർ തീരുമ്പോൾ പോകാം. ഓഫർ ചെലവിന് മുകളിൽ വെക്കൂ, അവസാന തീയതി ആദ്യമേ പറയൂ, സാധാരണ നിരക്കിൽ ആരൊക്കെ തിരിച്ചു വന്നു എന്ന് എണ്ണൂ. നിങ്ങളുടെ ഓഫറിന് ശേഷം എത്ര പേർ തിരിച്ചു വന്നു?",
 cap_en="A launch offer brings people in, but those who came for the offer may leave when it ends. Keep the offer above your cost, announce the end date up front, and count who comes back at your normal rate. How many came back after your offer?",
 cap_mg="Launch offer aalukale konduvarum, pakshe offer thedi vannavar offer theerumpol pokaam. Offer chelavinu mukalil vekku, avasaana theeyathi aadyame parayu, saadhaarana nirakkil aarokke thirichu vannu ennu ennu. Ningalude offer-inu shesham ethra per thirichu vannu?")

duo("jmd028", "d2c_launch", "B", "kitchen", "മുപ്പത് ഗ്രൂപ്പിൽ ഒരേ മെനു.\nരണ്ട് ഗ്രൂപ്പിൽ നിന്ന്\nപുറത്ത്", [
 ("A", "wide", "രാജേഷേ, എന്റെ ഹോം ഫുഡ് മെനു മുപ്പത് വാട്സ്ആപ്പ് ഗ്രൂപ്പിൽ ഇട്ടു. രണ്ട് ഗ്രൂപ്പിൽ നിന്ന് പുറത്താക്കി."),
 ("V", "V", "ബിന്ദൂ, ആ ഗ്രൂപ്പിലെ ആളുകൾ നിന്റെ മെനു ചോദിച്ചിരുന്നോ?"),
 ("A", "A", "ഇല്ല, ആള് കൂടുതലുള്ള ഗ്രൂപ്പ് നോക്കി ഇട്ടതാ."),
 ("V", "V", "വാങ്ങിയവരോടും ചോദിച്ചവരോടും സമ്മതം ചോദിച്ച് ഒരു ബ്രോഡ്കാസ്റ്റ് ലിസ്റ്റ് ഉണ്ടാക്ക്. ആഴ്ചയിൽ ഒരു ഉപകാരമുള്ള മെസ്സേജ് മതി."),
 ("A", "wide", "ചോദിക്കാത്തവർക്ക് അയച്ചാൽ ശല്യം, ചോദിച്ചവർക്ക് അയച്ചാൽ സഹായം."),
 ("V", "wide", "സമ്മതമുള്ള ലിസ്റ്റ്, സന്തോഷമുള്ള കസ്റ്റമർ.")],
 "സമ്മതമുള്ള\nലിസ്റ്റ്", topics.CTA_GTM, theme="faq",
 cap_ml="ചോദിക്കാത്ത ഗ്രൂപ്പുകളിൽ ഒരേ പോസ്റ്റ് ഇട്ടാൽ ആളുകൾക്ക് ശല്യമാണ്. വാങ്ങിയവരോടും അന്വേഷിച്ചവരോടും സമ്മതം ചോദിച്ച് ഒരു ബ്രോഡ്കാസ്റ്റ് ലിസ്റ്റ് ഉണ്ടാക്കൂ, ആഴ്ചയിൽ ഒരു ഉപകാരമുള്ള മെസ്സേജ് മതി. നിങ്ങളുടെ ലിസ്റ്റിൽ എത്ര പേരുണ്ട്?",
 cap_en="Posting the same menu in groups that never asked for it annoys people. Ask buyers and enquirers for consent and build a broadcast list; one useful message a week is enough. How many people are on your list?",
 cap_mg="Chodikkaattha groups-il ore post ittaal aalukalkku shalyamaanu. Vaangiyavarodum anweshichavarodum sammatham chodichu oru broadcast list undaakku, aazhchayil oru upakaaramulla message mathi. Ningalude list-il ethra perundu?")
