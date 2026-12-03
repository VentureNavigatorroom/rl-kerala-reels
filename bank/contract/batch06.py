# contract batch 06 (4 Dec): SHORT format (3 Dec rule: 4 dialogue lines). CURRICULUM contract angles with the fewest ids, in new
# situations: 6 (registration of a long lease), 10 (franchise royalty and territory), 9 (consultant agreement, not an appointment
# letter), 11 (liability limits). Facts only from topics.FACTS_CONTRACT, FACTS_CLAUSE and FACTS_STAFF. General information, not legal
# advice; never promise a dispute outcome or recovery; no stamp duty amounts, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR

# faq (angle 6): a dental clinic spends on the interior before checking whether its 15-year lease must be registered
duo("kcd021", "vendor_deal", "A", "hospital", "ക്ലിനിക്കിന് ലക്ഷങ്ങളുടെ\nഇന്റീരിയർ. ലീസ്\nവെറും സ്റ്റാമ്പ് പേപ്പറിൽ", [
 ("A","wide","ബേസിലേ, ക്ലിനിക്കിന് 15 വർഷത്തെ ലീസ്. ഒപ്പിട്ടു, രജിസ്റ്റർ ചെയ്തില്ല. ഇന്റീരിയർ നാളെ."),
 ("V","V","ദേവികേ, ഒരു നിശ്ചിത കാലത്തിൽ കൂടിയ ലീസ് രജിസ്റ്റർ ചെയ്യണം. സ്റ്റാമ്പ് മാത്രം പോരാ."),
 ("A","A","അപ്പോ പണി തുടങ്ങും മുമ്പ് ഒരു വക്കീലിനെ കാണിച്ച് രജിസ്ട്രേഷൻ ഉറപ്പാക്കാം."),
 ("V","wide","ചുമരിന് മുമ്പ് കരാർ ഉറപ്പിക്ക്.")],
 "ചുമരിന് മുമ്പ്\nകരാർ ഉറപ്പിക്ക്", CTA_CONTRACT, theme="faq", names=("ദേവിക", "ബേസിൽ"),
 cap_ml="കേരളത്തിൽ കരാറുകൾക്ക് കേരള സ്റ്റാമ്പ് ആക്ട്, 1959 ബാധകം; അതിനൊപ്പം ഒരു നിശ്ചിത കാലത്തിൽ കൂടുതലുള്ള ലീസ് പോലുള്ള ചില രേഖകൾ രജിസ്റ്റർ ചെയ്യുകയും വേണം. ഇന്റീരിയറിന് പണം ഇറക്കും മുമ്പ് ലീസ് ഒരു വക്കീലിനെ കാണിക്കുക. ഇത് പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ലീസ് എത്ര വർഷത്തേക്കാണ്?",
 cap_en="In Kerala, agreements fall under the Kerala Stamp Act, 1959, and some documents, such as leases above a certain term, must also be registered. Show your lease to a lawyer before you spend on the interior. This is general information, not legal advice. How long is your lease?",
 cap_mg="Keralathil karaarukalkku Kerala Stamp Act, 1959 baadhakam; athinoppam oru nishchitha kaalathil kooduthalulla lease polulla chila rekhakal register cheyyukayum venam. Interior-inu panam irakkum mumbu lease oru vakkeeline kaanikkuka. Ithu pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude lease ethra varshathekkaanu?")

# faq (angle 10): a smoothie franchise inside a gym; no territory written, royalty on gross sales
duo("kcd022", "client_deal", "B", "gym", "500 മീറ്റർ അപ്പുറം\nഅതേ ബ്രാൻഡിന്റെ\nരണ്ടാം ഔട്ട്ലെറ്റ്?", [
 ("A","wide","അനന്തൂ, സ്മൂത്തി ഫ്രാഞ്ചൈസി എടുക്കുന്നു. 500 മീറ്റർ അപ്പുറം അവരുടെ വേറെ ഔട്ട്ലെറ്റ്?"),
 ("V","V","അമ്മൂ, നിനക്ക് മാത്രമുള്ള പ്രദേശം, ടെറിട്ടറി, കരാറിലുണ്ടോ? ഇല്ലെങ്കിൽ ഒന്നും തടയില്ല."),
 ("A","A","ഇല്ല. റോയൽറ്റിയും ലാഭത്തിലല്ല, മൊത്ത വിൽപ്പനയിൽ. ഒപ്പിടും മുമ്പ് രണ്ടും ചോദിക്കാം."),
 ("V","wide","ബ്രാൻഡ് അവരുടേത്, കണക്ക് നിന്റേത്.")],
 "ബ്രാൻഡ് അവരുടേത്,\nകണക്ക് നിന്റേത്", CTA_CONTRACT, theme="faq", names=("അമ്മു", "അനന്തു"),
 cap_ml="ഫ്രാഞ്ചൈസി കരാറിൽ ഒപ്പിടും മുമ്പ് രണ്ട് കാര്യം നോക്കുക: റോയൽറ്റി ലാഭത്തിലാണോ മൊത്ത വിൽപ്പനയിലാണോ (മൊത്ത വിൽപ്പനയിലെങ്കിൽ നഷ്ടമുള്ള മാസവും കൊടുക്കണം), നിങ്ങൾക്ക് മാത്രമുള്ള പ്രദേശം (ടെറിട്ടറി) എഴുതിയിട്ടുണ്ടോ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങൾ ഫ്രാഞ്ചൈസി എടുക്കാൻ ആലോചിക്കുന്നുണ്ടോ?",
 cap_en="Before signing a franchise agreement, check two things: is the royalty on profit or on gross sales (on gross sales you pay even in a loss-making month), and is there a territory that is yours alone? This is general information, not legal advice. Are you thinking of taking a franchise?",
 cap_mg="Franchise karaaril oppidum mumbu randu kaaryam nokkuka: royalty laabhathilaano mottha vilppanayilaano (mottha vilppanayilenkil nashtamulla maasavum kodukkanam), ningalkku maathramulla pradesham (territory) ezhuthiyittundo. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningal franchise edukkaan aalochikkunnundo?")

