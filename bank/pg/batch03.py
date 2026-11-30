# pg batch 03 (30 Nov): 3D duo reels on CURRICULUM pg angles 1, 4, 5, 7, 8 (explainers for KYC, CKYC, CIN, UBO, MOA / AOA). Max 6 lines, painful moment or myth first.
# Facts only from topics.FACTS_PG. Never a gateway name, its fees, a recommendation or a promise of activation. Names, sectors, towns invented.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_GATEWAY, CTA_PAYMENT = topics.CTA_GATEWAY, topics.CTA_PAYMENT

# explainer (glossary KYC, PMLA): "KYC" said ten times by the gateway, never explained
duo("pgd010", "online_seller_pg", "B", "mobileshop", "\"KYC പെൻഡിംഗ്\"\nഎന്ന് മെയിൽ.\nKYC എന്നാൽ എന്താ?", [
 ("A", "wide", "ഫഹദേ, ഗേറ്റ്‌വേയിൽ നിന്ന് മെയിൽ: KYC പെൻഡിംഗ്. എനിക്ക് KYC എന്താണെന്ന് പോലും അറിയില്ല."),
 ("V", "V", "ഹന്നേ, നിങ്ങൾ ആരാണ്, ബിസിനസ് എന്താണ് എന്ന് അവർ പരിശോധിക്കുന്നതാണ് KYC. പേരും രേഖയും ബാങ്കും."),
 ("A", "A", "എന്നെ മാത്രം സംശയിച്ചിട്ടാണോ?"),
 ("V", "V", "അല്ല. RBI നിയമവും PMLA എന്ന കള്ളപ്പണ നിയമവും കാരണം ഇന്ത്യയിലെ എല്ലാ ഗേറ്റ്‌വേയും ഇത് ചെയ്യണം."),
 ("A", "wide", "അപ്പോ ഏത് ഗേറ്റ്‌വേ എടുത്താലും ഇത് ഉണ്ടാകും. രേഖ നേരത്തെ ഒരുക്കാം."),
 ("V", "wide", "KYC സംശയമല്ല, നിയമമാണ്.")],
 "KYC സംശയമല്ല,\nനിയമമാണ്", CTA_GATEWAY, theme="faq",
 cap_ml="KYC എന്നാൽ ഗേറ്റ്‌വേ നിങ്ങളുടെ ബിസിനസ് വിവരങ്ങൾ പരിശോധിക്കുന്നത്. RBI നിയമവും PMLA (കള്ളപ്പണം തടയൽ നിയമം) കാരണം ലൈവ് പേയ്മെന്റിന് മുമ്പ് എല്ലാ ഗേറ്റ്‌വേയും ഇത് ചെയ്യും. നിങ്ങൾക്ക് KYC മെയിൽ വന്നിട്ടുണ്ടോ?",
 cap_en="What is KYC? It is the gateway's check of who you are and what your business is: name, documents and bank details. Every payment gateway in India runs it before live payments because of RBI rules and PMLA (the anti-money-laundering law). Got a 'KYC pending' mail?",
 cap_mg="KYC ennaal gateway ningalude business vivarangal parishodhikkunnathu. RBI niyamavum PMLA (kallappanam thadayal niyamam) kaaranam live payment-inu mumbu ella gateway-um ithu cheyyum. Ningalkku KYC mail vannittundo?")

