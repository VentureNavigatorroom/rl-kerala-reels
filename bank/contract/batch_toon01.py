# contract toon 01 (30 Nov): 2D story series "ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ", eps 1-4. Facts only from topics.FACTS_CONTRACT. General information, not legal advice; no dispute outcome, no stamp duty amount, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR
SER = "ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ"

toon("kcx01", "client_deal", "A", {"A": "ഡെയ്സി", "B": "അപ്പൂപ്പൻ"}, "\"ഫോണിൽ ഓക്കേ\nപറഞ്ഞല്ലോ,\nഅതുതന്നെ കരാർ!\"", [
 ("A", "അപ്പൂപ്പാ, കല്യാണ ഫോട്ടോ ബുക്കിംഗ് ഫോണിൽ ഓക്കേ ആയി. എഴുതി ഒപ്പിടാനൊന്നും നിൽക്കണ്ടല്ലോ?"),
 ("B", "മോളേ, കരാർ എന്നാൽ രണ്ടുപേർ എന്ത് ചെയ്യും, എപ്പോൾ, എങ്ങനെ എന്ന് സമ്മതിക്കുന്നത്. എഴുതിയാലേ ഓർമ്മ രണ്ടുപേർക്കും ഒന്നാകൂ."),
 ("A", "ക്ലയന്റിനോട് മാത്രമാണോ കരാർ വേണ്ടത്?"),
 ("B", "അല്ല. ക്ലയന്റ്, ആൽബം പ്രിന്റ് ചെയ്യുന്ന സപ്ലയർ, സഹായി, സ്റ്റുഡിയോയുടെ വാടക. ഓരോന്നിനും ഒരു കരാർ."),
 ("A", "അപ്പോ ഇന്നുതന്നെ എന്റെ കരാറുകളുടെ ലിസ്റ്റ് ഉണ്ടാക്കാം.")],
 dict(title="ഒരു ബിസിനസിലെ കരാറുകൾ", rows=[("ക്ലയന്റ് / സർവീസ്", "ജോലി ആർക്ക്"), ("വെണ്ടർ / സപ്ലയർ", "സാധനം ആരിൽ നിന്ന്"), ("ജോലിക്കാർ, വാടക", "ടീമും സ്ഥലവും")], total=("ഫോണിലെ ഓക്കേ", "ഓർമ്മ മാത്രം")),
 ["സമ്മതിച്ചത് എഴുതി വെച്ചാൽ ഓർമ്മ തെറ്റില്ല.", "ഓരോ ബന്ധത്തിനും അതിന്റേതായ കരാർ."],
 "ഫോണിലെ ഓക്കേ\nഓർമ്മ മാത്രം", CTA_CONTRACT, mentor="B", series=SER, ep=1, next="കല്യാണ വീട്ടുകാർ ചോദിച്ചു: 'ഒരു ആൽബം കൂടി ഫ്രീ അല്ലേ?'", scene="home", theme="faq",
 cap_ml="ബിസിനസ് കരാർ എന്നാൽ ആര് എന്ത് ചെയ്യും, എപ്പോൾ, എങ്ങനെ എന്ന സമ്മതം എഴുതി വെക്കുന്നത്. ക്ലയന്റ് കരാർ, വെണ്ടർ കരാർ, ജോലിക്കാരുടെയും കൺസൾട്ടന്റിന്റെയും കരാർ, വാടക കരാർ, ഡിസ്ട്രിബ്യൂട്ടർ കരാർ. നിങ്ങളുടെ ബിസിനസിൽ എത്ര കരാറുണ്ട്?",
 cap_en="Daisy booked a wedding shoot with just an OK on the phone. A contract simply records who does what, when and how. A small business usually needs several: client or service, vendor or supplier, staff or consultant, rent or lease, distributor or franchise. How many do you have?",
 cap_mg="Business karaar ennaal aaru enthu cheyyum, eppol, engane enna sammatham ezhuthi vekkunnathu. Client, vendor, staff, consultant, rent, distributor karaarukal. Ningalude business-il ethra karaar undu?")

