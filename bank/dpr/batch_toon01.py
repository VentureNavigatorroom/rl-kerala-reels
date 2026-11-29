# dpr toon 01 (30 Nov): 2D story series "ജോബിയുടെ ലോൺ ഫയൽ", eps 1-4. Facts only from topics.FACTS_DPR. Never promise a loan, sanction, subsidy or timeline; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR
SER = "ജോബിയുടെ ലോൺ ഫയൽ"

toon("dpx01", "term_loan", "A", {"A": "ജോബി", "B": "അമ്മൂമ്മ"}, "\"ഇന്റർനെറ്റിലെ\nറിപ്പോർട്ട് ഫോർമാറ്റ്\nമതിയല്ലോ!\"", [
 ("A", "അമ്മൂമ്മേ, ബേക്കറി ലോണിന് ഇന്റർനെറ്റിൽ നിന്ന് ഒരു പ്രോജക്ട് റിപ്പോർട്ട് ഫോർമാറ്റ് കിട്ടി. അത് മതിയല്ലോ?"),
 ("B", "പ്രോജക്ട് റിപ്പോർട്ട് എന്നാൽ എന്താണെന്ന് അറിയാമോ മോനേ? നിന്റെ മുഴുവൻ പ്ലാനും ബാങ്കിന് ഒറ്റ ഫയലിൽ."),
 ("A", "അതെ, എല്ലാ ബാങ്കിനും ഒരേ ഫോർമാറ്റ് അല്ലേ?"),
 ("B", "അല്ല. എല്ലാ ലോണിനും ഒരേ ഔദ്യോഗിക ഫോർമാറ്റ് ഇല്ല. ബാങ്കിന്റെയോ സ്കീമിന്റെയോ ചെക്ക്ലിസ്റ്റ് ആദ്യം വാങ്ങണം."),
 ("A", "അപ്പോ ആദ്യം ബാങ്കിൽ പോയി അവരുടെ ലിസ്റ്റ് ചോദിക്കാം.")],
 dict(title="റിപ്പോർട്ടിന് മുമ്പ്", rows=[("ബാങ്കിന്റെ ചെക്ക്ലിസ്റ്റ്", "ആദ്യം"), ("സ്കീമിന്റെ ടെംപ്ലേറ്റ്", "ഉണ്ടോ നോക്കുക"), ("ഇന്റർനെറ്റ് ഫോർമാറ്റ്", "ഉദാഹരണം മാത്രം")], total=("ഒരേ ഫോർമാറ്റ് എല്ലായിടത്തും", "ഇല്ല")),
 ["കടലാസ് ചോദിക്കുന്നയാളുടെ ലിസ്റ്റ് ആദ്യം വാങ്ങുക.", "റിപ്പോർട്ട് നിന്റെ സ്വന്തം കണക്കുകൾ കൊണ്ടാകണം."],
 "ഫോർമാറ്റ് അല്ല,\nചെക്ക്ലിസ്റ്റ് ആദ്യം", CTA_PROJECTREPORT, mentor="B", series=SER, ep=1, next="ബാങ്ക് ചോദിച്ച 'ഡിഎസ്സിആർ' എന്താ?", scene="home", theme="faq",
 cap_ml="പ്രോജക്ട് റിപ്പോർട്ട് നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ ബാങ്കിനോ സ്കീമിനോ വേണ്ടി ഒരു ഫയലിൽ. എല്ലാ ലോണിനും ഒരേ ഔദ്യോഗിക ഫോർമാറ്റ് ഇല്ല; ബാങ്കിന്റെയോ സ്കീമിന്റെയോ ചെക്ക്ലിസ്റ്റ് ആദ്യം വാങ്ങൂ. നിങ്ങൾ ഏത് ബാങ്കിലാണ്?",
 cap_en="Joby downloaded a project report format from the internet for his bakery loan. A project report puts your whole plan in one file for a bank or scheme, but there's no single official format for every loan: get the lender's or scheme's checklist first. Which bank are you approaching?",
 cap_mg="Project report ningalude business plan bank-ino scheme-ino vendi oru file-il. Ella loan-inum ore official format illa; bank-inteyo scheme-inteyo checklist aadyam vaangoo. Ningal ethu bank-ilaanu?")

