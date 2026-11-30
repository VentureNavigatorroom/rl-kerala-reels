# clause toon 01 (29 Nov): 2D story series "ഷെറിന്റെ കരാർ പാഠങ്ങൾ", eps 1-4. Facts only from topics.FACTS_CLAUSE. General information, not legal advice; never "court-proof", no stamp duty or interest figures, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CLAUSE, CTA_REDFLAG = topics.CTA_CLAUSE, topics.CTA_REDFLAG
SER = "ഷെറിന്റെ കരാർ പാഠങ്ങൾ"

toon("clx01", "about_to_sign", "A", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ", "C": "ടീന"}, "\"എല്ലാ നഷ്ടവും\nനിങ്ങൾ വഹിക്കും\"\nഒപ്പിടാൻ പോയി", [
 ("A", "അപ്പൂപ്പാ, ഹോട്ടലുമായി ഇവന്റ് കരാർ. ഒരു വരി മാത്രം മനസ്സിലായില്ല: എല്ലാ നഷ്ടത്തിനും ഞങ്ങൾ ഉത്തരവാദി."),
 ("C", "അത് സാധാരണ വരി അല്ലേ ചേച്ചീ? എല്ലാരും ഒപ്പിടുന്നതല്ലേ?"),
 ("B", "അത് പരിധിയില്ലാത്ത ഇൻഡെംനിറ്റി ആണ് മോളേ. ചെറിയ ഒരു പരിപാടിക്ക് വലിയ ഒരു കേസ് വരെ നീ വഹിക്കേണ്ടി വരാം."),
 ("A", "അപ്പോ എന്ത് മാറ്റണം?"),
 ("B", "ബാധ്യതയ്ക്ക് ഒരു പരിധി, സാധാരണ കിട്ടിയ തുക വരെ. പരോക്ഷ നഷ്ടങ്ങൾ ഒഴിവാക്കണം.")],
 dict(title="ഇൻഡെംനിറ്റി ക്ലോസ്", rows=[("പരിധി ഇല്ല", "റെഡ് ഫ്ലാഗ്"), ("കിട്ടിയ തുക വരെ", "സാധാരണ പരിധി"), ("പരോക്ഷ നഷ്ടം", "ഒഴിവാക്കണം")], total=("ഒപ്പിടും മുമ്പ്", "പരിധി എഴുതൂ")),
 ["എല്ലാ നഷ്ടവും എന്ന വാക്ക് കണ്ടാൽ നിർത്തി വായിക്കുക.", "സംശയമുള്ള ക്ലോസ് ഒരു നിയമ വിദഗ്ധനെ കാണിക്കുക."],
 "എല്ലാ നഷ്ടവും\nഎന്നാൽ അപകടം", CTA_CLAUSE, mentor="B", series=SER, ep=1, next="സൈലന്റ് ആയി പുതുക്കുന്ന കരാർ", scene="office", theme="faq",
 cap_ml="\"എല്ലാ നഷ്ടത്തിനും നിങ്ങൾ ഉത്തരവാദി\": പരിധിയില്ലാത്ത ഇൻഡെംനിറ്റി ചെറിയ ബിസിനസിന് വലിയ അപകടമാണ്. ബാധ്യതയ്ക്ക് പരിധി വെക്കുക, സാധാരണ കിട്ടിയ തുക വരെ; പരോക്ഷ നഷ്ടം ഒഴിവാക്കുക. പൊതു വിവരം മാത്രം. നിങ്ങളുടെ കരാറിൽ ഈ വരി ഉണ്ടോ?",
 cap_en="Sherin's event contract says she is liable for 'all losses'. Unlimited liability or indemnity is a big risk for a small business: cap it, usually to the amount paid, and exclude indirect losses. General information, not legal advice. Is this line in your contract?",
 cap_mg="\"Ella nashtathinum ningal utharavaadi\": parithiyillaatha indemnity cheriya business-inu valiya apakadamaanu. Baadhyathaykku parithi vekkuka, saadhaarana kittiya thuka vare; parokshya nashtam ozhivaakkuka. Pothu vivaram maathram. Ningalude karaaril ee vari undo?")

