# Thank-you reels for followers' suggestions (theme "thanks": posted in the news slots, right after corrections).
# 26 Nov: @dev_onthe.move DM'd three things: the voice is slow, it's hard to follow, and asked for a payment-gateway reel.
# Owner: ONE thank-you reel per person covering everything they said (thx01 + thx02 merged into thx03).
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
_b = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b); _b.loader.exec_module(_m)
CTA_START = _m.CTA_START

toon("thx03", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "@dev_onthe.move\nപറഞ്ഞു, ഞങ്ങൾ\nമാറ്റി!", [
 ("A", "അപ്പൂപ്പാ, ദേവ് മൂന്ന് കാര്യം പറഞ്ഞു. വോയ്സ് പതുക്കെ, കേട്ട് മനസ്സിലാക്കാൻ പ്രയാസം."),
 ("A", "പിന്നെ പേയ്മെന്റ് ഗേറ്റ്‌വേയെ കുറിച്ച് ഒരു റീൽ വേണമെന്നും."),
 ("B", "മൂന്നും ചെയ്തു. വോയ്സ് വേഗം കൂട്ടി, ശബ്ദം കൂടുതൽ വ്യക്തമാക്കി."),
 ("A", "ഗേറ്റ്‌വേയോ?"),
 ("B", "ഏത് ഗേറ്റ്‌വേ ആയാലും KYC വേണം. ബിസിനസ് പേര് PAN-ലും ബാങ്കിലും ഒരുപോലെ ആയിരിക്കണം.")],
 dict(title="ദേവ് പറഞ്ഞു, ഞങ്ങൾ മാറ്റി", rows=[("വോയ്സ് വേഗം", "കൂട്ടി"), ("ശബ്ദം", "കൂടുതൽ വ്യക്തം"), ("പേയ്മെന്റ് ഗേറ്റ്‌വേ", "പുതിയ സീരീസ്")], total=("നിങ്ങളുടെ നിർദേശം", "DM ചെയ്യൂ")),
 ["ഗേറ്റ്‌വേയ്ക്ക് മുമ്പ് ബിസിനസ് പേര് എല്ലാ രേഖകളിലും ഒരുപോലെ ആക്കുക.", "എന്ത് മാറ്റണം എന്ന് തോന്നിയാലും DM ചെയ്യൂ. ഞങ്ങൾ കേൾക്കും."],
 "എല്ലാത്തിനും\nനന്ദി, ദേവ്", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office",
 theme="thanks", collab=["dev_onthe.move"],
 cap_en="Thank you @dev_onthe.move! He told us three things: our voice was slow, it was hard to follow, and he wanted a reel on payment gateways. Done, done and done: the voice is faster and clearer, and payment gateways now have their own series. Quick tip: every gateway runs KYC, and your business name must match on PAN, bank and registration. Got a suggestion? DM us.",
 cap_ml="നന്ദി @dev_onthe.move! ദേവ് മൂന്ന് കാര്യം പറഞ്ഞു: വോയ്സ് പതുക്കെ, കേട്ട് മനസ്സിലാക്കാൻ പ്രയാസം, പേയ്മെന്റ് ഗേറ്റ്‌വേ റീൽ വേണം. മൂന്നും ചെയ്തു: വോയ്സ് വേഗത്തിലും വ്യക്തമായും, ഗേറ്റ്‌വേയ്ക്ക് പുതിയ സീരീസും. നിർദേശം ഉണ്ടോ? DM ചെയ്യൂ.",
 cap_mg="Nanni @dev_onthe.move! Dev moonnu kaaryam paranju: voice pathukke, kettu manassilaakkaan prayaasam, payment gateway reel venam. Moonnum cheythu: voice speed-ilum clear-aayum, gateway-kku puthiya series-um. Suggestion undo? DM cheyyoo.")

