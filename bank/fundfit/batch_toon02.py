# fundfit toon 02 (3 Dec, 08:17 run): "ഷാനവാസിന്റെ കടയും കാശും" eps 5-6 (CURRICULUM fundfit angles 10, 7). Facts only from topics.FACTS_FUNDFIT.
# Never promise a loan, sanction, subsidy, rate or investor; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP
SER = "ഷാനവാസിന്റെ കടയും കാശും"
CAST = {"A": ("ഷാനവാസ്", "gulf_returnee"), "B": ("ഉമ്മൂമ്മ", "ammachi"), "C": ("ജാഫർ", "shopkeeper")}

toon("ffx05", "returnee_expand", "B", CAST, "ബാങ്കിന് ഒരു റിപ്പോർട്ട്.\nസ്കീമിന് വേറെ.\nഇൻവെസ്റ്റർക്ക് മൂന്നാമത്", [
 ("C", "ഷാനവാസേ, ബാങ്കിന് ഒരു റിപ്പോർട്ട്, സ്കീമിന് വേറൊന്ന്, ഇൻവെസ്റ്റർക്ക് മൂന്നാമത്തേത്. മൂന്നിലും വേറെ വേറെ കണക്ക്!"),
 ("A", "ഉമ്മൂമ്മാ, ഓരോരുത്തർക്കും ഇഷ്ടമുള്ള കണക്ക് കൊടുത്താൽ പോരേ?"),
 ("B", "മോനേ, ശരിയായി തയ്യാറാക്കിയ ഒരു പ്രോജക്റ്റ് റിപ്പോർട്ട് മതി. ബാങ്കിനും സ്കീമിനും ഇൻവെസ്റ്റർക്കും അതേ അടിത്തറ."),
 ("A", "മൂന്നിടത്തും വേറെ കണക്ക് കണ്ടാലോ?"),
 ("B", "ഒരാൾ മറ്റേ കടലാസ് കണ്ടാൽ വിശ്വാസം പോകും. ഓരോരുത്തർക്കും ചോദിക്കുന്ന ഭാഗം മുന്നിൽ വെക്കാം, കണക്ക് ഒന്ന്.")],
 dict(title="ഒരു റിപ്പോർട്ട്, മൂന്ന് വാതിൽ", rows=[("ബാങ്ക്", "തിരിച്ചടവ് ശേഷി"), ("സ്കീം", "യോഗ്യതയും ചെലവും"), ("ഇൻവെസ്റ്റർ", "വളർച്ചയും എക്സിറ്റും")], total=("കണക്ക്", "മൂന്നിടത്തും ഒന്ന്")),
 ["കണക്ക് ഒന്ന്, മുന്നിൽ വെക്കുന്ന ഭാഗം മാത്രം മാറാം.", "വേറെ വേറെ കണക്ക് പിടിക്കപ്പെടുന്ന ദിവസം എല്ലാ വാതിലും അടയും."],
 "കണക്ക് ഒന്ന്,\nവാതിൽ മൂന്ന്", CTA_FUNDFIT, mentor="B", series=SER, ep=5, next="പാർട്ണർഷിപ്പിൽ ഷെയർ ഇല്ല", scene="shop", theme="faq",
 cap_ml="ബാങ്കിനും സ്കീമിനും ഇൻവെസ്റ്റർക്കും മൂന്ന് തരം കണക്ക് ഉണ്ടാക്കിയോ? ശരിയായി തയ്യാറാക്കിയ ഒരു പ്രോജക്റ്റ് റിപ്പോർട്ട് മൂന്നിടത്തും ഉപയോഗിക്കാം; ഓരോരുത്തരും നോക്കുന്ന ഭാഗം മുന്നിൽ വെക്കാം, കണക്ക് ഒന്നായിരിക്കണം. നിങ്ങളുടെ കയ്യിൽ എത്ര വേർഷനുണ്ട്?",
 cap_en="Made three different sets of numbers for the bank, the scheme and the investor? One properly prepared project report can serve all three: put first what each reader looks for, but keep the numbers the same. How many versions do you have?",
 cap_mg="Bank-inum scheme-inum investor-kkum moonnu tharam kanakku undaakkiyo? Shariyaayi thayyaaraakkiya oru project report moonnidathum upayogikkaam; oro aalum nokkunna bhaagam munnil vekkaam, kanakku onnaayirikkanam. Ningalude kayyil ethra version undu?")