toon("clx02", "about_to_sign", "B", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ"}, "ഉപയോഗിക്കാത്ത\nസോഫ്റ്റ്‌വെയർ.\nബിൽ വീണ്ടും വന്നു!", [
 ("A", "അപ്പൂപ്പാ, ബുക്കിംഗ് സോഫ്റ്റ്‌വെയർ കഴിഞ്ഞ വർഷമേ നിർത്തി. ഇന്ന് ഒരു വർഷത്തെ പുതിയ ബിൽ!"),
 ("B", "കരാറിൽ ഓട്ടോ റിന്യൂവൽ ഉണ്ടായിരുന്നോ? 90 ദിവസം മുമ്പ് എഴുതി അറിയിക്കണം എന്നോ മറ്റോ?"),
 ("A", "ഉണ്ടായിരുന്നു അപ്പൂപ്പാ, പക്ഷേ ഞാൻ ഫോണിൽ പറഞ്ഞു എന്ന് മാത്രം."),
 ("B", "ഫോൺ വിളി രേഖയല്ല മോളേ. ഒപ്പിടും മുമ്പ് നോട്ടീസ് കാലം ചെറുതാക്കാൻ ചോദിക്കണം, തീയതി കലണ്ടറിൽ ഇടണം.")],
 dict(title="ഓട്ടോ റിന്യൂവൽ", rows=[("താനേ പുതുക്കൽ", "ഉണ്ടോ നോക്കൂ"), ("നോട്ടീസ് കാലം", "ചെറുതാക്കൂ"), ("നിർത്താനുള്ള അറിയിപ്പ്", "എഴുതി")], total=("ഫോണിൽ പറഞ്ഞത്", "തെളിവില്ല")),
 ["പുതുക്കൽ തീയതിയും നോട്ടീസ് തീയതിയും കലണ്ടറിൽ ഇടുക.", "നിർത്തുന്നത് എപ്പോഴും എഴുതി അറിയിക്കുക."],
 "ഫോൺ വിളി\nരേഖയല്ല", CTA_CLAUSE, mentor="B", series=SER, ep=2, next="കടമുറിയുടെ ലോക്ക്-ഇൻ", scene="home", theme="new",
 cap_ml="ഓട്ടോ റിന്യൂവൽ ക്ലോസും നീണ്ട നോട്ടീസ് കാലവും ഉപയോഗിക്കാത്ത സേവനത്തിന് ബിൽ കൊണ്ടുവരും. നോട്ടീസ് കാലം ചെറുതാക്കാൻ ചോദിക്കൂ, നിർത്തുന്നത് എഴുതി അറിയിക്കൂ. പൊതു വിവരം മാത്രം. നിങ്ങൾക്കും ഇങ്ങനെ ബിൽ വന്നോ?",
 cap_en="Sherin stopped using the booking software last year and still got a new yearly bill. Auto-renewal with a long notice window does that: ask for a shorter notice period, put the dates in your calendar and always cancel in writing. General information, not legal advice. Has this happened to you?",
 cap_mg="Auto renewal clause-um neenda notice kaalavum upayogikkaatha sevanathinu bill konduvarum. Notice kaalam cheruthaakkaan chodikku, nirthunnathu ezhuthi ariyikku. Pothu vivaram maathram. Ningalkkum ingane bill vanno?")

toon("clx03", "lease_franchise", "A", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ", "C": "ടീന"}, "കട അടച്ചു.\nഉടമ പറഞ്ഞു:\n\"ബാക്കി വാടക തരൂ\"", [
 ("C", "ചേച്ചീ, സ്റ്റുഡിയോ മുറി ഒഴിഞ്ഞിട്ടും ഉടമ ബാക്കി ഒന്നര വർഷത്തെ വാടക ചോദിക്കുന്നു!"),
 ("A", "ലീസിൽ മൂന്ന് വർഷം ലോക്ക്-ഇൻ എന്ന് ഉണ്ടായിരുന്നു. അത് ഇത്ര വലിയ കാര്യമാണെന്ന് അറിഞ്ഞില്ല."),
 ("B", "ലോക്ക്-ഇൻ കാലത്ത് ഒഴിഞ്ഞാൽ ബാക്കി വാടക എന്ന് പല ലീസിലും ഉണ്ട് മോളേ."),
 ("B", "വർഷാവർഷ വാടക വർധനയും ഡെപ്പോസിറ്റ് തിരിച്ചുകിട്ടുന്ന വ്യവസ്ഥയും നോക്കണം. നേരത്തെ ഒഴിയാനുള്ള വഴിയും എഴുതണം."),
 ],
 dict(title="ലീസിൽ നോക്കേണ്ടത്", rows=[("ലോക്ക്-ഇൻ കാലം", "എത്ര"), ("വാർഷിക വർധന", "എത്ര"), ("ഡെപ്പോസിറ്റ് തിരിച്ച്", "എപ്പോൾ")], total=("നേരത്തെ ഒഴിയാൻ", "വഴി എഴുതൂ")),
 ["ലോക്ക്-ഇൻ എന്ന വാക്ക് കണ്ടാൽ ഒഴിയുന്ന ദിവസം സങ്കൽപ്പിച്ച് വായിക്കുക.", "ഡെപ്പോസിറ്റ് തിരിച്ചുതരുന്ന തീയതി എഴുതി വാങ്ങുക."],
 "ലോക്ക്-ഇൻ എന്നാൽ\nഒഴിഞ്ഞാലും വാടക", CTA_CLAUSE, mentor="B", series=SER, ep=3, next="കരാർ തർക്കം ദൂരെ നഗരത്തിൽ", scene="shop", theme="crm",
 cap_ml="ലീസിൽ ലോക്ക്-ഇൻ ഉണ്ടെങ്കിൽ നേരത്തെ ഒഴിഞ്ഞാലും ബാക്കി കാലത്തെ വാടക ചോദിക്കാം. ലോക്ക്-ഇൻ കാലം, വാർഷിക വർധന, ഡെപ്പോസിറ്റ് തിരിച്ചുതരുന്ന വ്യവസ്ഥ ഒപ്പിടും മുമ്പ് നോക്കൂ. പൊതു വിവരം മാത്രം. കട എടുക്കാൻ പോകുന്ന സുഹൃത്തിന് അയക്കൂ.",
 cap_en="The studio was vacated, and the owner still wants rent for the rest of the term. Many leases charge rent for the rest of the lock-in if you leave early. Check the lock-in, yearly escalation and deposit refund terms, and ask for an early-exit route before signing. General information, not legal advice. Send this to a friend renting a shop.",
 cap_mg="Lease-il lock-in undenkil nerathe ozhinjaalum baakki kaalathe vaadaka chodikkaam. Lock-in kaalam, vaarshika vardhana, deposit thiricchutharunna vyavastha oppidum mumpu nokku. Pothu vivaram maathram. Kada edukkaan pokunna suhruthinu ayakku.")