# 8 Dec: @me_dushman got the POSH guide and told us what he really wants: a systematic HR process. Thank-you reel + new HR-systems angle
# (FOLLOWER_REQUESTS.md). Nothing about his business is shared (no team size, no compliance status).
toon("thx04", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "@me_dushman\nചോദിച്ചു,\nഇതാ ഉത്തരം!", [
 ("A", "അപ്പൂപ്പാ, ദുഷ്മൻ ഒരു നല്ല കാര്യം ചോദിച്ചു. HR ഒന്ന് systematic ആക്കാൻ എന്ത് ചെയ്യണം?"),
 ("B", "നല്ല ചോദ്യം. ആദ്യം ഓരോ ആൾക്കും എഴുതിയ appointment letter."),
 ("A", "പിന്നെ?"),
 ("B", "ഓരോ ആൾക്കും ഒരു file. Leave, attendance നിയമങ്ങൾ എഴുതി വെക്കുക. ശമ്പളത്തിന് ഒരു fixed ദിവസം."),
 ("A", "PF, ESIC ഒക്കെ മറന്നുപോകും..."),
 ("B", "അതിനാണ് calendar. ഓരോ മാസവും തീയതി മുൻകൂട്ടി കുറിച്ചിടുക. ഇതിനെ കുറിച്ച് ഇനി ഒരു series വരുന്നുണ്ട്.")],
 dict(title="HR systematic ആക്കാൻ", rows=[("Appointment letter", "എല്ലാവർക്കും"), ("Employee file", "ഓരോ ആൾക്കും"), ("ശമ്പള ദിവസം", "fixed"), ("PF / ESIC", "calendar-ൽ")], total=("പുതിയ series", "ഉടൻ")),
 ["ഒരു കാര്യം ഇന്ന് തുടങ്ങൂ: എല്ലാവർക്കും എഴുതിയ appointment letter.", "നിങ്ങൾക്കും ഒരു topic വേണോ? DM ചെയ്യൂ."],
 "നന്ദി,\nദുഷ്മൻ", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office",
 theme="thanks", collab=["me_dushman"],
 cap_en="Thank you @me_dushman! He asked us how to make the HR process systematic, so here's where to start: a written appointment letter for everyone, one file per employee, leave and attendance rules in writing, a fixed salary day, and PF / ESIC dates on a calendar. A full HR-systems series is coming. Want a topic too? DM us.",
 cap_ml="നന്ദി @me_dushman! HR എങ്ങനെ systematic ആക്കാം എന്ന് ചോദിച്ചു. തുടങ്ങാൻ: എല്ലാവർക്കും എഴുതിയ appointment letter, ഓരോ ആൾക്കും ഒരു file, leave, attendance നിയമങ്ങൾ എഴുതി, fixed ശമ്പള ദിവസം, PF / ESIC തീയതികൾ calendar-ൽ. HR series ഉടൻ വരുന്നു. നിങ്ങൾക്കും topic വേണോ? DM ചെയ്യൂ.",
 cap_mg="Nanni @me_dushman! HR engane systematic aakkaam ennu chodichu. Thudangaan: ellaavarkkum ezhuthiya appointment letter, oro aalkkum oru file, leave, attendance niyamangal ezhuthi, fixed shampala divasam, PF / ESIC theeyathikal calendar-il. HR series udan varunnu. Ningalkkum topic veno? DM cheyyoo.")

