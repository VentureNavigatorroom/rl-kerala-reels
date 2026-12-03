# fundfit toon 03 (4 Dec, 04:17 refill): "ഷാനവാസിന്റെ കടയും കാശും" ep 7, SHORT format (4 dialogue lines). Interest or a share of
# profit: a loan ends once repaid, equity takes a share of every future profit. Facts only from topics.FACTS_FUNDFIT.
# Never promise a loan, sanction, rate or investor; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP
SER = "ഷാനവാസിന്റെ കടയും കാശും"
CAST = {"A": ("ഷാനവാസ്", "gulf_returnee"), "B": ("ഉമ്മൂമ്മ", "ammachi"), "C": ("ജാഫർ", "shopkeeper")}

toon("ffx07", "profitable_shop", "B", CAST, "പലിശയോ,\nലാഭത്തിന്റെ പങ്കോ?", [
 ("C", "ഷാനവാസേ, ഒരാൾ കടയിൽ പണം ഇറക്കാമെന്ന്. പകരം ലാഭത്തിൽ പങ്ക്. ലോണിന്റെ പലിശ വേണ്ട."),
 ("A", "ഉമ്മൂമ്മാ, പലിശ ഇല്ലാത്തത് ലാഭമല്ലേ?"),
 ("B", "ലോൺ തിരിച്ചടച്ചാൽ തീർന്നു. പങ്ക് കൊടുത്താൽ പിന്നീടുള്ള എല്ലാ ലാഭത്തിലും അവർക്ക് ഭാഗം."),
 ("A", "അപ്പോൾ രണ്ടും കുറച്ച് വർഷത്തേക്ക് കണക്കാക്കി നോക്കാം.")],
 {"title": "ലോണോ പങ്കോ", "rows": [("ലോൺ", "പലിശ, പിന്നെ തീരും"), ("പങ്ക് (ഇക്വിറ്റി)", "എല്ലാ ലാഭത്തിലും"), ("താരതമ്യം", "വർഷങ്ങളിലേക്ക്")], "total": ("സ്ഥിരം ലാഭമുള്ള കട", "പലപ്പോഴും ലോൺ ലാഭം")},
 ["പലിശ കാണും, പങ്കിന്റെ ചെലവ് കാണില്ല.", "രണ്ടും വർഷങ്ങളിലേക്ക് കണക്കാക്കുക."], "പലിശ തീരും,\nപങ്ക് തീരില്ല", CTA_FUNDFIT,
 mentor="B", series=SER, ep=7, next="ബാങ്കിൽ വർക്കിംഗ് ക്യാപിറ്റൽ", scene="shop", theme="faq",
 cap_ml="ഷാനവാസിന്റെ കടയും കാശും, എപ്പിസോഡ് 7: ഇക്വിറ്റി (ബിസിനസിൽ പങ്ക്) കൊടുത്താൽ ആ ആൾ പങ്ക് കൈവശം വെക്കുന്നിടത്തോളം കാലം എല്ലാ ലാഭത്തിലും അവർക്ക് ഭാഗമുണ്ട്; ലോൺ പലിശയോടെ തിരിച്ചടച്ചാൽ തീരും. സ്ഥിരം ലാഭമുള്ള കടയ്ക്ക് പലപ്പോഴും ലോൺ ആണ് ചെലവ് കുറഞ്ഞത്; രണ്ടും കുറച്ച് വർഷത്തേക്ക് കണക്കാക്കി നോക്കൂ. ലോൺ അനുവദിക്കുന്നത് ബാങ്കിന്റെ തീരുമാനം. നിങ്ങൾ ഏതാണ് ആലോചിക്കുന്നത്?",
 cap_en="Shanavas's Shop and Money, episode 7: equity means giving a share of the business, and of every future profit for as long as the investor holds it; a loan is repaid with interest and then it's over. For a steady, profitable shop a loan is often the cheaper option; work both out over a few years. Loan approval is the bank's decision. Which one are you considering?",
 cap_mg="Shanavasinte kadayum kaashum, episode 7: equity (business-il pankku) koduthaal aa aal pankku kaivasham vekkunnidatholam kaalam ella laabhathilum avarkku bhaagamundu; loan palishayode thirichadachaal theerum. Sthiram laabhamulla kadaykku palappozhum loan aanu chelavu kuranjathu; randum kurachu varshathekku kanakkaakki nokkoo. Loan anuvadikkunnathu bank-inte theerumaanam. Ningal ethaanu aalochikkunnathu?")
