# Toon batch 07 for fssai (4 Dec, LOW-stock refill), episodes 12-13 of "സുമയുടെ ഹോം ബേക്കറി" (ep 11 teased "ഡെലിവറി ആപ്പിലെ നമ്പർ").
# SHORT format (4 dialogue lines). New FACTS_FSSAI lines checked 4 Dec 2026: platforms list only valid licence / registration holders,
# licence number displayed at the premises, label details shown online before sale (ep 12); FoSTaC Food Safety Supervisor per 25 food
# handlers in each premises, FIFO / FEFO records for manufacturers (ep 13). Never the old limits, a fee, a penalty or a promised approval.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

# ep 12: Daisy wants to type "any number" into the delivery app; the app may list only businesses with a valid licence / registration
toon("fsy12", "home_baker", "B", {"A": "സുമ", "B": "അമ്മൂമ്മ", "C": "ഡെയ്സി"}, "ആപ്പിൽ ഏതെങ്കിലും\nനമ്പർ ഇട്ടാലോ?", [
 ("C", "സുമേ, ഡെലിവറി ആപ്പ് FSSAI നമ്പർ ചോദിക്കുന്നു. ഏതെങ്കിലും ഒരു നമ്പർ ഇട്ടാൽ ആര് നോക്കാൻ?"),
 ("A", "അമ്മൂമ്മേ, ആപ്പുകാർ ശരിക്കും നോക്കുമോ?"),
 ("B", "സാധുവായ ലൈസൻസോ രജിസ്ട്രേഷനോ ഉള്ളവരെ മാത്രമേ ആപ്പ് ലിസ്റ്റ് ചെയ്യാവൂ. നിന്റെ ലൈസൻസ് നമ്പർ ഇടൂ."),
 ("B", "ബേക്കറിയിലും ആ നമ്പർ എല്ലാവരും കാണുന്നിടത്ത് വെക്കണം മോളേ.")],
 dict(title="നമ്പർ എവിടെയൊക്കെ?", rows=[("ഡെലിവറി ആപ്പിൽ", "സ്വന്തം സാധുവായ നമ്പർ"), ("ബേക്കറിയിൽ", "കാണുന്നിടത്ത് പ്രദർശിപ്പിക്കുക"), ("ഓൺലൈൻ പേജിൽ", "വാങ്ങും മുമ്പ് ലേബൽ വിവരം")], total=("കള്ള നമ്പർ", "ഒരിക്കലും വേണ്ട")),
 ["ആപ്പിലും ചുമരിലും ഒരേ സ്വന്തം നമ്പർ.", "ഓൺലൈനിൽ വാങ്ങും മുമ്പ് ലേബലിലെ വിവരങ്ങൾ കാണിക്കുക."],
 "ആപ്പിലും ചുമരിലും\nസ്വന്തം നമ്പർ", topics.CTA_FOOD, mentor="B", series="സുമയുടെ ഹോം ബേക്കറി", ep=12, next="ജോലിക്കാർ 30 ആയപ്പോൾ", scene="shop", theme="faq",
 cap_ml="ഡെലിവറി ആപ്പ് പോലുള്ള ലിസ്റ്റിംഗ് പ്ലാറ്റ്ഫോമുകൾ സാധുവായ FSSAI (ഫുഡ് സേഫ്റ്റി അതോറിറ്റി) ലൈസൻസോ രജിസ്ട്രേഷനോ ഉള്ളവരെ മാത്രമേ ലിസ്റ്റ് ചെയ്യാവൂ. കടയിലും ആ നമ്പർ എല്ലാവരും കാണുന്നിടത്ത് പ്രദർശിപ്പിക്കണം. ഓൺലൈനിൽ വാങ്ങും മുമ്പ് ലേബലിലെ നിർബന്ധ വിവരങ്ങളും കാണിക്കണം. ആപ്പിൽ ലിസ്റ്റ് ചെയ്യാൻ പോകുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Listing platforms like delivery apps may list only businesses holding a valid FSSAI (India's food safety authority) licence or registration. Your number must also be displayed where everyone can see it in your premises, and online buyers must see the label details before they buy. Send this to a friend about to list on an app.",
 cap_mg="Delivery app pole listing platform-ukal saadhuvaaya FSSAI (Food Safety Authority) licence-o registration-o ullavare maathrame list cheyyaavoo. Kadayilum aa number ellaavarum kaanunnidathu pradarshippikkanam. Online-il vaangum mumpu label-ile nirbandha vivarangalum kaanikkanam. App-il list cheyyaan pokunna oraalkku ithu ayakku.")