# 9 Dec: two followers' comments turned into reels (thank-you + answer). Nothing personal shared beyond their public comment.
toon("thx05", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "@a_pluviophile_here\nചോദിച്ചു,\nഇതാ ഉത്തരം!", [
 ("A", "അപ്പൂപ്പാ, ഒരു follower ചോദിച്ചു. Experience letter കിട്ടാൻ ഒരു വർഷം ജോലി ചെയ്യണോ?"),
 ("B", "പൊതുവെ അങ്ങനെ ഒരു നിയമം ഇല്ല. അത് കൂടുതലും കമ്പനിയുടെ policy ആണ്."),
 ("A", "അപ്പോൾ മൂന്ന് മാസമേ ജോലി ചെയ്തുള്ളൂ എങ്കിലോ?"),
 ("B", "ജോലി ചെയ്ത കാലത്തേക്ക് ഒരു letter ചോദിക്കാം. തുടങ്ങിയ ദിവസം, അവസാന ദിവസം, role. ഇത്രയും മതി."),
 ("A", "Owner-മാർ എന്ത് ശ്രദ്ധിക്കണം?"),
 ("B", "ആര് ചോദിച്ചാലും ശരിയായ dates വെച്ച് letter കൊടുക്കുക. നല്ല പേര് അങ്ങനെയാണ് ഉണ്ടാകുന്നത്.")],
 dict(title="Experience letter", rows=[("ഒരു വർഷം നിയമം", "പൊതുവെ ഇല്ല"), ("Letter-ൽ", "dates + role"), ("ചോദിക്കാം", "ജോലി ചെയ്ത കാലത്തേക്ക്")], total=("നിങ്ങളുടെ കാര്യം", "DM")),
 ["ജോലി വിടുമ്പോൾ dates, role ഉള്ള ഒരു letter എഴുതി ചോദിക്കൂ.", "സംശയം ഉണ്ടോ? Comment-ൽ ചോദിക്കൂ."],
 "ചോദിച്ചതിന്\nനന്ദി!", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office", theme="thanks",
 cap_en="Thank you @a_pluviophile_here for asking! Is one year of work needed for an experience letter? Generally there's no such rule in law; it's mostly company policy. You can ask for a letter for the time you worked, with your dates and role. Got a doubt? Ask in the comments.",
 cap_ml="ചോദിച്ചതിന് നന്ദി @a_pluviophile_here! Experience letter കിട്ടാൻ ഒരു വർഷം ജോലി ചെയ്യണോ? പൊതുവെ അങ്ങനെ ഒരു നിയമം ഇല്ല, അത് കൂടുതലും കമ്പനി policy ആണ്. ജോലി ചെയ്ത കാലത്തേക്ക് dates, role വെച്ച് letter ചോദിക്കാം. സംശയം ഉണ്ടോ? Comment-ൽ ചോദിക്കൂ.",
 cap_mg="Chodichathinu nanni @a_pluviophile_here! Experience letter kittaan oru varsham joli cheyyano? Pothuve angane oru niyamam illa, athu kooduthalum company policy aanu. Joli cheytha kaalathekku dates, role vechu letter chodikkaam. Samshayam undo? Comment-il chodikkoo.")

toon("thx06", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "@angel_queen__dj\nതന്ന tip!", [
 ("A", "അപ്പൂപ്പാ, GST-ക്ക് address proof ആയി phone bill മതി എന്ന് ഒരു follower പറഞ്ഞു."),
 ("B", "നല്ല tip. പലപ്പോഴും accept ആകാറുണ്ട്. പക്ഷേ ചില officers വേറെ proof ചോദിക്കാം."),
 ("A", "അപ്പോൾ ഏറ്റവും safe ഏതാണ്?"),
 ("B", "സ്വന്തം സ്ഥലമാണെങ്കിൽ electricity bill, water bill, അല്ലെങ്കിൽ property tax receipt."),
 ("A", "വാടകയ്ക്കാണെങ്കിലോ?"),
 ("B", "Rent agreement, owner-ന്റെ consent letter, ഒപ്പം owner-ന്റെ ഒരു proof. Address application-ലേതുമായി ഒത്തുപോകണം.")],
 dict(title="GST address proof", rows=[("ഏറ്റവും safe", "electricity bill"), ("ഇതും പറ്റും", "water bill, property tax"), ("Phone bill", "പലപ്പോഴും ok"), ("വാടക", "agreement + consent")], total=("Address", "ഒത്തുപോകണം")),
 ["Upload ചെയ്യും മുമ്പ് bill-ലെ address application-ലേതുമായി ഒത്തുനോക്കൂ.", "നിങ്ങൾക്കും tip ഉണ്ടോ? Comment ചെയ്യൂ."],
 "Tip-ന്\nനന്ദി!", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office", theme="thanks",
 cap_en="Thank you @angel_queen__dj for the tip! A phone bill is often accepted as GST address proof, but some officers ask for more. Safest: electricity bill, water bill or property tax receipt. Rented? Rent agreement plus the owner's consent letter. The address must match your application. Got a tip? Comment it.",
 cap_ml="Tip-ന് നന്ദി @angel_queen__dj! GST address proof ആയി phone bill പലപ്പോഴും accept ആകാറുണ്ട്, പക്ഷേ ചില officers വേറെ proof ചോദിക്കാം. ഏറ്റവും safe: electricity bill, water bill, property tax receipt. വാടകയ്ക്കാണെങ്കിൽ rent agreement-ഉം owner-ന്റെ consent letter-ഉം. Address application-ലേതുമായി ഒത്തുപോകണം. നിങ്ങൾക്കും tip ഉണ്ടോ? Comment ചെയ്യൂ.",
 cap_mg="Tip-nu nanni @angel_queen__dj! GST address proof aayi phone bill palappozhum accept aakaarund, pakshe chila officers vere proof chodikkaam. Ettavum safe: electricity bill, water bill, property tax receipt. Vaadakaykkaanenkil rent agreement-um owner-nte consent letter-um. Address application-ilethumaayi othupokanam. Ningalkkum tip undo? Comment cheyyoo.")

