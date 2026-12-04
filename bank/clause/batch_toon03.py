# clause toon 03 (4 Dec, 08:17 refill, helper B): "ഷെറിന്റെ കരാർ പാഠങ്ങൾ" eps 7-8, SHORT format (max 4 lines).
# ep7 unlimited indemnity, deeper: indirect losses (angle 4); ep8 exclusivity with no target, from the supplier's side (angle 7).
# Facts only from topics.FACTS_CLAUSE. General information, not legal advice; never "court-proof", no stamp duty or interest figures, never a dispute outcome.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "ഷെറിന്റെ കരാർ പാഠങ്ങൾ"

toon("clx07", "about_to_sign", "A", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ"}, "ലൈറ്റ് പോയാൽ\nഹോട്ടലിന്റെ മുഴുവൻ\nനഷ്ടവും ഞാനോ?", [
 ("A", "അപ്പൂപ്പാ, ലൈറ്റിംഗ് കരാർ. ലൈറ്റ് പോയാൽ ഹോട്ടലിന് പോകുന്ന ബിസിനസും ഞാൻ നികത്തണം!"),
 ("B", "മോളേ, അത് പരോക്ഷ നഷ്ടം: പിന്നാലെ വരുന്ന കച്ചവട നഷ്ടം. അത് ഒഴിവാക്കാൻ ചോദിക്ക്."),
 ("A", "ബാക്കി നഷ്ടത്തിനോ?"),
 ("B", "ബാധ്യതയ്ക്ക് പരിധി, സാധാരണ ഈ ജോലിക്ക് കിട്ടുന്ന തുക വരെ. അതില്ലാതെ ഒപ്പിടല്ലേ.")],
 dict(title="ഇൻഡെംനിറ്റി വരിയിൽ", rows=[("നേരിട്ടുള്ള നഷ്ടം", "പരിധി വെച്ച്"), ("പരോക്ഷ നഷ്ടം", "ഒഴിവാക്കുക"), ("പരിധി", "കിട്ടുന്ന തുക വരെ")], total=("ഒപ്പിന് മുമ്പ്", "പരിധി എഴുതി വാങ്ങുക")),
 ["ചെറിയ ജോലിക്ക് അതിരില്ലാത്ത ബാധ്യത വേണ്ട.", "സംശയമുള്ള വരി ഒരു നിയമ വിദഗ്ധനെ കാണിക്കുക."],
 "ലൈറ്റ് നിന്റേത്,\nഹോട്ടലിന്റെ കച്ചവടം അല്ല", topics.CTA_CLAUSE, mentor="B", series=SER, ep=7, next="\"ഞങ്ങളുടെ കൂടെ മാത്രം\" കരാർ", scene="office", theme="faq",
 cap_ml="കരാറിൽ \"എല്ലാ നഷ്ടവും നിങ്ങൾ നികത്തണം\" എന്നുണ്ടോ? ഇൻഡെംനിറ്റി (നഷ്ടം നികത്താമെന്ന വാക്ക്) ഒപ്പിടും മുമ്പ് രണ്ട് കാര്യം ചോദിക്കുക: ബാധ്യതയ്ക്ക് പരിധി, സാധാരണ കരാറിൽ കിട്ടുന്ന തുക വരെ; പരോക്ഷ നഷ്ടം (പിന്നാലെ വരുന്ന കച്ചവട നഷ്ടം പോലുള്ളവ) ഒഴിവാക്കൽ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ പരിധി ഉണ്ടോ?",
 cap_en="Does your contract say you cover every loss? Before signing an indemnity (a promise to make good the other side's losses), ask for two things: a cap on liability, usually up to what you're paid under the contract, and an exclusion of indirect losses such as the lost business that follows a problem. General information, not legal advice. Does yours have a cap?",
 cap_mg="Karaaril \"ella nashtavum ningal nikatthanam\" ennundo? Indemnity (nashtam nikatthaamenna vaakku) oppidum mumbu randu kaaryam chodikkuka: baadhyathaykku paridhi, saadhaarana karaaril kittunna thuka vare; paroksha nashtam (pinnaale varunna kachavada nashtam polullava) ozhivaakkal. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude karaaril paridhi undo?")

