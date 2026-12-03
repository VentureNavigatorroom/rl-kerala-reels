# esop toon 03 (3 Dec, 19:17 slot): series "ഫർഹാനയുടെ ESOP കഥ", eps 7-8, short-reel rule (hook <=7 words, 4 lines). Facts only from topics.FACTS_ESOP. Never promise option value, a payout, a valuation or tax savings; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_ESOP, CTA_OPTIONS = topics.CTA_ESOP, topics.CTA_OPTIONS
SER = "ഫർഹാനയുടെ ESOP കഥ"

toon("esx07", "esop_employee", "A", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ"}, "\"11 മാസം കഴിഞ്ഞു.\nഇപ്പോൾ ജോലി മാറിയാലോ?\"", [
 ("A", "ഉമ്മൂമ്മാ, പുതിയ ഓഫർ വന്നു. ESOP ഗ്രാന്റ് കിട്ടിയിട്ട് 11 മാസമേ ആയുള്ളൂ."),
 ("B", "ഗ്രാന്റിനും വെസ്റ്റിംഗിനും ഇടയിൽ കുറഞ്ഞത് ഒരു വർഷം വേണം മോളേ. ഇപ്പോൾ ഒന്നും നിന്റേതല്ല."),
 ("A", "അപ്പോൾ ഒരു മാസം കൂടി നിന്നാൽ എല്ലാം എന്റേതാകുമോ?"),
 ("B", "അത് സ്കീമിലെ വെസ്റ്റിംഗ് പട്ടിക പറയും. രാജിക്കത്തിന് മുമ്പ് ഗ്രാന്റ് ലെറ്റർ വായിക്ക്.")],
 dict(title="രാജിക്ക് മുമ്പ്", rows=[("ഗ്രാന്റ് തീയതി", "കത്തിൽ നോക്കുക"), ("വെസ്റ്റിംഗ്", "കുറഞ്ഞത് 1 വർഷം കഴിഞ്ഞ്"), ("വെസ്റ്റ് ആകാത്തവ", "സ്കീം പറയുന്നത് പോലെ")], total=("ആദ്യം", "കത്ത് വായിക്കുക")),
 ["തീയതി നോക്കിയിട്ട് രാജി, രാജി കഴിഞ്ഞ് തീയതി നോക്കരുത്.", "ഓഫർ ലെറ്റർ ആവേശം, ഗ്രാന്റ് ലെറ്റർ കണക്ക്."],
 "രാജിക്കത്തിന് മുമ്പ്\nഗ്രാന്റ് ലെറ്റർ", CTA_OPTIONS, mentor="B", series=SER, ep=7, next="ഷെയർ വിറ്റാൽ വീണ്ടും നികുതിയോ?", scene="home", theme="faq",
 cap_ml="ESOP ഗ്രാന്റ് കിട്ടി 11 മാസം, പുതിയ ജോലി ഓഫർ. ഗ്രാന്റിനും വെസ്റ്റിംഗിനും (ഓപ്ഷൻ ഉപയോഗിക്കാൻ അവകാശം കിട്ടുന്ന ദിവസം) ഇടയിൽ നിയമപ്രകാരം കുറഞ്ഞത് ഒരു വർഷം വേണം; ബാക്കി സ്കീമിലെ വെസ്റ്റിംഗ് പട്ടിക പറയും. രാജിക്ക് മുമ്പ് ഗ്രാന്റ് ലെറ്റർ വായിച്ചോ?",
 cap_en="Farhana got a new job offer 11 months after her ESOP grant. The law needs at least one year between grant and vesting (the day you earn the right to use the option); the rest depends on the vesting schedule in your scheme. Did you read your grant letter before resigning?",
 cap_mg="ESOP grant kitti 11 maasam, puthiya job offer. Grantinum vestinginum idayil niyamaprakaaram kuranjathu oru varsham venam; baakki schemile vesting pattika parayum. Raajikku munpu grant letter vaayicho?")