# 9 Dec: @joppnh_2255 pointed out CBIC Circular 257/03/2026-GST (26.10.2026) under our owner-NOC reel. Correction + thanks.
toon("thx07", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "തിരുത്ത്:\nGST-ക്ക് ഉടമയുടെ\nNOC വേണ്ട!", [
 ("A", "ആദ്യം ഒരു ക്ഷമ. ഒരു വീഡിയോയിൽ നമ്മൾ പറഞ്ഞത് തെറ്റി. ജോപ്പൻ ഒരു പുതിയ circular ചൂണ്ടിക്കാട്ടി."),
 ("B", "ശരിയാണ്. ഒക്ടോബർ ഇരുപത്തിയാറിലെ GST circular. നന്ദി ജോപ്പൻ!"),
 ("A", "അപ്പോൾ വാടക സ്ഥലത്തിന് ഉടമയുടെ NOC വേണ്ടേ?"),
 ("B", "Register ചെയ്ത rent agreement ഉണ്ടെങ്കിൽ അത് മാത്രം മതി. NOC വേണ്ട."),
 ("A", "Officer വേറെ രേഖ ചോദിച്ചാലോ?"),
 ("B", "List-ൽ ഇല്ലാത്ത രേഖ ചോദിക്കാൻ പാടില്ല. ചോദ്യം REG-03 വഴി മാത്രം.")],
 dict(title="വാടക സ്ഥലം: GST", rows=[("Registered agreement", "അത് മാത്രം മതി"), ("ഉടമയുടെ NOC", "വേണ്ട"), ("List-ന് പുറത്തുള്ള രേഖ", "ചോദിക്കില്ല")], total=("Circular 257", "26 ഒക്ടോബർ")),
 ["Rent agreement register ചെയ്ത് വെക്കൂ. അത് മതി.", "തെറ്റ് കണ്ടാൽ comment-ൽ പറയൂ, ഞങ്ങൾ തിരുത്തും."],
 "തിരുത്തിയതിന്\nനന്ദി!", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office", theme="correction", corrects="gd047", as_of="2026-10-26", source="https://taxinformation.cbic.gov.in/",
 cap_en="Sorry, we got this wrong in an earlier reel. Thank you @joppnh_2255 for correcting us! Here is the update: under CBIC Circular 257/03/2026-GST (26 Oct 2026), a registered rent agreement alone is enough proof for a rented business place. No owner's NOC. Officers can't ask for documents outside the list, and queries come only through REG-03. Spot a mistake? Tell us in the comments.",
 cap_ml="ക്ഷമിക്കണം, മുമ്പത്തെ ഒരു reel-ൽ ഞങ്ങൾ പറഞ്ഞത് തെറ്റായിരുന്നു. തിരുത്തിയതിന് നന്ദി @joppnh_2255! പുതിയ update: CBIC Circular 257/03/2026-GST (26 ഒക്ടോബർ 2026) പ്രകാരം വാടക സ്ഥലത്തിന് register ചെയ്ത rent agreement മാത്രം മതി. ഉടമയുടെ NOC വേണ്ട. List-ൽ ഇല്ലാത്ത രേഖ officers ചോദിക്കാൻ പാടില്ല, ചോദ്യം REG-03 വഴി മാത്രം. തെറ്റ് കണ്ടാൽ comment-ൽ പറയൂ.",
 cap_mg="Kshamikkanam, munpathe oru reel-il njangal paranjathu thettaayirunnu. Thiruthiyathinu nanni @joppnh_2255! Puthiya update: CBIC Circular 257/03/2026-GST (26 October 2026) prakaaram vaadaka sthalathinu register cheytha rent agreement maathram mathi. Udamayude NOC venda. List-il illaatha rekha officers chodikkaan paadilla, chodyam REG-03 vazhi maathram. Thettu kandaal comment-il parayoo.")