toon("ffx06", "partnership_raise", "A", CAST, "\"നിന്റെ കടയിൽ\n20% ഷെയർ തരാമോ?\"\nകട പാർട്ണർഷിപ്പ്", [
 ("C", "ഷാനവാസേ, എന്റെ അളിയൻ ഗൾഫിൽ നിന്ന് പണം ഇടാം എന്ന്. നിന്റെ കടയിൽ ഷെയർ ചോദിക്കുന്നു."),
 ("A", "ഉമ്മൂമ്മാ, കട ഞങ്ങൾ മൂന്നുപേരുടെ പാർട്ണർഷിപ്പ് ഫേം ആണ്. ഷെയർ കൊടുക്കാൻ പറ്റുമോ?"),
 ("B", "പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയർ ഇല്ല മോനേ. അയാൾ പാർട്ണർ ആയി ചേരണം, അപ്പോൾ ബാധ്യതയും പങ്കിടും."),
 ("A", "അല്ലെങ്കിൽ?"),
 ("B", "ആദ്യം എൽഎൽപി അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആക്കണം. ഏത് വഴിയായാലും എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം വേണം.")],
 dict(title="പാർട്ണർഷിപ്പിൽ പുതിയ പണം", rows=[("ഷെയർ", "ഇല്ല"), ("പാർട്ണർ ആയി ചേരൽ", "ബാധ്യതയും പങ്കിടും"), ("എൽഎൽപി / കമ്പനി ആക്കൽ", "പിന്നെ നിക്ഷേപം")], total=("എല്ലാ വഴിക്കും", "എല്ലാ പാർട്ണർമാരുടെ സമ്മതം")),
 ["ഇല്ലാത്ത ഷെയർ വാഗ്ദാനം ചെയ്യരുത്.", "മൂന്ന് പാർട്ണർമാരിൽ ഒരാൾ അറിയാതെ ഒരു വാക്കും കൊടുക്കരുത്."],
 "ഇല്ലാത്ത ഷെയർ\nകൊടുക്കാൻ പറ്റില്ല", CTA_FUNDFIT, mentor="B", series=SER, ep=6, next="പലിശയോ ലാഭത്തിന്റെ പങ്കോ", scene="shop", theme="faq",
 cap_ml="പാർട്ണർഷിപ്പ് ഫേമിൽ ആരെങ്കിലും ഷെയർ ചോദിച്ചോ? പാർട്ണർഷിപ്പിന് ഷെയർ ഇല്ല: നിക്ഷേപകൻ പാർട്ണർ ആയി ചേരണം (ബാധ്യതയും പങ്കിടും), അല്ലെങ്കിൽ ആദ്യം എൽഎൽപി (ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ്) അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കണം. എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം വേണം. നിങ്ങളുടെ ബിസിനസ് ഏത് തരമാണ്?",
 cap_en="Someone asked for shares in your partnership firm? A partnership has no shares: the investor would join as a partner (sharing liability), or the business first becomes an LLP (limited liability partnership) or a private limited company. Every partner's consent matters. What form is your business in?",
 cap_mg="Partnership firm-il aarenkilum share chodicho? Partnership-inu share illa: investor partner aayi cheranam (baadhyathayum pankidum), allenkil aadyam LLP (limited liability partnership) allenkil private limited aakkanam. Ella partners-inteyum sammatham venam. Ningalude business ethu roopathila?")
