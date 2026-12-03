# inc toon 02 (3 Dec, 08:17 run): "ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര" eps 5-6 (incubation agreement terms; grant conditions). Facts only from topics.FACTS_INC.
# Never promise selection, a grant, funding or an amount; never say a scheme is open; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര"

toon("ibx05", "incubator_offer", "B", {"A": "ആതിര", "B": "അപ്പൂപ്പൻ"}, "ഇൻകുബേഷൻ കരാർ\nപന്ത്രണ്ട് പേജ്.\nഒപ്പിടാൻ ഒരു ദിവസം", [
 ("A", "അപ്പൂപ്പാ, ഇൻകുബേറ്ററിന്റെ കരാർ കിട്ടി, പന്ത്രണ്ട് പേജ്. നാളെ ഒപ്പിടണം എന്ന്. എല്ലാരും ഒപ്പിടുന്നതല്ലേ?"),
 ("B", "മോളേ, ചില ഇൻകുബേറ്റർമാർ സേവനത്തിന് ചെറിയൊരു ഷെയർ എടുക്കും. പണം തന്നാൽ കൂടുതലും. എത്ര ശതമാനം എന്ന് നോക്ക്."),
 ("A", "ഷെയർ ആയിട്ടാണോ, പിന്നീട് മാറുന്ന രീതിയിലാണോ എന്നും?"),
 ("B", "അതും. പിന്നെ ഐപി നിന്റെ സ്റ്റാർട്ടപ്പിന്റെ പേരിൽ തന്നെയാണോ, അടുത്ത റൗണ്ടിൽ അവർക്ക് ആദ്യ അവകാശമുണ്ടോ എന്നും."),
 ("A", "മാസം തോറും അടയ്ക്കേണ്ട തുക, ഗ്രാന്റ് തിരിച്ചുപിടിക്കൽ, പുറത്തുകടക്കൽ?"),
 ("B", "എല്ലാം വായിച്ചിട്ട് ഒപ്പ്. ഒരു ദിവസം തിരക്കിട്ടാൽ പത്ത് വർഷം കെട്ടിയിടാം.")],
 dict(title="ഇൻകുബേഷൻ കരാറിൽ നോക്കേണ്ടത്", rows=[("ഷെയർ", "എത്ര ശതമാനം, ഏത് തരം"), ("ഐപി", "സ്റ്റാർട്ടപ്പിന്റെ പേരിൽ"), ("അടുത്ത റൗണ്ട്", "ആദ്യ അവകാശം ഉണ്ടോ"), ("പുറത്തുകടക്കൽ", "ലോക്ക്-ഇൻ, തിരിച്ചുപിടിക്കൽ")], total=("ഒപ്പ്", "വായിച്ച ശേഷം മാത്രം")),
 ["ഷെയർ ശതമാനം ഒരു വരി, പക്ഷേ എന്നേക്കുമുള്ള വരി.", "ഐപി എപ്പോഴും സ്റ്റാർട്ടപ്പിന്റെ പേരിൽ."],
 "ഒരു ദിവസത്തെ തിരക്ക്,\nപത്ത് വർഷത്തെ കെട്ട്", topics.CTA_INCUBATION, mentor="B", series=SER, ep=5, next="ഗ്രാന്റ് ബാക്കി വന്നാൽ", scene="office", theme="faq",
 cap_ml="ഇൻകുബേഷൻ കരാർ ഒപ്പിടാൻ തിരക്കുണ്ടോ? വായിക്കേണ്ടത്: ഇൻകുബേറ്റർ എടുക്കുന്ന ഷെയർ ശതമാനം, ഷെയർ ആയോ കൺവെർട്ടിബിൾ ആയോ, ഐപി (ബൗദ്ധിക സ്വത്ത്) സ്റ്റാർട്ടപ്പിന്റെ പേരിൽ, അടുത്ത റൗണ്ടിൽ ആദ്യ അവകാശം, ലോക്ക്-ഇൻ, പുറത്തുകടക്കൽ, മാസം തോറുമുള്ള തുക, ഗ്രാന്റ് തിരിച്ചുപിടിക്കൽ. നിങ്ങളുടെ കരാറിൽ ഏതാണ് കണ്ടത്?",
 cap_en="Rushed to sign an incubation agreement? Read: the equity % the incubator takes, shares or a convertible, IP (intellectual property) staying with the startup, any first right on your next round, lock-in and exit, monthly payments and grant clawback. Which of these did you find in yours?",
 cap_mg="Incubation karaar oppidaan thirakkundo? Vaayikkendathu: incubator edukkunna share shathamaanam, share aayo convertible aayo, IP startup-inte peril, adutha round-il aadya avakaasham, lock-in, purathukadakkal, maasam thorumulla thuka, grant thirichupidikkal. Ningalude karaaril ethaanu kandathu?")

