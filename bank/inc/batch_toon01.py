# inc toon 01 (29 Nov): 2D story series "ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര", eps 1-4. Facts only from topics.FACTS_INC. Never promise selection, a grant or an amount; never say a scheme is open.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_INCUBATION, CTA_SCHEME = topics.CTA_INCUBATION, topics.CTA_SCHEME
SER = "ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര"

toon("ibx01", "grant_hunt", "A", {"A": "ആതിര", "B": "അപ്പൂപ്പൻ", "C": "അമൽ"}, "\"ആ സീഡ് ഫണ്ട്\nസ്കീമിൽ ഇന്ന്\nഅപേക്ഷിക്കാം!\"", [
 ("C", "ആതിരേ, യൂട്യൂബിൽ കണ്ടു. സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീമിൽ ഇന്നുതന്നെ അപേക്ഷിക്കാം!"),
 ("A", "അപ്പൂപ്പാ, അപ്പോ എന്റെ ചിരട്ട കപ്പ് പ്രോജക്ടിന് പണം റെഡി!"),
 ("B", "വീഡിയോ പഴയതാ മോളേ. ആ സ്കീം 2026 മെയ് 31-ന് പുതിയ അപേക്ഷകൾ നിർത്തി."),
 ("A", "അയ്യോ! അപ്പോ ഏത് സ്കീം തുറന്നിട്ടുണ്ടെന്ന് എങ്ങനെ അറിയും?"),
 ("B", "ഔദ്യോഗിക പേജിലെ ലൈവ് കോൾ നോക്കണം. വീഡിയോയുടെ തീയതി അല്ല, കോളിന്റെ തീയതി.")],
 dict(title="അപേക്ഷിക്കും മുമ്പ്", rows=[("സ്കീം ഇപ്പോൾ തുറന്നോ", "ഔദ്യോഗിക പേജ്"), ("ഗ്രാന്റോ ലോണോ ഇക്വിറ്റിയോ", "നോക്കണം"), ("അവസാന തീയതി", "കോളിൽ")], total=("പഴയ വീഡിയോ", "വിശ്വസിക്കരുത്")),
 ["സ്കീമിന്റെ പേര് കേട്ട് ഓടരുത്, ലൈവ് കോൾ നോക്കുക.", "അപേക്ഷിക്കും മുമ്പ് നിബന്ധനകൾ മുഴുവൻ വായിക്കുക."],
 "വീഡിയോയുടെ തീയതി അല്ല,\nകോളിന്റെ തീയതി", CTA_SCHEME, mentor="B", series=SER, ep=1, next="ചില ഗ്രാന്റുകൾ ഇൻകുബേറ്റർ വഴി മാത്രം", scene="home", theme="faq",
 cap_ml="സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീം 2026 മെയ് 31-ന് പുതിയ അപേക്ഷകൾ നിർത്തി. ഏത് സ്കീമിനും അപേക്ഷിക്കും മുമ്പ് ഔദ്യോഗിക പേജിൽ ലൈവ് കോൾ ഉണ്ടോ എന്ന് നോക്കൂ. പഴയ വീഡിയോ കണ്ട് ഓടിയിട്ടുണ്ടോ?",
 cap_en="The Startup India Seed Fund Scheme stopped taking new applications on 31 May 2026, but old videos still say 'apply today'. Before any scheme, check the live call on the official page: open or not, grant, loan or equity, and the last date. Ever chased an old video?",
 cap_mg="Startup India Seed Fund Scheme 2026 May 31-nu puthiya apekshakal nirthi. Ethu scheme-inum apekshikkum mumpu official page-il live call undo ennu nokku. Pazhaya video kandu odiyittundo?")

