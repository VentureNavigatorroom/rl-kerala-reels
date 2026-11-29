# esop toon 01 (30 Nov): 2D story series "ഫർഹാനയുടെ ESOP കഥ", eps 1-4. Facts only from topics.FACTS_ESOP (ep4 also FACTS_SWEAT: ESOPs only for employees and directors). Never promise option value, a payout, a valuation or tax savings; no price or fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_ESOP, CTA_OPTIONS = topics.CTA_ESOP, topics.CTA_OPTIONS
SER = "ഫർഹാനയുടെ ESOP കഥ"

toon("esx01", "esop_employee", "A", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ"}, "\"ESOP കത്ത് കിട്ടി!\nഞാൻ ഇനി\nകമ്പനി മുതലാളി!\"", [
 ("A", "ഉമ്മൂമ്മാ, ഓഫീസിൽ നിന്ന് ESOP കത്ത് കിട്ടി. ഞാനും ഇനി ഷെയർഹോൾഡർ!"),
 ("B", "പതുക്കെ മോളേ. ESOP എന്നാൽ പിന്നീട് നിശ്ചിത നിരക്കിൽ ഷെയർ വാങ്ങാനുള്ള അവകാശമാണ്. ഷെയർ അല്ല."),
 ("A", "അപ്പോ ഈ കത്തിന്റെ അർത്ഥം?"),
 ("B", "ഇത് ഗ്രാന്റ്, വാഗ്ദാനം കിട്ടിയ ദിവസം. പിന്നെ വെസ്റ്റിംഗ്, അവകാശം ഉറയ്ക്കുന്ന ദിവസം. പിന്നെ എക്സർസൈസ്."),
 ("B", "എക്സർസൈസ് ചെയ്ത് നിരക്ക് കൊടുത്ത് വാങ്ങുമ്പോഴാണ് ഷെയർ നിന്റേതാകുന്നത്."),
 ("A", "അപ്പോ ഞാൻ ഇപ്പോ മുതലാളി അല്ല, മുതലാളി ആകാനുള്ള ക്യൂവിലാണ്!")],
 dict(title="ESOP-ന്റെ മൂന്ന് പടി", rows=[("ഗ്രാന്റ്", "അവകാശം വാഗ്ദാനം"), ("വെസ്റ്റിംഗ്", "അവകാശം ഉറയ്ക്കുന്നു"), ("എക്സർസൈസ്", "നിശ്ചിത നിരക്കിൽ വാങ്ങൽ")], total=("ഷെയർ കയ്യിൽ", "എക്സർസൈസിന് ശേഷം")),
 ["കത്തിലെ ഗ്രാന്റ് തീയതിയും വെസ്റ്റിംഗ് തീയതിയും നോക്കുക.", "ഓപ്ഷൻ ഷെയർ അല്ല; വാങ്ങാനുള്ള അവകാശം മാത്രം."],
 "ഓപ്ഷൻ ഷെയർ അല്ല,\nവാങ്ങാനുള്ള അവകാശം", CTA_ESOP, mentor="B", series=SER, ep=1, next="ആറ് മാസം കഴിഞ്ഞു, വെസ്റ്റ് ആയോ?", scene="home", theme="faq",
 cap_ml="ESOP (എംപ്ലോയി സ്റ്റോക്ക് ഓപ്ഷൻ പ്ലാൻ) കിട്ടിയാൽ ഉടനെ ഷെയർ കിട്ടില്ല. ഗ്രാന്റ്, വെസ്റ്റിംഗ്, എക്സർസൈസ് എന്ന മൂന്ന് പടി കഴിഞ്ഞാണ് ഷെയർ നിങ്ങളുടേതാകുന്നത്. നിങ്ങളുടെ കത്തിൽ ഏത് തീയതികളുണ്ട്?",
 cap_en="Farhana got her ESOP grant letter and thinks she's a shareholder now. An ESOP is only the option to buy shares later at a fixed exercise price: grant is the promise, vesting is when the right becomes yours, exercise is when you actually buy. Which dates are in your letter?",
 cap_mg="ESOP (employee stock option plan) kittiyaal udane share kittilla. Grant, vesting, exercise enna moonnu padi kazhinjaanu share ningaludethaakunnathu. Ningalude kathil ethu theeyathikal undu?")