# explainer (glossary CKYC): one founder's activation moved quicker, the other did a video call; existing CKYC records
duo("pgd011", "service_pro_pg", "A", "gym", "അവന് വേഗം കിട്ടി.\nഎനിക്ക് വീഡിയോ\nകോൾ. എന്തുകൊണ്ട്?", [
 ("A", "wide", "ജസ്റ്റിനേ, എന്റെ കൂട്ടുകാരിക്ക് ഗേറ്റ്‌വേ വേഗം ലൈവ് ആയി. എനിക്ക് വീഡിയോ KYC ചെയ്യണമെന്ന്."),
 ("V", "V", "റിയേ, അവൾക്ക് മുമ്പേ CKYC രേഖ ഉണ്ടായിരുന്നിരിക്കും. സെൻട്രൽ KYC, അതായത് ഒരിക്കൽ ചെയ്ത KYC-യുടെ പൊതു രേഖ."),
 ("A", "A", "അത് ഇല്ലെങ്കിൽ?"),
 ("V", "V", "അപ്പോ വീഡിയോ KYC. അതൊരു ശിക്ഷയല്ല, സാധാരണ വഴിയാണ്. പേരും രേഖയും ഒത്തുവന്നാൽ മതി."),
 ("A", "wide", "അപ്പോ വീഡിയോ കോളിന് ഒറിജിനൽ രേഖ കയ്യിൽ വെക്കാം."),
 ("V", "wide", "വഴി വേറെയാകാം, രേഖ ഒന്നുതന്നെ.")],
 "വഴി വേറെയാകാം,\nരേഖ ഒന്നുതന്നെ", CTA_GATEWAY, theme="faq",
 cap_ml="CKYC (സെൻട്രൽ KYC) എന്നാൽ മുമ്പ് ചെയ്ത KYC-യുടെ പൊതു രേഖ. അത് ഉണ്ടെങ്കിൽ ഗേറ്റ്‌വേ ആക്ടിവേഷൻ വേഗത്തിലാകാം, ഇല്ലെങ്കിൽ വീഡിയോ KYC. നിങ്ങൾക്ക് വീഡിയോ KYC ചെയ്യേണ്ടി വന്നോ?",
 cap_en="Why did a friend's gateway go live quickly while you were asked for video KYC? An existing CKYC (Central KYC) record can make activation faster; without one, video KYC is the normal route, not a penalty. Did you have to do video KYC?",
 cap_mg="CKYC (central KYC) ennaal mumbu cheytha KYC-yude pothu rekha. Athu undenkil gateway activation vegathilaakaam, illenkil video KYC. Ningalkku video KYC cheyyendi vanno?")

# faq (angle 4): a company founder sent PAN and certificate; the gateway now also asks MOA and AOA (asked from Jan 2026)
duo("pgd012", "new_company_pg", "B", "textile", "PAN അയച്ചു.\nസർട്ടിഫിക്കറ്റ് അയച്ചു.\n\"ഇനി MOA, AOA\"", [
 ("A", "wide", "പ്രകാശേട്ടാ, കമ്പനി PAN-ഉം രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റും അയച്ചു. ഇപ്പോൾ ഗേറ്റ്‌വേ MOA-യും AOA-യും ചോദിക്കുന്നു."),
 ("V", "V", "രമ്യേ, 2026 ജനുവരി മുതൽ പുതുതായി ചോദിക്കുന്നതാണ് അത്. MOA കമ്പനി എന്ത് ചെയ്യും എന്ന് പറയുന്ന രേഖ."),
 ("A", "A", "AOA-യോ?"),
 ("V", "V", "കമ്പനിയുടെ ഉള്ളിലെ നിയമങ്ങൾ: ഷെയർ, ഡയറക്ടർമാർ, മീറ്റിംഗ്. രണ്ടും രജിസ്ട്രേഷൻ സമയത്ത് ഉണ്ടാക്കിയതാണ്."),
 ("A", "wide", "അപ്പോ അത് തിരഞ്ഞ് കമ്പനി ഫോൾഡറിൽ വെക്കാം. അടുത്ത തവണ ഒന്നിച്ച് അയക്കാം."),
 ("V", "wide", "കമ്പനിയുടെ ഗേറ്റ്‌വേയ്ക്ക്, കമ്പനിയുടെ മുഴുവൻ രേഖ.")],
 "കമ്പനിയുടെ ഗേറ്റ്‌വേയ്ക്ക്,\nമുഴുവൻ രേഖ", CTA_PAYMENT, theme="faq",
 cap_ml="2026 ജനുവരി മുതൽ കമ്പനികളോട് ഗേറ്റ്‌വേ MOA-യും (കമ്പനി എന്ത് ചെയ്യും എന്ന രേഖ) AOA-യും (ഉള്ളിലെ നിയമങ്ങൾ) ചോദിക്കുന്നു. PAN, CIN, ബോർഡ് തീരുമാനം എന്നിവയ്‌ക്കൊപ്പം ഒരുക്കി വെക്കുക. നിങ്ങളുടെ MOA എവിടെയുണ്ട്?",
 cap_en="She sent the company PAN and incorporation certificate, then the gateway asked for the MOA and AOA, newly asked from January 2026. The MOA says what the company may do; the AOA holds its internal rules. Keep both with the PAN, CIN and board resolution. Where is your MOA?",
 cap_mg="2026 January muthal companykalodu gateway MOA-yum (company enthu cheyyum enna rekha) AOA-yum (ullile niyamangal) chodikkunnu. PAN, CIN, board theerumaanam ennivaykkoppam orukki vekkuka. Ningalude MOA evideyundu?")