toon("dpx02", "term_loan", "B", {"A": "ജോബി", "B": "അമ്മൂമ്മ"}, "മാനേജർ ചോദിച്ചു:\n\"ഡിഎസ്സിആർ എത്ര?\"\nഞാൻ മിണ്ടിയില്ല", [
 ("A", "അമ്മൂമ്മേ, ബാങ്ക് മാനേജർ ഡിഎസ്സിആർ എത്രയെന്ന് ചോദിച്ചു. ഞാൻ ചിരിച്ചു നിന്നു."),
 ("B", "ഡെറ്റ് സർവീസ് കവറേജ് റേഷ്യോ. ലളിതമായി: ലോൺ അടവിന് നിന്റെ ബിസിനസിന്റെ വരുമാനം എത്ര മതിയാകും."),
 ("A", "അതായത് മാസ അടവ് കഴിഞ്ഞും കയ്യിൽ ബാക്കി ഉണ്ടോ എന്ന്?"),
 ("B", "അതുതന്നെ. തിരിച്ചടയ്ക്കാൻ പറ്റുമോ എന്ന് ബാങ്ക് നോക്കുന്നത് ഇതിലൂടെയാണ്."),
 ("A", "അപ്പോ വരുമാനം കണക്കാക്കുന്നത് സത്യസന്ധമായി വേണം!")],
 dict(title="ഡിഎസ്സിആർ ലളിതമായി", rows=[("ബിസിനസിന്റെ വരുമാനം", "ഒരു വശം"), ("ലോൺ അടവ്", "മറുവശം"), ("ബാക്കി ഉണ്ടോ", "ബാങ്ക് നോക്കും")], total=("ചോദ്യം", "തിരിച്ചടയ്ക്കാമോ")),
 ["അടവ് കഴിഞ്ഞുള്ള ബാക്കിയാണ് ബാങ്കിന്റെ ആശ്വാസം.", "അറിയാത്ത വാക്ക് കേട്ടാൽ ചോദിക്കാൻ മടിക്കരുത്."],
 "ലോൺ അടവ് കഴിഞ്ഞും\nബാക്കി വേണം", CTA_DPR, mentor="B", series=SER, ep=2, next="വിൽപ്പന ഇരട്ടിയാക്കി എഴുതിയാൽ?", scene="shop", theme="faq",
 cap_ml="ഡിഎസ്സിആർ (ഡെറ്റ് സർവീസ് കവറേജ് റേഷ്യോ) ലളിതമായി: ലോൺ അടവിന് ബിസിനസിന്റെ വരുമാനം എത്ര മതിയാകും. തിരിച്ചടയ്ക്കാൻ പറ്റുമോ എന്ന് ബാങ്കുകൾ പലപ്പോഴും നോക്കുന്നത് ഇതിലൂടെ. ഈ വാക്ക് ആദ്യമായി കേട്ടോ?",
 cap_en="The manager asked Joby for his DSCR and he just smiled. DSCR, the debt service coverage ratio, simply asks whether the business earns enough to cover the loan instalments. Banks often look at it to judge repayment. First time hearing it?",
 cap_mg="DSCR (debt service coverage ratio) lalithamaayi: loan adavinu business-inte varumaanam ethra mathiyaakum. Thiricchadaykkaan pattumo ennu bank-ukal palappozhum nokkunnathu ithiloode. Ee vaakku aadyamaayi ketto?")

toon("dpx03", "pmegp_dpr", "A", {"A": "ജോബി", "B": "അമ്മൂമ്മ", "C": "ഷിനോജ്"}, "\"വിൽപ്പന കൂട്ടി\nഎഴുതിയാൽ\nലോൺ വലുതാകും!\"", [
 ("C", "ജോബീ, റിപ്പോർട്ടിൽ വിൽപ്പന കൂട്ടി എഴുതിക്കോ. ലോൺ വലുതാകും, ആര് നോക്കാനാ!"),
 ("A", "അമ്മൂമ്മേ, ഷിനോജ് പറഞ്ഞത് ശരിയാണോ?"),
 ("B", "ബാങ്ക് നോക്കും മോനേ. പൊക്കിയ വിൽപ്പന കണക്കാണ് ചോദ്യങ്ങൾക്കും നിരസിക്കലിനും ഒരു പ്രധാന കാരണം."),
 ("A", "അപ്പോ ഇപ്പോഴത്തെ ഓർഡറുകളിൽ നിന്ന് തുടങ്ങാം."),
 ("B", "അതെ. എല്ലാ പേജിലും കണക്ക് ഒന്നായിരിക്കണം.")],
 dict(title="വിൽപ്പന കണക്ക്", rows=[("ഇപ്പോഴത്തെ ഓർഡറുകൾ", "അടിസ്ഥാനം"), ("വളർച്ച", "കാരണത്തോടെ"), ("എല്ലാ പേജിലും", "ഒരേ കണക്ക്")], total=("പൊക്കിയ കണക്ക്", "ചോദ്യം വരും")),
 ["കണക്ക് പൊക്കിയാൽ വിശ്വാസം താഴും.", "ഓരോ സംഖ്യയ്ക്കും ഒരു കാരണം പറയാൻ കഴിയണം."],
 "കണക്ക് പൊക്കിയാൽ\nവിശ്വാസം താഴും", CTA_DPR, mentor="B", series=SER, ep=3, next="വർക്കിംഗ് ക്യാപിറ്റലിന് 'സിഎംഎ' വേണോ?", scene="teashop", theme="crm",
 cap_ml="പ്രോജക്ട് റിപ്പോർട്ടിൽ വിൽപ്പന പൊക്കി എഴുതുന്നത് ബാങ്കിന്റെ ചോദ്യങ്ങൾക്കും നിരസിക്കലിനും ഒരു സാധാരണ കാരണം. ഇപ്പോഴത്തെ ഓർഡറുകളിൽ നിന്ന് തുടങ്ങി, എല്ലാ പേജിലും ഒരേ കണക്ക്. നിങ്ങളുടെ കണക്ക് എവിടെ നിന്നാണ്?",
 cap_en="A friend told Joby to inflate sales so the loan gets bigger. Inflated sales projections are a common reason for questions or rejection. Start from real orders, explain every growth number, and keep the figures the same on every page. Where do your numbers come from?",
 cap_mg="Project report-il vilpana pokki ezhuthunnathu bank-inte chodyangalkkum nirasikkalinum oru saadhaarana kaaranam. Ippozhathe order-ukalil ninnu thudangi, ella page-ilum ore kanakku. Ningalude kanakku evide ninnaanu?")

