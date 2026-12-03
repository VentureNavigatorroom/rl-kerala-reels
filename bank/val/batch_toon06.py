# val toon 06 (4 Dec): series "ജോയിയുടെ പാർട്ണർഷിപ്പ്", ep 11 (ep 10 teased "ഇൻവെസ്റ്ററുടെ സ്വന്തം കണക്ക്"): the investor's own comparables number vs Joy's DCF report; different methods, different results.
# Facts only from topics.FACTS_VAL (+ GLOSSARY DCF / comparables). NEVER a value or our fee. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_VALUATION, CTA_WORTH = topics.CTA_VALUATION, topics.CTA_WORTH
SER = "ജോയിയുടെ പാർട്ണർഷിപ്പ്"

toon("qvx11", "raising_round", "B", {"A": "ജോയി", "B": "അപ്പൂപ്പൻ", "C": "തോമസ്"}, "ഇൻവെസ്റ്ററുടെ കണക്ക്\nനമ്മുടെ റിപ്പോർട്ടിൽ\nനിന്ന് വേറെ", [
 ("C", "ജോയീ, ഇൻവെസ്റ്റർ സ്വന്തം കണക്ക് അയച്ചു. നമ്മുടെ റിപ്പോർട്ടിലേതിലും കുറവ്!"),
 ("A", "അപ്പൂപ്പാ, അപ്പോ നമ്മുടെ റിപ്പോർട്ട് തെറ്റാണോ?"),
 ("B", "അവർ സമാന കമ്പനികളെ നോക്കി. നമ്മുടേത് ഭാവിയിലെ പണവരവ് നോക്കി. രീതി വേറെ, ഫലവും വേറെ."),
 ("A", "അപ്പോ വഴക്കല്ല വേണ്ടത്. രണ്ട് കണക്കിന്റെയും അടിസ്ഥാനം മേശപ്പുറത്ത് വെക്കാം.")],
 dict(title="രണ്ട് കണക്ക്, രണ്ട് രീതി", rows=[("ഇൻവെസ്റ്റർ", "സമാന കമ്പനികൾ (കമ്പാരബിൾസ്)"), ("നമ്മുടെ റിപ്പോർട്ട്", "ഭാവി പണവരവ് (DCF)"), ("DCF-ന്റെ ബലം", "പ്രൊജക്ഷൻ പോലെ മാത്രം")], total=("ചർച്ച", "അടിസ്ഥാനം നോക്കി")),
 ["ഓരോ നമ്പറിന്റെയും രീതി ആദ്യം ചോദിക്കുക.", "പ്രൊജക്ഷനിലെ ഊഹങ്ങൾ എഴുതി കയ്യിൽ വെക്കുക."],
 "നമ്പർ വേറെ എങ്കിൽ\nരീതി നോക്കൂ", CTA_WORTH, mentor="B", series=SER, ep=11, next="അടുത്ത സീസൺ", scene="office", theme="new",
 cap_ml="ജോയിയുടെ പാർട്ണർഷിപ്പ്, എപ്പിസോഡ് 11: ഇൻവെസ്റ്റർ സമാന കമ്പനികളെ നോക്കി (കമ്പാരബിൾസ് രീതി) കണക്കാക്കി, ജോയിയുടെ റിപ്പോർട്ട് ഭാവിയിലെ പണവരവ് നോക്കി (DCF, ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ). രീതി മാറിയാൽ ഫലവും മാറും; DCF പ്രൊജക്ഷനുകളുടെ ബലത്തിലാണ് നിൽക്കുന്നത്. ആദ്യം ചോദിക്കേണ്ടത് ഏത് രീതി, ഏത് ഊഹങ്ങൾ എന്ന്. നിങ്ങളുടെ റിപ്പോർട്ട് ഏത് രീതിയിലാണ്?",
 cap_en="Joy's Partnership, episode 11: the investor sent their own number, lower than Joy's report. They looked at similar companies (the comparables method); his report used discounted cash flow (DCF), which is only as strong as its projections. Different methods give different results, so compare the basis before you argue. Which method is your report?",
 cap_mg="Joyude partnership, episode 11: investor samaana companykale nokki (comparables) kanakkaakki, Joyude report bhaaviyile panavaravu nokki (DCF). Reethi maariyaal phalavum maarum; DCF projection-ukalude balatthilaanu nilkkunnathu. Aadyam chodikkendathu ethu reethi, ethu oohangal ennu. Ningalude report ethu reethiyilaanu?")