# explainer (glossary UBO): "what is this owner declaration?" - holders above 10% are named
duo("pgd013", "new_company_pg", "A", "cafe", "\"UBO ഡിക്ലറേഷൻ\"\nഫോമിൽ ഒരു കോളം.\nഅതെന്താ?", [
 ("A", "wide", "റോഷാ, ഗേറ്റ്‌വേ ഫോമിൽ UBO ഡിക്ലറേഷൻ എന്നൊരു കോളം. ഞാൻ അത് ഒഴിച്ചിട്ടു."),
 ("V", "V", "ആൽവിനേ, UBO എന്നാൽ കമ്പനിയുടെ ശരിക്കുള്ള ഉടമകൾ. 10 ശതമാനത്തിൽ കൂടുതൽ ഷെയർ ഉള്ളവരുടെ വിവരം അവർക്ക് വേണം."),
 ("A", "A", "നമ്മുടെ ഷെയർ എനിക്കും നിനക്കും അമ്മാവനും ആണ്. അമ്മാവനും പെടുമോ?"),
 ("V", "V", "10 ശതമാനത്തിൽ കൂടുതൽ ആണെങ്കിൽ പെടും. ഷെയർ രേഖ നോക്കി എല്ലാവരെയും ചേർക്കണം."),
 ("A", "wide", "ഒഴിച്ചിട്ട കോളം അപേക്ഷ വൈകിക്കും. ഇന്ന് തന്നെ പൂരിപ്പിക്കാം."),
 ("V", "wide", "ഷെയർ ഉള്ളവരെല്ലാം ഫോമിലും വേണം.")],
 "ഷെയർ ഉള്ളവരെല്ലാം\nഫോമിലും വേണം", CTA_PAYMENT, theme="new",
 cap_ml="UBO (ശരിക്കുള്ള ഉടമ) ഡിക്ലറേഷൻ: കമ്പനിയിൽ 10 ശതമാനത്തിൽ കൂടുതൽ ഷെയർ ഉള്ളവരുടെ വിവരം ഗേറ്റ്‌വേ KYC-യിൽ ചോദിക്കും. ഷെയർ രേഖ നോക്കി എല്ലാവരെയും ചേർക്കുക. നിങ്ങളുടെ കമ്പനിയിൽ എത്ര UBO ഉണ്ട്?",
 cap_en="A column on the gateway form said 'UBO declaration' and was left blank. UBO means ultimate beneficial owner: gateways ask for details of everyone holding more than 10% of the company. Check the share records and include them all. How many UBOs does your company have?",
 cap_mg="UBO (sherikkulla udama) declaration: company-il 10 shathamaanathil kooduthal share ullavarude vivaram gateway KYC-yil chodikkum. Share rekha nokki ellaavareyum cherkkuka. Ningalude company-il ethra UBO undu?")

# explainer (glossary CIN): the form asks the CIN; the founder typed the GST number
duo("pgd014", "new_company_pg", "B", "photocopy", "\"CIN\" ചോദിച്ചു.\nകൊടുത്തത്\nGST നമ്പർ", [
 ("A", "wide", "ഉണ്ണീ, ഗേറ്റ്‌വേ ഫോമിൽ CIN ചോദിച്ചു. ഞാൻ നമ്മുടെ GST നമ്പർ ഇട്ടു. അത് തെറ്റാണെന്ന് പറഞ്ഞു."),
 ("V", "V", "അശ്വതീ, CIN വേറെയാ. കോർപ്പറേറ്റ് ഐഡന്റിറ്റി നമ്പർ, അതായത് കമ്പനിയുടെ രജിസ്ട്രേഷൻ നമ്പർ."),
 ("A", "A", "അത് എവിടെ കാണും?"),
 ("V", "V", "കമ്പനി രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റിൽ. GST നമ്പർ ടാക്സിന്, CIN കമ്പനിയുടെ ജനന രേഖയ്ക്ക്."),
 ("A", "wide", "ഓരോ നമ്പറും എന്തിനാണെന്ന് ഒരു പേപ്പറിൽ എഴുതി വെക്കാം."),
 ("V", "wide", "ഓരോ കോളത്തിനും, അതിന്റെ നമ്പർ.")],
 "ഓരോ കോളത്തിനും,\nഅതിന്റെ നമ്പർ", CTA_PAYMENT, theme="faq",
 cap_ml="CIN (കോർപ്പറേറ്റ് ഐഡന്റിറ്റി നമ്പർ) എന്നാൽ കമ്പനിയുടെ രജിസ്ട്രേഷൻ നമ്പർ, രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റിൽ കാണാം. GST നമ്പർ വേറെ. ഗേറ്റ്‌വേ ഫോമിൽ ഓരോ കോളത്തിനും ശരിയായ നമ്പർ കൊടുക്കുക. നിങ്ങളുടെ CIN അറിയാമോ?",
 cap_en="The gateway form asked for the CIN and she typed the GST number. CIN is the Corporate Identity Number, the company's registration number, printed on the incorporation certificate; the GST number is for tax. Do you know your company's CIN?",
 cap_mg="CIN (corporate identity number) ennaal company-yude registration number, registration certificate-il kaanaam. GST number vere. Gateway form-il oro column-inum sheriyaaya number kodukkuka. Ningalude CIN ariyaamo?")