toon("dpx04", "working_capital", "B", {"A": "ജോബി", "B": "അമ്മൂമ്മ"}, "മാവിനും പഞ്ചസാരയ്ക്കും\nലോൺ ചോദിച്ചപ്പോൾ\n\"സിഎംഎ കൊണ്ടുവരൂ\"", [
 ("A", "അമ്മൂമ്മേ, ദിവസേനയുള്ള സാധനങ്ങൾക്ക് വർക്കിംഗ് ക്യാപിറ്റൽ ചോദിച്ചു. ബാങ്ക് സിഎംഎ ഡാറ്റ വേണമെന്ന്."),
 ("B", "വർക്കിംഗ് ക്യാപിറ്റൽ എന്നാൽ ദിവസേന കച്ചവടം ഓടിക്കാനുള്ള പണം. സിഎംഎ ഡാറ്റ അതിന്റെ വിശദമായ കണക്കുകൾ."),
 ("A", "അത് ഞാൻ തന്നെ ഉണ്ടാക്കണോ?"),
 ("B", "സാധാരണ ഒരു സിഎ തയ്യാറാക്കുകയോ സർട്ടിഫൈ ചെയ്യുകയോ ചെയ്യും. വലിയ ലോണുകൾക്കും ബാങ്ക് ചോദിക്കാം."),
 ("A", "അപ്പോ സ്റ്റോക്കിന്റെയും കടത്തിന്റെയും കണക്ക് ഇപ്പോഴേ ശരിയാക്കാം.")],
 dict(title="വർക്കിംഗ് ക്യാപിറ്റൽ ഫയൽ", rows=[("സ്റ്റോക്ക് കണക്ക്", "ശരിയായി"), ("കിട്ടാനുള്ള പണം", "ലിസ്റ്റ്"), ("സിഎംഎ ഡാറ്റ", "സിഎ വഴി")], total=("ലോൺ ഉറപ്പ്", "ബാങ്ക് തീരുമാനിക്കും")),
 ["ദിവസേനയുള്ള കണക്ക് ശരിയെങ്കിൽ ഫയലും ശരിയാകും.", "ലോൺ കിട്ടുമെന്ന് ആരും ഉറപ്പ് പറയില്ല; ഫയൽ നന്നാക്കാം."],
 "ദിവസക്കണക്ക് ശരിയെങ്കിൽ\nഫയലും ശരി", CTA_PROJECTREPORT, mentor="B", series=SER, ep=4, next="ഒരു റിപ്പോർട്ട് ബാങ്കിനും സ്കീമിനും?", scene="office", theme="faq",
 cap_ml="വർക്കിംഗ് ക്യാപിറ്റൽ (ദിവസേന കച്ചവടം ഓടിക്കാനുള്ള പണം) ലോണിനോ വലിയ ലോണിനോ ബാങ്ക് സിഎംഎ ഡാറ്റ ചോദിക്കാം; സാധാരണ ഒരു സിഎ തയ്യാറാക്കുകയോ സർട്ടിഫൈ ചെയ്യുകയോ ചെയ്യും. നിങ്ങളുടെ സ്റ്റോക്ക് കണക്ക് റെഡിയാണോ?",
 cap_en="Joby asked for a working capital loan for flour and sugar, and the bank asked for CMA data. Working capital is the money that runs daily business; CMA data is its detailed statement, usually prepared or certified by a CA. Banks may ask for it for larger loans too. Is your stock record ready?",
 cap_mg="Working capital (dhivasena kacchavadam odikkaanulla panam) loan-ino valiya loan-ino bank CMA data chodikkaam; saadhaarana oru CA thayyaaraakkukayo certify cheyyukayo cheyyum. Ningalude stock kanakku ready-aano?")