toon("kcx02", "client_deal", "B", {"A": "ഡെയ്സി", "B": "അപ്പൂപ്പൻ"}, "\"ഒരു ആൽബം കൂടി,\nഒരു വീഡിയോ കൂടി,\nഅതൊക്കെ ഫ്രീ അല്ലേ?\"", [
 ("A", "അപ്പൂപ്പാ, കല്യാണം കഴിഞ്ഞപ്പോൾ വീട്ടുകാർ ഒരു ആൽബവും ഒരു ഷോർട്ട് വീഡിയോയും കൂടി ചോദിക്കുന്നു. പറഞ്ഞതിൽ അതില്ലായിരുന്നു."),
 ("B", "എഴുതിയ സ്കോപ്പ് ഉണ്ടോ? സ്കോപ്പ് ഓഫ് വർക്ക് എന്നാൽ ചെയ്യാമെന്നേറ്റ ജോലിയുടെ കൃത്യമായ പട്ടിക."),
 ("A", "ഇല്ല, എല്ലാം വാക്കാലായിരുന്നു."),
 ("B", "അതാണ് പ്രശ്നം. എത്ര ഫോട്ടോ, എത്ര ആൽബം, ഡെലിവറി എന്ന്, പണം കൊടുക്കേണ്ട തീയതി. അധിക ജോലി വേറെ എഴുതി സമ്മതിക്കണം."),
 ("A", "അടുത്ത ബുക്കിംഗ് മുതൽ സ്കോപ്പ് ആദ്യ പേജിൽ.")],
 dict(title="സ്കോപ്പിൽ എഴുതേണ്ടത്", rows=[("എന്ത്, എത്ര", "കൃത്യമായി"), ("ഡെലിവറി", "തീയതിയോടെ"), ("അധിക ജോലി", "വേറെ സമ്മതം")], total=("വാക്കാലുള്ള സ്കോപ്പ്", "വളർന്നുകൊണ്ടിരിക്കും")),
 ["എഴുതാത്ത ജോലി എപ്പോഴും 'ഫ്രീ' ആകും.", "അധികം ചോദിച്ചാൽ ദേഷ്യം വേണ്ട, പുതിയ കുറിപ്പ് മതി."],
 "എഴുതാത്ത ജോലി\nഎപ്പോഴും ഫ്രീ", CTA_CONTRACT, mentor="B", series=SER, ep=2, next="സ്വന്തം ഫോട്ടോ പരസ്യത്തിൽ കണ്ട് വധു വിളിച്ചു", scene="shop", theme="crm",
 cap_ml="സ്കോപ്പ് ഓഫ് വർക്ക് എന്നാൽ ചെയ്യാമെന്നേറ്റ ജോലിയുടെ കൃത്യമായ പട്ടിക: എന്ത്, എത്ര, ഡെലിവറി തീയതി, പണം കൊടുക്കേണ്ട തീയതി. അധിക ജോലി വേറെ എഴുതി സമ്മതിക്കുക. നിങ്ങളുടെ ക്ലയന്റുകൾ 'ഒന്നുകൂടി' ചോദിക്കാറുണ്ടോ?",
 cap_en="After the wedding, the family asked Daisy for one more album and a video that were never agreed. The scope of work is the exact list of what you will deliver, how much, by when, and when payment is due. Extra work gets its own written agreement. Do your clients ask for 'just one more'?",
 cap_mg="Scope of work ennaal cheyyaamennetta joliyude krithyamaaya pattika: enthu, ethra, delivery theeyathi, panam kodukkenda theeyathi. Adhika joli vere ezhuthi sammathikkuka. Ningalude client-ukal 'onnukoodi' chodikkaarundo?")

toon("kcx03", "freelance_service", "A", {"A": "ഡെയ്സി", "B": "അപ്പൂപ്പൻ", "C": "ടോമി"}, "വധു വിളിച്ചു:\n\"എന്റെ ഫോട്ടോ\nനിങ്ങളുടെ പരസ്യത്തിലോ?\"", [
 ("C", "ഡെയ്സീ, ആ കല്യാണ ഫോട്ടോ നിന്റെ സ്റ്റുഡിയോ പരസ്യത്തിൽ ഇട്ടോ. നീ എടുത്തതല്ലേ, നിന്റേതല്ലേ?"),
 ("A", "അപ്പൂപ്പാ, ടോമി പറഞ്ഞതുപോലെ ഇട്ടു. ഇപ്പോൾ വധു വിഷമത്തിലാണ്."),
 ("B", "മോളേ, ജോലിയുടെ ഉടമസ്ഥത ആർക്ക്, എവിടെ ഉപയോഗിക്കാം, എന്ത് രഹസ്യമായി വെക്കണം എന്ന് കരാറിൽ എഴുതണം."),
 ("A", "അപ്പോ പരസ്യത്തിന് ഉപയോഗിക്കാമോ എന്ന് ആദ്യമേ എഴുതി ചോദിക്കണം."),
 ("B", "അതെ. ഇപ്പോൾ ഫോട്ടോ മാറ്റി ക്ഷമ ചോദിക്കൂ.")],
 dict(title="ഫോട്ടോ ആരുടേത്", rows=[("ഉടമസ്ഥത", "കരാറിൽ പറയുക"), ("പരസ്യത്തിന് ഉപയോഗം", "എഴുതിയ സമ്മതം"), ("സ്വകാര്യ ചിത്രങ്ങൾ", "രഹസ്യം")], total=("ഞാൻ എടുത്തതുകൊണ്ട് എന്റേത്", "ഉറപ്പില്ല")),
 ["ആരുടേതെന്ന് എഴുതിയില്ലെങ്കിൽ തർക്കം ഉറപ്പ്.", "മറ്റൊരാളുടെ മുഖം നിന്റെ പരസ്യമല്ല, സമ്മതം വേണം."],
 "എടുത്തത് നീ,\nസമ്മതം അവരുടേത്", CTA_CONTRACT, mentor="B", series=SER, ep=3, next="കല്യാണം മാറ്റി, അഡ്വാൻസ് തിരികെ ചോദിച്ചു", scene="teashop", theme="crm",
 cap_ml="ഫോട്ടോയോ ഡിസൈനോ ആര് എടുത്താലും, ഉടമസ്ഥത ആർക്ക്, എവിടെ ഉപയോഗിക്കാം, എന്ത് രഹസ്യമായി വെക്കണം എന്ന് കരാറിൽ എഴുതുക. ക്ലയന്റിന്റെ ജോലി പരസ്യത്തിന് വേണമെങ്കിൽ എഴുതിയ സമ്മതം. നിങ്ങളുടെ കരാറിൽ ഇതുണ്ടോ?",
 cap_en="A friend told Daisy the wedding photos were hers to use, so she put one in her studio ad and the bride was upset. Who owns the work, where it can be used and what stays confidential should be written in the contract. Using client work in ads? Get written consent. Does your contract say this?",
 cap_mg="Photo-yo design-o aaru eduthaalum, udamastatha aarkku, evide upayogikkaam, enthu rahasyamaayi vekkanam ennu karaaril ezhuthuka. Client-inte joli parasyathinu venamenkil ezhuthiya sammatham. Ningalude karaaril ithundo?")