# 11 Dec: @joppnh_2255 again, under the time-barred-returns reel: the portal's "Application for Unbarring Returns". Thank-you + tip.
toon("thx08", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "മൂന്ന് വർഷം\nകഴിഞ്ഞ റിട്ടേൺ?\nഒരു വഴി ഉണ്ട്!", [
 ("A", "അപ്പൂപ്പാ, ജോപ്പൻ വീണ്ടും ഒരു നല്ല tip തന്നു. നന്ദി ജോപ്പൻ!"),
 ("B", "മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേൺ portal എടുക്കില്ല എന്ന് നമ്മൾ പറഞ്ഞില്ലേ?"),
 ("A", "അതെ. പക്ഷേ ഒരു അപേക്ഷ കൊടുക്കാമത്രേ."),
 ("B", "ശരിയാണ്. Returns-ൽ Application for Unbarring Returns എന്ന ഒരു option ഉണ്ട്."),
 ("A", "അപ്പോൾ എല്ലാവർക്കും കിട്ടുമോ?"),
 ("B", "Officer നോക്കി തീരുമാനിക്കും. ഉറപ്പില്ല. അതുകൊണ്ട് pending റിട്ടേൺ മൂന്ന് വർഷത്തിനു മുമ്പ് തന്നെ file ചെയ്യുക.")],
 dict(title="മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേൺ", rows=[("Portal", "file എടുക്കില്ല"), ("വഴി", "Unbarring അപേക്ഷ"), ("തീരുമാനം", "officer-ന്റേത്")], total=("ഏറ്റവും നല്ലത്", "മുമ്പേ file")),
 ["Pending റിട്ടേൺ ഉണ്ടോ? ഇന്ന് തന്നെ നോക്കൂ.", "നിങ്ങൾക്കും tip ഉണ്ടോ? Comment ചെയ്യൂ."],
 "Tip-ന്\nനന്ദി!", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office", theme="thanks",
 cap_en="Thank you again @joppnh_2255! A GST return blocked after 3 years isn't always the end: on the GST portal, go to Services → Returns → Application for Unbarring Returns. The officer decides, so approval isn't guaranteed. Best is still to file pending returns before 3 years. Got a tip? Comment it.",
 cap_ml="വീണ്ടും നന്ദി @joppnh_2255! മൂന്ന് വർഷം കഴിഞ്ഞ് block ആയ GST റിട്ടേണിന് ഒരു വഴി ഉണ്ട്: GST portal-ൽ Services → Returns → Application for Unbarring Returns. Officer ആണ് തീരുമാനിക്കുന്നത്, അതുകൊണ്ട് ഉറപ്പില്ല. ഏറ്റവും നല്ലത് മൂന്ന് വർഷത്തിനു മുമ്പ് pending റിട്ടേൺ file ചെയ്യുന്നതാണ്. നിങ്ങൾക്കും tip ഉണ്ടോ? Comment ചെയ്യൂ.",
 cap_mg="Veendum nanni @joppnh_2255! Moonnu varsham kazhinju block aaya GST return-inu oru vazhi und: GST portal-il Services → Returns → Application for Unbarring Returns. Officer aanu theerumanikkunnathu, athukondu urappilla. Ettavum nallathu moonnu varshathinu munpu pending return file cheyyunnathaanu. Ningalkkum tip undo? Comment cheyyoo.")

