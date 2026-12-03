# Toon batch 05 for val (3 Dec), episode 10 of "ജോയിയുടെ പാർട്ണർഷിപ്പ്" (season 2): the age of the report, after the business changed.
# Facts only from topics.FACTS_VAL. NEVER a value or our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("qvx10", "raising_round", "B", {"A": "ജോയി", "B": "അപ്പൂപ്പൻ", "C": "തോമസ്"}, "8 മാസം മുമ്പത്തെ\nവാല്യുവേഷൻ. അതിന് ശേഷം\n3 വലിയ ക്ലയന്റ്", [
 ("C", "ജോയീ, പുതിയ ഇൻവെസ്റ്റർക്ക് എട്ട് മാസം മുമ്പത്തെ വാല്യുവേഷൻ റിപ്പോർട്ട് അയക്കാം. പുതിയത് എടുത്ത് സമയം കളയണ്ട."),
 ("A", "അപ്പൂപ്പാ, ആ റിപ്പോർട്ടിന് ശേഷം മൂന്ന് വലിയ ക്ലയന്റ് വന്നു. അതൊക്കെ അതിലുണ്ടോ?"),
 ("B", "ഇല്ല മോനേ. വാല്യുവേഷൻ, അതായത് ഡീലിന് വേണ്ടി കമ്പനിയുടെ മൂല്യം കണക്കാക്കുന്നത്, ഒരു ഫോട്ടോ പോലെ. ആ ദിവസത്തെ കമ്പനി മാത്രം."),
 ("C", "അപ്പോ പഴയ ഫോട്ടോ കാണിച്ചാൽ എന്താ പ്രശ്നം?"),
 ("B", "ഇന്നത്തെ കമ്പനിക്ക് പകരം എട്ട് മാസം മുമ്പത്തെ കമ്പനിയുടെ കണക്കിൽ ഷെയർ പോകും. റിപ്പോർട്ട് സാധാരണ കുറച്ച് മാസമേ പുതിയതായി കാണൂ."),
 ("A", "കല്യാണ ആൽബത്തിലെ ഫോട്ടോ വെച്ച് ആരും ഇന്ന് പാസ്പോർട്ട് എടുക്കില്ലല്ലോ!")],
 dict(title="റിപ്പോർട്ടിന്റെ പ്രായം", rows=[("ഓരോ റിപ്പോർട്ടും", "ഒരു ആവശ്യം, ഒരു തീയതി"), ("നിലവിൽ", "സാധാരണ കുറച്ച് മാസം"), ("ബിസിനസ് മാറിയാൽ", "പുതുക്കുക")], total=("എത്ര കാലം", "ആവശ്യം അനുസരിച്ച്")),
 ["റിപ്പോർട്ടിന്റെ തീയതി ആദ്യം നോക്കുക.", "വലിയ മാറ്റത്തിന് ശേഷം പഴയ റിപ്പോർട്ട് വെച്ച് ഷെയർ കൊടുക്കരുത്."],
 "പഴയ ഫോട്ടോ വെച്ച്\nപുതിയ ഡീൽ വേണ്ട", topics.CTA_VALUATION, mentor="B", series="ജോയിയുടെ പാർട്ണർഷിപ്പ്", ep=10, next="ഇൻവെസ്റ്ററുടെ സ്വന്തം കണക്ക്", scene="office", theme="faq",
 cap_ml="വാല്യുവേഷൻ (ഒരു ഡീലിന് വേണ്ടി കമ്പനിയുടെ മൂല്യം കണക്കാക്കുന്നത്) ഒരു പ്രത്യേക ആവശ്യത്തിനും തീയതിക്കും വേണ്ടിയാണ്; സാധാരണ കുറച്ച് മാസമേ നിലവിലുള്ളതായി കാണൂ. അതിന് ശേഷം വലിയ ക്ലയന്റുകൾ വന്നെങ്കിൽ പഴയ റിപ്പോർട്ട് ഇന്നത്തെ കമ്പനിയെ കാണിക്കില്ല. നിങ്ങളുടെ റിപ്പോർട്ടിന് എത്ര മാസം പ്രായം?",
 cap_en="Joy's partner wanted to send a new investor the valuation report from eight months ago, but three big clients have come in since. A valuation is for a specific purpose and date, and a report is usually treated as current only for a few months, depending on the purpose. How old is your report?",
 cap_mg="Valuation oru prathyeka aavashyatthinum theeyathikkum vendiyaanu; saadhaarana kurachu maasame nilavilullathaayi kaanoo. Athinu shesham valiya clientukal vannenkil pazhaya report innatthe companyye kaanikkilla. Ningalude reportinu ethra maasam praayam?")