toon("kcx04", "client_deal", "B", {"A": "ഡെയ്സി", "B": "അപ്പൂപ്പൻ"}, "കല്യാണം മാറ്റിവെച്ചു.\n\"അഡ്വാൻസ് മുഴുവൻ\nതിരികെ വേണം!\"", [
 ("A", "അപ്പൂപ്പാ, ഒരു കുടുംബം കല്യാണം മാറ്റി. ആ ദിവസം ഞാൻ വേറെ ബുക്കിംഗ് വേണ്ടെന്ന് വെച്ചതാണ്. അഡ്വാൻസ് മുഴുവൻ തിരികെ ചോദിക്കുന്നു."),
 ("B", "കരാറിൽ ടെർമിനേഷൻ ഉണ്ടായിരുന്നോ? ആര് പിന്മാറിയാൽ, എത്ര മുമ്പ് പറയണം, അപ്പോൾ എന്ത് എന്ന ഭാഗം."),
 ("A", "ഇല്ല. തർക്കം വന്നാൽ എന്ത് ചെയ്യുമെന്നും എഴുതിയിട്ടില്ല."),
 ("B", "അതുകൊണ്ട് ഇപ്പോൾ സംസാരിച്ച് ഒത്തുതീർക്കൂ. ആവശ്യമെങ്കിൽ ഒരു വക്കീലിനെ കാണൂ. അടുത്ത കരാറിൽ ഈ രണ്ടും."),
 ("A", "പിന്മാറ്റവും തർക്കവും ഇനി ഒപ്പിടും മുമ്പേ.")],
 dict(title="പിരിയുന്നതിനും നിയമം", rows=[("ആര് പിന്മാറിയാൽ", "എന്ത് സംഭവിക്കും"), ("എത്ര മുമ്പ് അറിയിക്കണം", "എഴുതുക"), ("തർക്കം വന്നാൽ", "എങ്ങനെ തീർക്കും")], total=("ഫലം", "ആരും ഉറപ്പ് പറയില്ല")),
 ["തുടങ്ങുമ്പോൾ തന്നെ പിരിയുന്ന വഴിയും എഴുതുക.", "ഇത് പൊതുവായ വിവരം; സ്വന്തം കേസിന് വക്കീലിനെ കാണുക."],
 "തുടങ്ങുമ്പോൾ തന്നെ\nപിരിയുന്ന വഴിയും", CTA_CONTRACT, mentor="B", series=SER, ep=4, next="പഴയ സ്റ്റുഡിയോ വാടക കരാർ രജിസ്റ്റർ ചെയ്തില്ലെങ്കിൽ?", scene="office", theme="faq",
 cap_ml="നല്ല കരാറിൽ ടെർമിനേഷൻ (ആര് പിന്മാറിയാൽ, എത്ര മുമ്പ് അറിയിക്കണം, അപ്പോൾ എന്ത്), തർക്കം എങ്ങനെ തീർക്കും എന്നിവ ഉണ്ടാകണം. ഇത് പൊതുവായ വിവരം മാത്രം, നിയമോപദേശം അല്ല. നിങ്ങളുടെ കരാറിൽ പിന്മാറ്റം എഴുതിയിട്ടുണ്ടോ?",
 cap_en="A family postponed their wedding and asked Daisy for the whole advance back, but her contract had no termination or dispute clause. A good contract says what happens if either side pulls out, how much notice is needed, and how disputes are resolved. General information, not legal advice. Does yours cover exits?",
 cap_mg="Nalla karaaril termination (aaru pinmaariyaal, ethra mumpu ariyikkanam, appol enthu), tharkkam engane theerkkum ennivayum venam. Ithu pothuvaaya vivaram maathram, niyamopadesham alla. Ningalude karaaril pinmaattam ezhuthiyittundo?")
