# fundfit toon 04 (4 Dec, 08:17 refill, helper A): "ഷാനവാസിന്റെ കടയും കാശും" ep 8, SHORT format (4 dialogue lines).
# CURRICULUM fundfit angle 5 (first time in the series): the hidden cost of stock on credit vs a bank working-capital limit;
# work it out before choosing. Facts only from topics.FACTS_FUNDFIT. Never promise a loan, sanction, rate or investor; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP
SER = "ഷാനവാസിന്റെ കടയും കാശും"
CAST = {"A": ("ഷാനവാസ്", "gulf_returnee"), "B": ("ഉമ്മൂമ്മ", "ammachi"), "C": ("ജാഫർ", "shopkeeper")}

toon("ffx08", "stock_credit", "B", CAST, "\"കടത്തിന് സ്റ്റോക്ക്,\nപലിശ ഇല്ലല്ലോ\"", [
 ("A", "ജാഫറേ, ബാങ്കിൽ ലിമിറ്റിന് പോണോ? സപ്ലയർ സിമന്റ് കടമായി തരുന്നുണ്ട്, പലിശയും ഇല്ല."),
 ("C", "ഷാനവാസേ, കടത്തിന് അയാളുടെ നിരക്ക് കൂടുതലല്ലേ? ഉടനെ പണം കൊടുത്താൽ കുറവും."),
 ("B", "അതാണ് ഒളിഞ്ഞ പലിശ മോനേ. ഒരു കൊല്ലത്തേക്ക് കൂട്ടി നോക്ക്, ബാങ്കിന്റെ പലിശയുമായി."),
 ("A", "ശരി ഉമ്മൂമ്മാ. രണ്ടും എഴുതി നോക്കിയിട്ടേ ബാങ്കിലേക്കുള്ളൂ.")],
 {"title": "കടമോ ലിമിറ്റോ", "rows": [("സപ്ലയർ കടം", "കൂടിയ നിരക്ക്"), ("ഉടൻ പണം", "കിട്ടുന്ന ലാഭം പോകും"), ("ബാങ്ക് ലിമിറ്റ്", "പലിശ, ബാങ്ക് തീരുമാനിക്കും")], "total": ("തീരുമാനം", "കൊല്ലത്തെ കണക്കിൽ")},
 ["പലിശ ഇല്ലാത്ത കടം എന്നൊന്നില്ല.", "രണ്ടിന്റെയും കൊല്ലത്തെ ചെലവ് എഴുതി നോക്കുക."], "പലിശ ഇല്ലാത്ത കടം\nഎന്നൊന്നില്ല", CTA_WORKINGCAP,
 mentor="B", series=SER, ep=8, next="പഴയ കടയ്ക്ക് പുതിയ യൂണിറ്റ് സ്കീം?", scene="shop", theme="faq",
 cap_ml="ഷാനവാസിന്റെ കടയും കാശും, എപ്പിസോഡ് 8: സപ്ലയറുടെ കടത്തിന് പലിശ ഇല്ലെന്ന് തോന്നും, പക്ഷേ കടത്തിനുള്ള കൂടിയ നിരക്കും ഉടനെ പണം കൊടുത്താൽ കിട്ടുന്ന ലാഭം പോകുന്നതും ചേർന്ന് ഒരു വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിനേക്കാൾ (ദൈനംദിന നടത്തിപ്പിനുള്ള ബാങ്ക് സൗകര്യം) ചെലവേറിയതാകാം. തീരുമാനിക്കും മുമ്പ് രണ്ടും ഒരു വർഷത്തേക്ക് കണക്കാക്കൂ; ലോൺ അനുവദിക്കുന്നത് ബാങ്കിന്റെ തീരുമാനം. നിങ്ങൾ കടമായി സ്റ്റോക്ക് എടുക്കുന്നുണ്ടോ?",
 cap_en="Shanavas's Shop and Money, episode 8: supplier credit looks interest-free, but the higher rate for credit and the saving lost by not paying cash can cost more than a working-capital loan (a bank facility for day-to-day running). Work both out over a year before choosing; loan approval is the bank's decision. Do you buy stock on credit?",
 cap_mg="Shanavasinte kadayum kaashum, episode 8: supplier-inte kadatthinu palisha illennu thonnum, pakshe kadatthinulla koodiya nirakkum udane panam koduthaal kittunna laabham pokunnathum chernnu oru working capital loan-inekkaal chelaveriyathaakaam. Theerumaanikkum mumbu randum oru varshatthekku kanakkaakku; loan anuvadikkunnathu bank-inte theerumaanam. Ningal kadamaayi stock edukkunnundo?")