# new (angle 9): a freelance app tester gets the staff appointment letter instead of a consultant agreement
duo("kcd023", "staff_contract", "A", "office", "ഫ്രീലാൻസ് ടെസ്റ്റർക്ക്\nസ്റ്റാഫിന്റെ\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ", [
 ("A","wide","ജോർജേ, ഫ്രീലാൻസ് ടെസ്റ്റർക്ക് സ്റ്റാഫിന്റെ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്തു. പോരേ?"),
 ("V","V","ഷെറിനേ, ഫ്രീലാൻസർക്ക് കൺസൾട്ടന്റ് കരാർ വേണം: ജോലിയുടെ പരിധി, പണം, ചെയ്ത ജോലി ആരുടേത്."),
 ("A","A","അവൻ ഞങ്ങളുടെ ആപ്പ് മുഴുവൻ കാണും. രഹസ്യം സൂക്ഷിക്കാനുള്ള വരിയും ചേർക്കാം."),
 ("V","wide","സ്റ്റാഫിന് ലെറ്റർ, ഫ്രീലാൻസർക്ക് കരാർ.")],
 "സ്റ്റാഫിന് ലെറ്റർ,\nഫ്രീലാൻസർക്ക് കരാർ", CTA_CONTRACT, theme="new", names=("ഷെറിൻ", "ജോർജ്"),
 cap_ml="ഫ്രീലാൻസർക്കും കൺസൾട്ടന്റിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അല്ല, പ്രത്യേക കൺസൾട്ടന്റ് കരാർ വേണം: ജോലിയുടെ പരിധി, പണം കൊടുക്കുന്ന രീതി, ചെയ്ത ജോലിയുടെ ഐപി (ഉടമസ്ഥാവകാശം) കമ്പനിക്ക്, രഹസ്യം സൂക്ഷിക്കൽ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ഫ്രീലാൻസർമാർക്ക് കരാർ ഉണ്ടോ?",
 cap_en="Freelancers and consultants need a separate consultant agreement, not an appointment letter: scope of work, payment terms, IP (ownership) of the work assigned to the company, and confidentiality. This is general information, not legal advice. Do your freelancers have one?",
 cap_mg="Freelancer-kkum consultant-inum appointment letter alla, prathyeka consultant karaar venam: joliyude paridhi, panam kodukkunna reethi, cheytha joliyude IP (udamasthaavakaasham) company-kku, rahasyam sookshikkal. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude freelancer-maarkku karaar undo?")

# new (angle 11): a CCTV installer is asked to sign "responsible for every loss" for a jewellery shop
duo("kcd024", "freelance_service", "B", "classroom", "\"എന്ത് നഷ്ടം വന്നാലും\nനിങ്ങൾ\" എന്ന്\nഒരു വരി", [
 ("A","wide","ശരത്തേ, ജ്വല്ലറി സിസിടിവി കരാറിൽ ഒരു വരി: കടയ്ക്ക് എന്ത് നഷ്ടം വന്നാലും ഉത്തരവാദി ഞാൻ."),
 ("V","V","കാവ്യേ, അത് പരിധിയില്ലാത്ത ബാധ്യത. സാധാരണ കരാർ തുക വരെ പരിധി, പരോക്ഷ നഷ്ടം ഒഴിവാക്കും."),
 ("A","A","അപ്പോ ഒപ്പിടും മുമ്പ് ആ വരി മാറ്റാൻ ചോദിക്കാം."),
 ("V","wide","ക്യാമറയ്ക്ക് നീ, കള്ളന് നീയല്ല.")],
 "ക്യാമറയ്ക്ക് നീ,\nകള്ളന് നീയല്ല", CTA_CONTRACT, theme="new", names=("കാവ്യ", "ശരത്"),
 cap_ml="'എന്ത് നഷ്ടം വന്നാലും നിങ്ങൾ ഉത്തരവാദി' എന്ന പരിധിയില്ലാത്ത ബാധ്യത ചെറിയ ബിസിനസിനെ മുക്കാം. സാധാരണ ബാധ്യതയ്ക്ക് പരിധി വെക്കും (മിക്കപ്പോഴും ആ കരാറിൽ കിട്ടിയ തുക വരെ), പരോക്ഷ നഷ്ടം ഒഴിവാക്കും. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ ഈ വരി ഉണ്ടോ?",
 cap_en="An unlimited liability line such as 'you are responsible for any loss' can sink a small business. Liability is usually capped (often to the amount paid under that contract) and indirect losses are excluded. This is general information, not legal advice. Does your contract have this line?",
 cap_mg="'Enthu nashtam vannaalum ningal uttharavaadi' enna paridhiyillaattha baadhyatha cheriya business-ine mukkaam. Saadhaarana baadhyathaykku paridhi vekkum (mikkappozhum aa karaaril kittiya thuka vare), paroksha nashtam ozhivaakkum. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude karaaril ee vari undo?")