toon("esx02", "esop_employee", "B", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ"}, "ആറ് മാസം\nകഴിഞ്ഞു.\nഇനിയും വെസ്റ്റ് ആയില്ലേ?", [
 ("A", "ഉമ്മൂമ്മാ, ജോയിൻ ചെയ്ത് ആറ് മാസമായി. ESOP ഇതുവരെ വെസ്റ്റ് ആയില്ലെന്ന് എച്ച്ആർ പറയുന്നു."),
 ("B", "നിയമം അങ്ങനെയാ മോളേ. ഗ്രാന്റിനും വെസ്റ്റിംഗിനും ഇടയിൽ കുറഞ്ഞത് ഒരു വർഷം വേണം."),
 ("A", "കമ്പനി എന്നോട് പറ്റിച്ചതല്ലേ?"),
 ("B", "അല്ല. കമ്പനീസ് ആക്ടിലെ ESOP നിയമത്തിലുള്ള കുറഞ്ഞ കാലമാണ് അത്. കമ്പനിക്ക് അതിലും കൂടുതൽ വെക്കാം."),
 ("A", "അപ്പോ ഒരു വർഷം ക്ഷമ, പിന്നെ കത്തിലെ ഷെഡ്യൂൾ നോക്കാം.")],
 dict(title="വെസ്റ്റിംഗ് എപ്പോൾ", rows=[("ഗ്രാന്റ് തീയതി", "കത്തിൽ"), ("കുറഞ്ഞ കാത്തിരിപ്പ്", "ഒരു വർഷം"), ("ബാക്കി ഷെഡ്യൂൾ", "സ്കീമിൽ")], total=("ആറ് മാസത്തിൽ വെസ്റ്റിംഗ്", "നിയമം അനുവദിക്കില്ല")),
 ["ഗ്രാന്റിന് ശേഷം കുറഞ്ഞത് ഒരു വർഷം കഴിഞ്ഞേ വെസ്റ്റിംഗ് ഉള്ളൂ.", "സ്കീമിലെ ഷെഡ്യൂൾ ചോദിച്ച് വാങ്ങി വായിക്കുക."],
 "ആദ്യം ഒരു വർഷം,\nപിന്നെ ഷെഡ്യൂൾ", CTA_ESOP, mentor="B", series=SER, ep=2, next="DPIIT ഉണ്ട്, നികുതി മാറ്റിവെക്കാമോ?", scene="office", theme="faq",
 cap_ml="ESOP ഗ്രാന്റിനും വെസ്റ്റിംഗിനും ഇടയിൽ കുറഞ്ഞത് ഒരു വർഷം വേണമെന്നാണ് നിയമം (കമ്പനീസ് ആക്ട് സെക്ഷൻ 62(1)(b), റൂൾ 12). ബാക്കി ഷെഡ്യൂൾ നിങ്ങളുടെ കമ്പനിയുടെ സ്കീമിലുണ്ട്. നിങ്ങളുടേത് എത്ര വർഷത്തെ ഷെഡ്യൂളാണ്?",
 cap_en="Six months in, Farhana's options haven't vested and she feels cheated. The law requires at least one year between grant and vesting under Section 62(1)(b) and Rule 12; the company's scheme can set a longer schedule. What does your schedule say?",
 cap_mg="ESOP grant-inum vesting-inum idayil kuranjathu oru varsham venamennaanu niyamam (Companies Act Section 62(1)(b), Rule 12). Baakki schedule ningalude company-yude scheme-il undu. Ningaludethu ethra varshathe schedule aanu?")

toon("esx03", "esop_employee", "A", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ"}, "\"DPIIT ഉണ്ടല്ലോ,\nനികുതി\nപിന്നെ മതി!\"", [
 ("A", "ഉമ്മൂമ്മാ, എക്സർസൈസ് ചെയ്യാൻ പോകുന്നു. കമ്പനിക്ക് ഡിപിഐഐടി ഉണ്ട്, അപ്പോ നികുതി പിന്നെ മതിയല്ലോ?"),
 ("B", "ഡിപിഐഐടി എന്നാൽ കേന്ദ്രത്തിന്റെ സ്റ്റാർട്ടപ്പ് അംഗീകാരം മോളേ. അത് മാത്രം പോരാ."),
 ("A", "പിന്നെ എന്ത് വേണം?"),
 ("B", "ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിന്റെ സർട്ടിഫിക്കറ്റ്. പുതിയ ആദായനികുതി നിയമത്തിലെ സെക്ഷൻ 140, പഴയ 80-IAC."),
 ("B", "അത് ഉള്ള യോഗ്യതയുള്ള സ്റ്റാർട്ടപ്പിലെ ജീവനക്കാർക്കേ എക്സർസൈസിലെ നികുതി മാറ്റിവെക്കാൻ പറ്റൂ."),
 ("A", "അപ്പോ ആദ്യം എച്ച്ആറിനോട് ഒറ്റ ചോദ്യം: ആ സർട്ടിഫിക്കറ്റ് ഉണ്ടോ?")],
 dict(title="നികുതി മാറ്റിവെക്കാൻ", rows=[("ഡിപിഐഐടി മാത്രം", "പോരാ"), ("ഐഎംബി സർട്ടിഫിക്കറ്റ്", "വേണം"), ("നിയമം", "സെക്ഷൻ 140")], total=("സർട്ടിഫിക്കറ്റ് ഇല്ലെങ്കിൽ", "എക്സർസൈസിൽ നികുതി")),
 ["എക്സർസൈസിന് മുമ്പ് ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉണ്ടോ എന്ന് രേഖാമൂലം ചോദിക്കുക.", "ഊഹം വെച്ച് നികുതി പ്ലാൻ ചെയ്യരുത്."],
 "ഡിപിഐഐടി അംഗീകാരം,\nഐഎംബി ഇളവ്", CTA_OPTIONS, mentor="B", series=SER, ep=3, next="ആപ്പ് ഉണ്ടാക്കുന്ന ഏജൻസിക്ക് ESOP കൊടുക്കാമോ?", scene="teashop", theme="new",
 cap_ml="ESOP എക്സർസൈസ് ചെയ്യുമ്പോഴുള്ള നികുതി മാറ്റിവെക്കാൻ DPIIT (കേന്ദ്രത്തിന്റെ സ്റ്റാർട്ടപ്പ് അംഗീകാരം) മാത്രം പോരാ. ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിന്റെ (IMB) സർട്ടിഫിക്കറ്റ് വേണം: ആദായനികുതി നിയമം 2025 സെക്ഷൻ 140, പഴയ 80-IAC. നിങ്ങളുടെ കമ്പനിക്ക് അതുണ്ടോ?",
 cap_en="Her company has DPIIT recognition, so Farhana assumes she can pay the exercise tax later. DPIIT alone is not enough: only employees of eligible startups holding the Inter-Ministerial Board (IMB) certificate under Section 140 of the Income-tax Act, 2025 (earlier 80-IAC) can defer it. Have you asked HR?",
 cap_mg="ESOP exercise cheyyumbol ulla tax maattivekkaan DPIIT (kendrathinte startup angeekaaram) maathram poraa. Inter-Ministerial Board (IMB) certificate venam: Income-tax Act 2025 Section 140, pazhaya 80-IAC. Ningalude company-kku athundo?")

