# Toon batch 04 for val (1 Dec, 04:17 run), episodes 8-9 of "ജോയിയുടെ പാർട്ണർഷിപ്പ്" (season 2). Facts only from topics.FACTS_VAL.
# NEVER a value or our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("qvx08", "share_transfer", "B", {"A": "ജോയി", "B": "അപ്പൂപ്പൻ", "C": "തോമസ്"}, "കമ്പനി ഷെയർ\nതിരിച്ചു വാങ്ങുന്നു.\nകണക്ക് ഊഹം", [
 ("C", "ജോയീ, റിട്ടയർ ആകുന്ന ഡയറക്ടറുടെ ഷെയർ കമ്പനി തന്നെ തിരിച്ചു വാങ്ങട്ടെ. നിരക്ക് നമുക്ക് ഊഹിച്ച് പറയാം."),
 ("A", "അപ്പൂപ്പാ, ബൈ-ബാക്കിന് വാല്യുവേഷൻ വേണോ?"),
 ("B", "വേണം. ബൈ-ബാക്ക്, അതായത് കമ്പനി സ്വന്തം ഷെയർ തിരിച്ചു വാങ്ങുന്നത്, വാല്യുവേഷൻ വേണ്ട ഒരു സന്ദർഭമാണ്."),
 ("A", "ഏത് രീതിയിൽ?"),
 ("B", "ബിസിനസ് നോക്കി. ആസ്തി, ഭാവി വരുമാനം, സമാന ഡീലുകൾ. ആ ആവശ്യത്തിനും ആ തീയതിക്കും വേണ്ടി തന്നെ.")],
 dict(title="വാല്യുവേഷൻ വേണ്ട സന്ദർഭങ്ങൾ", rows=[("ബൈ-ബാക്ക്", "വേണം"), ("പാർട്ണർ പിരിയൽ", "വേണം"), ("ഷെയർ ട്രാൻസ്ഫർ", "വേണം")], total=("ഊഹക്കണക്ക്", "പിന്നീട് തർക്കം")),
 ["ഓരോ ആവശ്യത്തിനും ആ തീയതിയിലെ വാല്യുവേഷൻ.", "ഊഹം കൊണ്ട് ഷെയർ വാങ്ങരുത്."],
 "ഊഹമല്ല,\nവാല്യുവേഷൻ", topics.CTA_VALUATION, mentor="B", series="ജോയിയുടെ പാർട്ണർഷിപ്പ്", ep=8, next="കുറച്ച് പേർക്ക് ഷെയർ", scene="office", theme="faq",
 cap_ml="കമ്പനി സ്വന്തം ഷെയർ തിരിച്ചു വാങ്ങുന്ന ബൈ-ബാക്കിന് വാല്യുവേഷൻ വേണം. വാല്യുവേഷൻ ഒരു പ്രത്യേക ആവശ്യത്തിനും തീയതിക്കും വേണ്ടിയാണ്. ഷെയർ തിരിച്ചു വാങ്ങാൻ ആലോചിക്കുന്നുണ്ടോ?",
 cap_en="A buy-back, where the company buys its own shares back, needs a valuation. A valuation is for a specific purpose and date. Planning a buy-back?",
 cap_mg="Company swantham share thirichu vaangunna buy-back-inu valuation venam. Valuation oru prathyeka aavashyathinum theeyathikkum vendiyaanu. Share thirichu vaangaan aalochikkunnundo?")

toon("qvx09", "raising_round", "B", {"A": "ജോയി", "B": "അപ്പൂപ്പൻ", "C": "തോമസ്"}, "രണ്ട് പരിചയക്കാർക്ക്\nപുതിയ ഷെയർ.\nസിഎ റിപ്പോർട്ട് മതി?", [
 ("C", "ജോയീ, രണ്ട് പരിചയക്കാർ പണമിടുന്നു. അവർക്ക് മാത്രം പുതിയ ഷെയർ. നമ്മുടെ സിഎയുടെ ഒരു കത്ത് മതി."),
 ("A", "അപ്പൂപ്പാ, മതിയോ?"),
 ("B", "കുറച്ച് പേർക്ക് മാത്രം പുതിയ ഷെയർ കൊടുക്കുന്നതിനെ പ്രിഫറൻഷ്യൽ അലോട്ട്മെന്റ് എന്ന് പറയും."),
 ("A", "അതിന് എന്ത് വേണം?"),
 ("B", "രജിസ്റ്റേർഡ് വാല്യുവറുടെ റിപ്പോർട്ട്. ഐബിബിഐയിൽ രജിസ്റ്റർ ചെയ്ത വിദഗ്ധൻ. ആദ്യ ചർച്ചയ്ക്ക് സിഎ റിപ്പോർട്ട് സഹായിക്കും.")],
 dict(title="ഏത് റിപ്പോർട്ട്?", rows=[("ആദ്യ ഇൻവെസ്റ്റർ ചർച്ച", "സിഎ റിപ്പോർട്ട് സഹായിക്കും"), ("പ്രിഫറൻഷ്യൽ അലോട്ട്മെന്റ്", "രജിസ്റ്റേർഡ് വാല്യുവർ"), ("വിദേശ ഇൻവെസ്റ്റർ", "ഫെയർ വാല്യു സർട്ടിഫിക്കറ്റ്")], total=("ആവശ്യം നോക്കി", "റിപ്പോർട്ട്")),
 ["ആദ്യം ചോദിക്കുക: ഈ റിപ്പോർട്ട് എന്തിന്?", "ആവശ്യത്തിന് ചേർന്ന ആളിൽ നിന്ന് മാത്രം."],
 "ആവശ്യം നോക്കി\nറിപ്പോർട്ട്", topics.CTA_WORTH, mentor="B", series="ജോയിയുടെ പാർട്ണർഷിപ്പ്", ep=9, next="റിപ്പോർട്ടിന്റെ പ്രായം", scene="office", theme="faq",
 cap_ml="കുറച്ച് പേർക്ക് മാത്രം പുതിയ ഷെയർ കൊടുക്കുന്ന പ്രിഫറൻഷ്യൽ അലോട്ട്മെന്റിന് രജിസ്റ്റേർഡ് വാല്യുവറുടെ (ഐബിബിഐ രജിസ്ട്രേഷനുള്ള വിദഗ്ധൻ) റിപ്പോർട്ട് വേണം. ആദ്യ ചർച്ചയ്ക്ക് സിഎ റിപ്പോർട്ട് സഹായിക്കും. നിങ്ങളുടെ ആവശ്യം ഏതാണ്?",
 cap_en="A preferential allotment, new shares to a selected few, needs a registered valuer's report (a professional registered with IBBI). A CA's valuation can support early investor talks. Which is your case?",
 cap_mg="Kurachu perkku maathram puthiya share kodukkunna preferential allotment-inu registered valuer-ude (IBBI registration ulla vidagdhan) report venam. Aadya charchaykku CA report sahaayikkum. Ningalude aavashyam ethaanu?")