toon("ibx02", "lab_hardware", "B", {"A": "ആതിര", "B": "അപ്പൂപ്പൻ"}, "ഗ്രാന്റിന് നേരിട്ട്\nഅപേക്ഷിച്ചു.\nമറുപടി ഇല്ല", [
 ("A", "അപ്പൂപ്പാ, പ്രോട്ടോടൈപ്പ് ഗ്രാന്റിന് ഞാൻ നേരിട്ട് മെയിൽ അയച്ചു. ആരും മറുപടി തന്നില്ല."),
 ("B", "ചില ഗ്രാന്റുകൾ സ്റ്റാർട്ടപ്പിന് നേരിട്ട് അല്ല മോളേ, ഇൻകുബേറ്റർ വഴിയാണ് വരുന്നത്."),
 ("A", "ഉദാഹരണം?"),
 ("B", "നിധി പ്രയാസ് പ്രയാസ് സെന്ററുകൾ വഴി. ബയോടെക്കിലെ ബിഗ് ഗ്രാന്റ് പാർട്ണർ ഇൻകുബേറ്ററുകൾ വഴി."),
 ("A", "അപ്പോ ആദ്യം ശരിയായ ഇൻകുബേറ്റർ കണ്ടെത്തണം!")],
 dict(title="ഗ്രാന്റിലേക്കുള്ള വഴി", rows=[("ഏത് ഗ്രാന്റ്", "തിരിച്ചറിയുക"), ("ഏത് ഇൻകുബേറ്റർ വഴി", "നോക്കുക"), ("അവരുടെ കോൾ", "സമയത്ത്")], total=("നേരിട്ട് മെയിൽ", "വഴി തെറ്റി")),
 ["ഗ്രാന്റ് ആര് വഴിയാണ് വരുന്നതെന്ന് ആദ്യം അറിയുക.", "സെലക്ഷൻ ഉറപ്പില്ല; നല്ല അപേക്ഷയാണ് കയ്യിലുള്ളത്."],
 "ശരിയായ വാതിൽ\nആദ്യം കണ്ടെത്തൂ", CTA_INCUBATION, mentor="B", series=SER, ep=2, next="ഇൻകുബേറ്ററിന് കിട്ടിയ ഗ്രാന്റ് എന്റേതോ?", scene="office", theme="faq",
 cap_ml="ചില ഗ്രാന്റുകൾ ഇൻകുബേറ്റർ വഴി മാത്രം: നിധി പ്രയാസ് പ്രയാസ് സെന്ററുകൾ വഴി, ബയോടെക്കിലെ ബിഗ് ഗ്രാന്റ് പാർട്ണർ ഇൻകുബേറ്ററുകൾ വഴി. നേരിട്ട് മെയിൽ അയച്ചിട്ട് കാര്യമില്ല. നിങ്ങളുടെ പ്രോട്ടോടൈപ്പിന് ഏത് വഴി?",
 cap_en="Athira emailed a prototype grant directly and heard nothing. Some grants only reach startups through incubators: NIDHI-PRAYAS through PRAYAS centres, BIRAC BIG through partner incubators. Find the right door first. Which route fits your prototype?",
 cap_mg="Chila grant-ukal incubator vazhi maathram: NIDHI-PRAYAS PRAYAS centre-ukal vazhi, BIRAC BIG partner incubator-ukal vazhi. Nerittu mail ayachittu kaaryamilla. Ningalude prototype-inu ethu vazhi?")

toon("ibx03", "incubator_offer", "A", {"A": "ആതിര", "B": "അപ്പൂപ്പൻ", "C": "അമൽ"}, "\"ഇൻകുബേറ്ററിന്\nവലിയ ഗ്രാന്റ്!\nനമുക്ക് പങ്കുണ്ടോ?\"", [
 ("C", "ആതിരേ, നിന്റെ ഇൻകുബേറ്ററിന് വലിയ ഗ്രാന്റ് കിട്ടിയെന്ന് പത്രത്തിൽ. നിനക്കും കിട്ടുമല്ലോ!"),
 ("A", "അപ്പൂപ്പാ, ഞാൻ അവരോട് എന്റെ പങ്ക് ചോദിക്കട്ടെ?"),
 ("B", "അടൽ ഇൻകുബേഷൻ സെന്ററുകൾക്കുള്ള ഗ്രാന്റ് ഇൻകുബേറ്ററിനാണ് മോളേ, സ്റ്റാർട്ടപ്പിനല്ല."),
 ("B", "അത് കൊണ്ട് അവർ ലാബും മെന്ററിംഗും ഒരുക്കും. നിനക്ക് കിട്ടുന്നത് ആ സൗകര്യങ്ങളാണ്.")],
 dict(title="ആരുടെ പണം", rows=[("ഇൻകുബേറ്ററിനുള്ള ഗ്രാന്റ്", "ഇൻകുബേറ്ററിന്"), ("സ്റ്റാർട്ടപ്പിന്", "സൗകര്യങ്ങൾ"), ("സ്വന്തം ഗ്രാന്റ്", "വേറെ അപേക്ഷ")], total=("വാർത്ത കണ്ട് ചോദിക്കൽ", "വേണ്ട")),
 ["ഗ്രാന്റ് ആരുടെ പേരിലാണെന്ന് ആദ്യം വായിക്കുക.", "ലാബും മെന്ററിംഗും പരമാവധി ഉപയോഗിക്കുക."],
 "ഇൻകുബേറ്ററിന്റെ ഗ്രാന്റ്\nനിന്റെ ഗ്രാന്റ് അല്ല", CTA_INCUBATION, mentor="B", series=SER, ep=3, next="ഫണ്ട് ഓഫ് ഫണ്ട്സിൽ അപേക്ഷിക്കാമോ?", scene="teashop", theme="new",
 cap_ml="അടൽ ഇൻകുബേഷൻ സെന്ററുകൾക്കുള്ള ഗ്രാന്റ് ഇൻകുബേറ്ററിനാണ്, സ്റ്റാർട്ടപ്പിനല്ല. സ്റ്റാർട്ടപ്പിന് കിട്ടുന്നത് ലാബ്, മെന്ററിംഗ് പോലുള്ള സൗകര്യങ്ങൾ. നിങ്ങളുടെ ഇൻകുബേറ്ററിലെ സൗകര്യങ്ങൾ ഉപയോഗിക്കുന്നുണ്ടോ?",
 cap_en="The incubator's big grant made the news, so Athira wants her share. The AIM grant to Atal Incubation Centres goes to the incubator, not to its startups; what startups get is the lab, mentoring and support it pays for. Are you using yours?",
 cap_mg="Atal Incubation Centre-ukalkkulla grant incubator-inaanu, startup-inalla. Startup-inu kittunnathu lab, mentoring pole ulla saukaryangal. Ningalude incubator-ile saukaryangal upayogikkunnundo?")