toon("esx04", "first_hires", "B", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ", "C": "ദീപക്"}, "\"പണം വേണ്ട,\nനിങ്ങളുടെ ESOP\nതന്നാൽ മതി\"", [
 ("C", "ഫർഹാനേ, നിങ്ങളുടെ ആപ്പ് എന്റെ ഏജൻസി ചെയ്യാം. പണത്തിന് പകരം ESOP തന്നാൽ മതി."),
 ("A", "ഉമ്മൂമ്മാ, ഇത് ബോസിനോട് പറയട്ടെ? നല്ല ഡീൽ അല്ലേ?"),
 ("B", "ESOP ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമുള്ളതാണ് മോളേ. പുറത്തുള്ള ഏജൻസിക്ക് പറ്റില്ല."),
 ("C", "അപ്പോ എനിക്ക് ഷെയർ കിട്ടാൻ ഒരു വഴിയും ഇല്ലേ?"),
 ("B", "ശരിയായ മൂല്യനിർണയവും അംഗീകാരവും ഉള്ള ഷെയർ ഇഷ്യൂ പോലുള്ള വേറെ വഴികളുണ്ട്. ESOP എന്ന പേരിൽ അല്ല."),
 ("A", "അപ്പോ ESOP ടീമിനുള്ളത്, ഏജൻസിക്ക് കരാർ.")],
 dict(title="ESOP ആർക്ക്", rows=[("ജീവനക്കാർ", "പറ്റും"), ("ഡയറക്ടർമാർ", "നിബന്ധനകളോടെ"), ("പുറത്തെ ഏജൻസി", "പറ്റില്ല")], total=("ഏജൻസിക്ക്", "വേറെ നിയമ വഴി")),
 ["ESOP കൊടുക്കും മുമ്പ് ആൾ ജീവനക്കാരനോ ഡയറക്ടറോ എന്ന് നോക്കുക.", "ഏജൻസിയുമായുള്ള ഇടപാട് രേഖാമൂലമുള്ള കരാറിൽ മാത്രം."],
 "ESOP ടീമിന്,\nഏജൻസിക്ക് കരാർ", CTA_ESOP, mentor="B", series=SER, ep=4, next="ESOP പൂൾ ഫൗണ്ടറുടെ ശതമാനം കുറയ്ക്കുമോ?", scene="shop", theme="crm",
 cap_ml="ESOP ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം; ആപ്പ് ഉണ്ടാക്കുന്ന പുറത്തെ ഏജൻസിക്ക് ESOP നൽകാൻ പറ്റില്ല. അവർക്ക് ശരിയായ മൂല്യനിർണയത്തോടെയുള്ള ഷെയർ ഇഷ്യൂ പോലുള്ള വേറെ വഴികളാണ്. നിങ്ങളോട് ആരെങ്കിലും ESOP ചോദിച്ചിട്ടുണ്ടോ?",
 cap_en="A friend's agency offers to build the app in exchange for ESOPs. ESOPs are only for employees and directors, not outside agencies; for an agency the route is something else, such as a properly valued share issue with the right approvals. Has a vendor ever asked you for ESOPs?",
 cap_mg="ESOP jeevanakkaarkkum directors-inum maathram; app undaakkunna purathe agency-kku ESOP nalkaan pattilla. Avarkku shariyaaya valuation-ode ulla share issue pole ulla vere vazhikalaanu. Ningalodu aarenkilum ESOP chodichittundo?")