# 24 Dec: @as_h_if commented "PMEGP loan new application edukkunillalo" under a PMEGP reel. He is right: the PMEGP 2.0 portal
# says fresh applications are presently unavailable until the scheme's continuation (with revised guidelines) is approved
# (seen 27 Nov, 5 Dec, 17 Dec 2026). Correction + thanks; unposted PMEGP "how to apply" reels are held (OUTDATED.json).
toon("thx09", "solo", "B", {"A": "വിഷ്ണു", "B": "അപ്പൂപ്പൻ"}, "PMEGP-ക്ക്\nഇപ്പോൾ അപേക്ഷ\nകൊടുക്കാമോ?", [
 ("A", "അപ്പൂപ്പാ, PMEGP ലോണിനെക്കുറിച്ച് ഒരു തിരുത്ത്. ആഷിഫ് comment-ൽ ചൂണ്ടിക്കാട്ടി. നന്ദി ആഷിഫ്!"),
 ("B", "ശരിയാണ്. PMEGP portal ഇപ്പോൾ പുതിയ അപേക്ഷ എടുക്കുന്നില്ല."),
 ("A", "അപ്പോൾ scheme നിർത്തിയോ?"),
 ("B", "ഇല്ല. Scheme തുടരാനുള്ള പുതിയ അനുമതി വരണം. അത് വന്നാൽ portal വീണ്ടും തുറക്കും."),
 ("A", "അതുവരെ എന്ത് ചെയ്യാം?"),
 ("B", "Project report ഇപ്പോഴേ തയ്യാറാക്കി വെക്കാം. പെട്ടെന്ന് ലോൺ വേണമെങ്കിൽ Mudra പോലുള്ള വഴികൾ ബാങ്കിൽ ചോദിക്കാം.")],
 dict(title="PMEGP ഇപ്പോൾ", rows=[("പുതിയ അപേക്ഷ", "ഇപ്പോൾ എടുക്കുന്നില്ല"), ("Scheme", "പുതിയ അനുമതി കാത്തിരിക്കുന്നു"), ("ഇപ്പോൾ ചെയ്യാം", "Project report തയ്യാറാക്കാം")]),
 ["PMEGP portal വീണ്ടും തുറക്കുമ്പോൾ ഞങ്ങൾ പറയാം.", "തെറ്റ് കണ്ടാൽ comment-ൽ പറയൂ, ഞങ്ങൾ തിരുത്തും."],
 "തിരുത്തിയതിന്\nനന്ദി!", CTA_START, mentor="B", series="വിഷ്ണുവിന്റെ കട", scene="office", theme="correction", corrects="pvd019", as_of="2026-12-17", source="https://pmegp.msme.gov.in/",
 cap_en="Thank you @as_h_if for pointing this out! Right now the PMEGP portal is not taking fresh applications: it says new applications will open once the scheme's continuation, with revised guidelines, is approved. The scheme hasn't been scrapped. Meanwhile you can get your project report ready, and if you need a loan sooner, ask your bank about other options such as Mudra. Spotted something wrong in our reels? Tell us in the comments and we'll correct it.",
 cap_ml="ചൂണ്ടിക്കാട്ടിയതിന് നന്ദി @as_h_if! ഇപ്പോൾ PMEGP portal പുതിയ അപേക്ഷ എടുക്കുന്നില്ല. Scheme തുടരാനുള്ള പുതിയ അനുമതി വന്നാൽ അപേക്ഷ വീണ്ടും തുറക്കും എന്നാണ് portal പറയുന്നത്. Scheme നിർത്തിയിട്ടില്ല. അതുവരെ project report തയ്യാറാക്കി വെക്കാം; പെട്ടെന്ന് ലോൺ വേണമെങ്കിൽ Mudra പോലുള്ള വഴികൾ ബാങ്കിൽ ചോദിക്കാം. ഞങ്ങളുടെ reel-ൽ തെറ്റ് കണ്ടാൽ comment-ൽ പറയൂ, ഞങ്ങൾ തിരുത്തും.",
 cap_mg="Choondikkaattiyathinu nanni @as_h_if! Ippol PMEGP portal puthiya apeksha edukkunnilla. Scheme thudaraanulla puthiya anumathi vannaal apeksha veendum thurakkum ennaanu portal parayunnathu. Scheme nirthiyittilla. Athuvare project report thayyaaraakki vekkaam; pettennu loan venamenkil Mudra polulla vazhikal bankil chodikkaam. Njangalude reel-il thettu kandaal comment-il parayoo, njangal thiruthum.")