toon("esx08", "esop_employee", "B", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ"}, "ഷെയർ വിറ്റു.\nരണ്ടാമതും നികുതി?", [
 ("A", "ഉമ്മൂമ്മാ, എക്സർസൈസ് ചെയ്തപ്പോൾ നികുതി അടച്ചതാ. ഷെയർ വിറ്റപ്പോൾ വീണ്ടും!"),
 ("B", "രണ്ടും വേറെയാണ് മോളേ. എക്സർസൈസിൽ ശമ്പളം പോലെ, വിൽക്കുമ്പോൾ ക്യാപിറ്റൽ ഗെയിൻസ്."),
 ("A", "ക്യാപിറ്റൽ ഗെയിൻസ് എന്നാൽ?"),
 ("B", "വിൽപ്പനയിലെ നേട്ടത്തിനുള്ള നികുതി. രണ്ട് ദിവസത്തെയും രേഖകൾ സൂക്ഷിച്ചു വെക്ക്.")],
 dict(title="ESOP-ലെ രണ്ട് നികുതി", rows=[("എക്സർസൈസ്", "ശമ്പളം പോലെ (പെർക്വിസിറ്റ്)"), ("വിൽപ്പന", "ക്യാപിറ്റൽ ഗെയിൻസ്"), ("ഐഎംബി സർട്ടിഫിക്കറ്റ്", "എക്സർസൈസ് നികുതി മാറ്റിവെക്കാം")], total=("സൂക്ഷിക്കുക", "രണ്ട് ദിവസത്തെ രേഖ")),
 ["ഒരു ഷെയർ, രണ്ട് നിമിഷം, രണ്ട് നികുതി.", "വിൽക്കും മുമ്പ് നികുതി അറിയുന്ന ആളോട് ചോദിക്ക്."],
 "വാങ്ങുമ്പോൾ ഒന്ന്,\nവിൽക്കുമ്പോൾ ഒന്ന്", CTA_ESOP, mentor="B", series=SER, ep=8, next="ഇൻവെസ്റ്റർ വന്നപ്പോൾ പൂൾ കൂട്ടണോ?", scene="home", theme="faq",
 cap_ml="ESOP-ൽ നികുതി രണ്ട് തവണ: എക്സർസൈസ് ചെയ്യുമ്പോൾ ഷെയറിന്റെ ഫെയർ വാല്യുവും അടച്ച തുകയും തമ്മിലുള്ള വ്യത്യാസം ശമ്പളമായി (പെർക്വിസിറ്റ്), പിന്നീട് വിൽക്കുമ്പോൾ ക്യാപിറ്റൽ ഗെയിൻസ് (വിൽപ്പനയിലെ നേട്ടത്തിനുള്ള നികുതി). IMB (ഇന്റർ-മിനിസ്റ്റീരിയൽ ബോർഡ്) സർട്ടിഫിക്കറ്റുള്ള സ്റ്റാർട്ടപ്പുകളിലെ ജീവനക്കാർക്ക് ആദ്യത്തേത് മാറ്റിവെക്കാം. രണ്ട് ദിവസത്തെയും രേഖ സൂക്ഷിച്ചോ?",
 cap_en="Farhana paid tax when she exercised her ESOPs, then again when she sold. Two different taxes: at exercise, the gap between fair value and what you paid is taxed as salary (a perquisite); at sale, capital gains tax applies. Employees of startups with the IMB (Inter-Ministerial Board) certificate can defer the first. Kept both days' records?",
 cap_mg="ESOP-il nikuthi randu thavana: exercise cheyyumpol fair valueum adacha thukayum thammilulla vyathyaasam shambalamaayi (perquisite), pinneedu vilkkumpol capital gains. IMB certificate ulla startupukalile jeevanakkaarkku aadyatthethu maattivekkaam. Randu divasattheyum rekha sookshicho?")