toon("ibx04", "grant_hunt", "B", {"A": "ആതിര", "B": "അപ്പൂപ്പൻ"}, "\"ഫണ്ട് ഓഫ് ഫണ്ട്സ്\"\nഫോം എവിടെ?\nതിരഞ്ഞ് മടുത്തു", [
 ("A", "അപ്പൂപ്പാ, സ്റ്റാർട്ടപ്പ് ഇന്ത്യ ഫണ്ട് ഓഫ് ഫണ്ട്സ് ഫോം രണ്ട് ദിവസമായി തിരയുന്നു. കിട്ടുന്നില്ല."),
 ("B", "കിട്ടില്ല മോളേ. അത് ഗ്രാന്റ് അല്ല, സ്റ്റാർട്ടപ്പുകൾക്ക് നേരിട്ട് അപേക്ഷിക്കാനും പറ്റില്ല."),
 ("A", "പിന്നെ ആ പണം എങ്ങനെ സ്റ്റാർട്ടപ്പിൽ എത്തും?"),
 ("B", "സെബി രജിസ്റ്റർ ചെയ്ത ഫണ്ടുകൾ വഴി. അവർ ഇക്വിറ്റി എടുത്ത് നിക്ഷേപിക്കും.")],
 dict(title="ഫണ്ട് ഓഫ് ഫണ്ട്സ്", rows=[("ഗ്രാന്റ് ആണോ", "അല്ല"), ("നേരിട്ട് അപേക്ഷ", "ഇല്ല"), ("വഴി", "സെബി ഫണ്ടുകൾ")], total=("സ്റ്റാർട്ടപ്പ് കൊടുക്കുന്നത്", "ഇക്വിറ്റി")),
 ["സ്കീമിന്റെ പേരിൽ ഫണ്ട് ഉണ്ടെങ്കിലും അത് ഗ്രാന്റ് ആകണമെന്നില്ല.", "ഇക്വിറ്റി ഫണ്ടിംഗിന് ഡാറ്റ റൂമും പിച്ചും ഒരുക്കുക."],
 "പേരിൽ ഫണ്ട് ഉണ്ട്,\nഫോം ഇല്ല", CTA_SCHEME, mentor="B", series=SER, ep=4, next="ഇൻകുബേഷൻ എഗ്രിമെന്റിലെ ചെറിയ അക്ഷരങ്ങൾ", scene="home", theme="faq",
 cap_ml="സ്റ്റാർട്ടപ്പ് ഇന്ത്യ ഫണ്ട് ഓഫ് ഫണ്ട്സ് ഗ്രാന്റ് അല്ല. സെബി രജിസ്റ്റർ ചെയ്ത ഫണ്ടുകൾ വഴി ഇക്വിറ്റി നിക്ഷേപമായാണ് പണം എത്തുന്നത്; നേരിട്ട് അപേക്ഷിക്കാൻ പറ്റില്ല. നിങ്ങളും ഫോം തിരഞ്ഞിട്ടുണ്ടോ?",
 cap_en="Athira spent two days hunting for a Fund of Funds application form. There isn't one: Startup India Fund of Funds is not a grant, it invests through SEBI-registered funds that take equity, and startups can't apply directly. Did you search for it too?",
 cap_mg="Startup India Fund of Funds grant alla. SEBI register cheytha fund-ukal vazhi equity nikshepamaayaanu panam ethunnathu; nerittu apekshikkaan pattilla. Ningalum form thiranjittundo?")