toon("ibx06", "grant_received", "A", {"A": "ആതിര", "B": "അപ്പൂപ്പൻ"}, "ഗ്രാന്റിൽ ബാക്കി വന്നു.\n\"ഇത് നമ്മുടെ\nലാഭമല്ലേ?\"", [
 ("A", "അപ്പൂപ്പാ, പ്രോട്ടോടൈപ്പ് കുറഞ്ഞ ചെലവിൽ തീർന്നു. ഗ്രാന്റിൽ കുറച്ച് ബാക്കി. അത് നമ്മുടെ ലാഭമല്ലേ?"),
 ("B", "അല്ല മോളേ. ഗ്രാന്റിന് നിബന്ധനകളുണ്ട്. ഉപയോഗിക്കാത്ത പണം തിരിച്ചു കൊടുക്കേണ്ടി വരാം."),
 ("A", "ആ പണം കൊണ്ട് വാടക കൊടുത്താലോ?"),
 ("B", "സാധാരണ ഗ്രാന്റ് ഫൗണ്ടറുടെ ശമ്പളത്തിനും വാടകയ്ക്കും ഉള്ളതല്ല. ചെലവിന്റെ കണക്ക്, അതായത് യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് വേണം."),
 ("A", "അപ്പോ ബാക്കി വന്നത് മറച്ചുവെക്കരുത്, എഴുതിക്കാണിക്കണം.")],
 dict(title="ഗ്രാന്റിന്റെ നിബന്ധനകൾ", rows=[("പണം", "ഘട്ടങ്ങളായി"), ("ചെലവ്", "അപേക്ഷയിൽ പറഞ്ഞതിന് മാത്രം"), ("കണക്ക്", "യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ്"), ("ബാക്കി", "തിരിച്ചു കൊടുക്കേണ്ടി വരാം")], total=("ഗ്രാന്റ്", "സമ്മാനമല്ല, ഉത്തരവാദിത്തം")),
 ["ഗ്രാന്റിന്റെ ഓരോ ചെലവിനും ബിൽ.", "ബാക്കി വന്നാൽ ആദ്യം ഇൻകുബേറ്ററോട് എഴുതി ചോദിക്കുക."],
 "ഗ്രാന്റ് സമ്മാനമല്ല,\nഉത്തരവാദിത്തം", topics.CTA_SCHEME, mentor="B", series=SER, ep=6, next="കോർപ്പറേറ്റ് ആക്സിലറേറ്ററിന്റെ പൈലറ്റ്", scene="home", theme="faq",
 cap_ml="ഗ്രാന്റിൽ ബാക്കി വന്നാൽ അത് ലാഭമല്ല. ഗ്രാന്റുകൾക്ക് നിബന്ധനകളുണ്ട്: ഘട്ടങ്ങളായി പണം, അപേക്ഷയിൽ പറഞ്ഞ ചെലവിന് മാത്രം (സാധാരണ ഫൗണ്ടർ ശമ്പളമോ വാടകയോ അല്ല), യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് (ചെലവിന്റെ കണക്ക്), ഉപയോഗിക്കാത്ത പണം തിരിച്ചു കൊടുക്കൽ. നിങ്ങളുടെ ഗ്രാന്റിന്റെ നിബന്ധനകൾ വായിച്ചോ?",
 cap_en="Money left over from a grant is not profit. Grants come with conditions: tranches, spending only on what the application said (usually not founder salaries or rent), a utilisation certificate (the record of spending), and return of unused money. Have you read your grant's conditions?",
 cap_mg="Grant-il baakki vannaal athu laabhamalla. Grants-inu nibandhanakalundu: ghattangalaayi panam, apekshayil paranja chelavinu maathram (saadhaarana founder shambalamo vaadakayo alla), utilisation certificate (chelavinte kanakku), upayogikkaatha panam thirichu kodukkal. Ningalude grant-inte nibandhanakal vaayicho?")