toon("clx04", "dev_contract", "B", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ"}, "കൊച്ചിയിലെ കമ്പനി.\nതർക്കം തീർക്കാൻ\nദൂരെ ഒരു നഗരത്തിൽ!", [
 ("A", "അപ്പൂപ്പാ, ആപ്പ് ഏജൻസിയുമായി തർക്കം. കരാർ പ്രകാരം ആർബിട്രേഷൻ ദൂരെ അവരുടെ നഗരത്തിൽ!"),
 ("B", "അതാണ് ആർബിട്രേഷൻ സീറ്റ് ക്ലോസ് മോളേ. ഓരോ സിറ്റിങ്ങിനും യാത്രയും താമസവും നിന്റെ ചെലവ്."),
 ("A", "ഇനി എന്ത് ചെയ്യും?"),
 ("B", "ഇനിയുള്ള കരാറിൽ സീറ്റ് നിനക്ക് എത്താവുന്ന നഗരം. ആദ്യം ചർച്ച, പിന്നെ മീഡിയേഷൻ എന്ന പടികളും എഴുതണം.")],
 dict(title="തർക്ക ക്ലോസ്", rows=[("ആർബിട്രേഷൻ സീറ്റ്", "അടുത്ത നഗരം"), ("ആദ്യ പടി", "ചർച്ച"), ("രണ്ടാം പടി", "മീഡിയേഷൻ")], total=("ദൂരെയുള്ള സീറ്റ്", "റെഡ് ഫ്ലാഗ്")),
 ["തർക്കം എവിടെ തീർക്കും എന്ന വരി ഒപ്പിടും മുമ്പ് വായിക്കുക.", "കോടതിക്ക് മുമ്പുള്ള പടികൾ കരാറിൽ എഴുതുക."],
 "സീറ്റ് ദൂരെയെങ്കിൽ\nചെലവ് നിനക്ക്", CTA_CLAUSE, mentor="B", series=SER, ep=4, next="ഫ്രാഞ്ചൈസിയിലെ റോയൽറ്റി", scene="office", theme="faq",
 cap_ml="കരാറിലെ ആർബിട്രേഷൻ സീറ്റ് ദൂരെയുള്ള നഗരത്തിലാണെങ്കിൽ ഓരോ സിറ്റിങ്ങിന്റെയും ചെലവ് നിങ്ങൾക്ക്. എത്താവുന്ന സീറ്റ്, ആദ്യം ചർച്ചയും മീഡിയേഷനും എന്ന പടികൾ എഴുതൂ. പൊതു വിവരം മാത്രം, നിയമോപദേശം അല്ല. നിങ്ങളുടെ കരാറിലെ സീറ്റ് എവിടെ?",
 cap_en="Sherin's dispute with an app agency must be arbitrated in their far-away city. A distant arbitration seat puts the travel and stay on you. Next time, pick a seat you can reach and write the steps: talks first, then mediation. General information, not legal advice. Where is your contract's seat?",
 cap_mg="Karaarile arbitration seat doore ulla nagarathilaanenkil oro sitting-inteyum chelavu ningalkku. Ethaavunna seat, aadyam charchayum mediation-um enna padikal ezhuthu. Pothu vivaram maathram, niyamopadesham alla. Ningalude karaarile seat evide?")