# ep 13: the bakery now has 30 people handling food: FoSTaC-trained Food Safety Supervisors (1 per 25 or part) and FIFO / FEFO records
toon("fsy13", "home_baker", "B", {"A": "സുമ", "B": "അമ്മൂമ്മ", "C": "ജിഷ"}, "ജോലിക്കാർ 30.\nസൂപ്പർവൈസർ ഒന്ന് മതിയോ?", [
 ("C", "സുമേ, ബേക്കറിയിൽ ഇപ്പോ മുപ്പത് പേരായല്ലോ. ഫോസ്റ്റാക്ക് പഠിച്ച ഒരു സൂപ്പർവൈസർ മതിയോ?"),
 ("A", "അമ്മൂമ്മേ, ഫോസ്റ്റാക്ക് എന്താ?"),
 ("B", "FSSAI-യുടെ ഭക്ഷ്യ സുരക്ഷാ പരിശീലനം. ഓരോ 25 ജോലിക്കാർക്കും പഠിച്ച ഒരു സൂപ്പർവൈസർ വേണം."),
 ("B", "മുപ്പതിന് രണ്ടുപേർ മോളേ. ആദ്യം വന്ന സ്റ്റോക്ക് ആദ്യം എടുക്കുക, അതിന്റെ രേഖയും.")],
 dict(title="ബേക്കറി വലുതാകുമ്പോൾ", rows=[("25 ജോലിക്കാർ വരെ", "1 സൂപ്പർവൈസർ"), ("26 മുതൽ 50 വരെ", "2 സൂപ്പർവൈസർ"), ("ഉണ്ടാക്കുന്ന യൂണിറ്റ്", "സ്റ്റോക്ക് രേഖ, ആദ്യം വന്നത് ആദ്യം")], total=("ഓരോ കെട്ടിടത്തിലും", "വെവ്വേറെ എണ്ണം")),
 ["ജോലിക്കാർ കൂടും മുമ്പ് സൂപ്പർവൈസറെ പഠിപ്പിക്കുക.", "ആദ്യം വന്നതോ ആദ്യം തീരുന്നതോ ആദ്യം ഉപയോഗിക്കുക."],
 "ആളുകൂടുമ്പോൾ\nപരിശീലനവും കൂടണം", topics.CTA_FSSAI, mentor="B", series="സുമയുടെ ഹോം ബേക്കറി", ep=13, next="സ്മൈലി സർട്ടിഫിക്കറ്റ്", scene="shop", theme="new",
 cap_ml="FoSTaC (ഫോസ്റ്റാക്ക്: FSSAI-യുടെ ഫുഡ് സേഫ്റ്റി ട്രെയിനിംഗ് ആൻഡ് സർട്ടിഫിക്കേഷൻ) പ്രകാരം ലൈസൻസുള്ള ഫുഡ് ബിസിനസിന് ഓരോ കെട്ടിടത്തിലും ഓരോ 25 ഫുഡ് കൈകാര്യം ചെയ്യുന്ന ജോലിക്കാർക്കും (അല്ലെങ്കിൽ അതിൽ കുറവിനും) പരിശീലനം നേടിയ ഒരു ഫുഡ് സേഫ്റ്റി സൂപ്പർവൈസർ വേണം. ഭക്ഷണം ഉണ്ടാക്കുന്ന യൂണിറ്റുകൾ രേഖകളും FIFO / FEFO (ആദ്യം വന്നത് / ആദ്യം കാലാവധി തീരുന്നത് ആദ്യം) രീതിയും പാലിക്കണം. ബേക്കറി വളർത്തുന്ന ഒരാൾക്ക് ഇത് അയക്കൂ.",
 cap_en="Under FoSTaC (FSSAI's Food Safety Training and Certification), a licensed food business needs at least one trained, certified Food Safety Supervisor for every 25 food handlers or part of 25 in each premises. Food manufacturing units must also keep records and use FIFO / FEFO (first in first out / first expiry first out). Send this to a friend whose bakery is growing.",
 cap_mg="FoSTaC (FSSAI-yude Food Safety Training and Certification) prakaaram licence-ulla food business-inu oro kettidathilum oro 25 food handlers-inum (allenkil athil kuravinum) parisheelanam nediya oru Food Safety Supervisor venam. Food undaakkunna unit-ukal rekhakalum FIFO / FEFO (aadyam vannathu / aadyam kaalaavadhi theerunnathu aadyam) reethiyum paalikkanam. Bakery valarthunna oraalkku ithu ayakku.")