toon("clx08", "about_to_sign", "B", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ"}, "\"ഞങ്ങൾ മാത്രം\"\nപക്ഷേ ഒരു ഇവന്റും\nഉറപ്പില്ല", [
 ("A", "അപ്പൂപ്പാ, ഒരു കാറ്ററർ പറയുന്നു: രണ്ട് വർഷം ഞാൻ അവരുടെ കൂടെ മാത്രം ഇവന്റ് ചെയ്യണം."),
 ("B", "മോളേ, കൊടുക്കാം. പക്ഷേ പകരം അവർ വർഷം എത്ര ഇവന്റ് തരും എന്ന ടാർഗറ്റ് എഴുതണം."),
 ("A", "ടാർഗറ്റ് എത്തിയില്ലെങ്കിൽ?"),
 ("B", "അപ്പോൾ എക്സ്ക്ലൂസിവിറ്റി തീരും, നിനക്ക് മറ്റുള്ളവരുടെ കൂടെയും പോകാം. അതും എഴുതണം.")],
 dict(title="എക്സ്ക്ലൂസീവ് കരാറിൽ", rows=[("അവരുടെ കൂടെ മാത്രം", "ടാർഗറ്റ് ഉണ്ടെങ്കിൽ"), ("ടാർഗറ്റ് ഇല്ലെങ്കിൽ", "കൈ കെട്ടും"), ("എത്തിയില്ലെങ്കിൽ", "എക്സ്ക്ലൂസിവിറ്റി തീരും")], total=("ഒപ്പിന് മുമ്പ്", "ടാർഗറ്റ് എഴുതൂ")),
 ["കൂടെ മാത്രം എന്നതിന് പകരം ഉറപ്പുള്ള ജോലി ചോദിക്കുക.", "ടാർഗറ്റ് എത്തിയില്ലെങ്കിൽ പുറത്തുപോകാനുള്ള വഴി എഴുതുക."],
 "കൈ കെട്ടുന്നെങ്കിൽ\nജോലിയും ഉറപ്പാക്കണം", topics.CTA_REDFLAG, mentor="B", series=SER, ep=8, next="ക്ലയന്റ് ലിസ്റ്റും രഹസ്യ വരിയും", scene="shop", theme="faq",
 cap_ml="\"ഞങ്ങളുടെ കൂടെ മാത്രം ജോലി ചെയ്യണം\" എന്ന എക്സ്ക്ലൂസിവിറ്റി ക്ലോസ് കണ്ടോ? പകരം അവർ തരുന്ന ജോലിയുടെ ടാർഗറ്റ് എഴുതി വാങ്ങുക; ടാർഗറ്റ് എത്തിയില്ലെങ്കിൽ എക്സ്ക്ലൂസിവിറ്റി തീരും എന്നും എഴുതുക. ടാർഗറ്റ് ഇല്ലാത്ത എക്സ്ക്ലൂസിവിറ്റി നിങ്ങളുടെ കൈ കെട്ടും. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങൾ ഇങ്ങനെ ഒപ്പിട്ടിട്ടുണ്ടോ?",
 cap_en="Asked to work only with one partner? An exclusivity clause with no target ties your hands. Get the work they will give you written as a target, and write that exclusivity ends if the target is missed. General information, not legal advice. Have you signed one like this?",
 cap_mg="\"Njangalude koode maathram joli cheyyanam\" enna exclusivity clause kando? Pakaram avar tharunna joliyude target ezhuthi vaanguka; target etthiyillenkil exclusivity theerum ennum ezhuthuka. Target illaattha exclusivity ningalude kai kettum. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningal ingane oppittittundo?")