# crm-style (angle 8, invented): an app still being tested; the gateway form asks for the app's details anyway
duo("pgd015", "app_founder_pg", "A", "hostel", "ആപ്പ് ഇപ്പോഴും\nടെസ്റ്റിംഗിൽ.\nഗേറ്റ്‌വേ ചോദിച്ചു: ലിങ്ക്?", [
 ("A", "wide", "സഞ്ജു, നമ്മുടെ ആപ്പ് ഇപ്പോഴും ടെസ്റ്റിംഗിൽ ആണ്. പക്ഷേ ഗേറ്റ്‌വേ ഫോമിൽ ആപ്പിന്റെ വിവരം ചോദിക്കുന്നു."),
 ("V", "V", "അലീനേ, ഗേറ്റ്‌വേകൾ സാധാരണ വെബ്സൈറ്റിന്റെയോ ആപ്പിന്റെയോ വിവരം ചോദിക്കും. എന്ത് വിൽക്കുന്നു എന്ന് അവർക്ക് കാണണം."),
 ("A", "A", "പോളിസി പേജ് ഒക്കെ ഇനി എഴുതണോ?"),
 ("V", "V", "ചില വലിയ ഗേറ്റ്‌വേകൾ തുടക്കത്തിൽ അത് ഇപ്പോൾ ചോദിക്കാറില്ല. പക്ഷേ എന്ത് സേവനം, ആർക്ക് എന്ന് വ്യക്തമായി കാണിക്കണം."),
 ("A", "wide", "അപ്പോ ആപ്പ് എന്ത് ചെയ്യും എന്ന് കാണിക്കുന്ന ഒരു ചെറിയ പേജ് ആദ്യം."),
 ("V", "wide", "ആപ്പ് പണിയിലാണെങ്കിലും, ബിസിനസ് വ്യക്തമാകണം.")],
 "ആപ്പ് പണിയിലാണെങ്കിലും,\nബിസിനസ് വ്യക്തമാകണം", CTA_GATEWAY, theme="crm",
 cap_ml="ആപ്പ് ടെസ്റ്റിംഗിൽ ആണെങ്കിലും ഗേറ്റ്‌വേ സാധാരണ വെബ്സൈറ്റിന്റെയോ ആപ്പിന്റെയോ വിവരം ചോദിക്കും. എന്ത് സേവനം, ആർക്ക് എന്ന് വ്യക്തമായി കാണിക്കുന്ന ഒരു ചെറിയ പേജ് ആദ്യം ഒരുക്കുക. നിങ്ങളുടെ ആപ്പ് ഇപ്പോൾ ഏത് ഘട്ടത്തിലാണ്?",
 cap_en="The app was still in testing when the gateway form asked for its details. Gateways commonly ask for website or app details to see what you sell; some major gateways no longer need policy pages at onboarding, but your service should be clear. What stage is your app at?",
 cap_mg="App testing-il aanenkilum gateway saadhaarana website-inteyo app-inteyo vivaram chodikkum. Enthu sevanam, aarkku ennu vyakthamaayi kaanikkunna oru cheriya page aadyam orukkuka. Ningalude app ippol ethu ghattathilaanu?")
