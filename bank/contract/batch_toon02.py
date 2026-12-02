# contract toon 02 (2 Dec, 12:17 slot): series "ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ", eps 5-6. Facts only from topics.FACTS_CONTRACT. General information, not legal advice; never promise a dispute outcome; no stamp duty amounts; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR
SER = "ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ"

toon("kcx05", "client_deal", "A", {"A": "ഡെയ്സി", "B": "അപ്പൂപ്പൻ"}, "സ്റ്റുഡിയോ വാടക കരാർ:\nഒപ്പിട്ടു, മേശയിൽ വെച്ചു.\nസ്റ്റാമ്പും ഇല്ല", [
 ("A", "അപ്പൂപ്പാ, സ്റ്റുഡിയോ മുറിയുടെ വാടക കരാർ ഒപ്പിട്ടു. ഉടമയും ഞാനും മാത്രം അറിഞ്ഞാൽ പോരേ?"),
 ("B", "കേരളത്തിൽ കരാറുകൾക്ക് സ്റ്റാമ്പ് നിയമമുണ്ട് മോളേ. ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്തത് തർക്കം വന്നാൽ തെളിവായി എടുക്കാതിരിക്കാം."),
 ("A", "പിന്നെ എടുക്കണമെങ്കിൽ?"),
 ("B", "കുറവുള്ള ഡ്യൂട്ടിയും പിഴയും അടയ്ക്കണം. ഇ-സ്റ്റാമ്പിംഗ് ഉണ്ട്. കുറച്ച് കാലത്തിൽ കൂടുതലുള്ള വാടക കരാറുകൾ രജിസ്റ്റർ ചെയ്യുകയും വേണം."),
 ("A", "എന്റെ കരാറിന് രജിസ്ട്രേഷൻ വേണോ എന്ന് ഇന്ന് തന്നെ ചോദിക്കാം.")],
 dict(title="വാടക കരാർ", rows=[("സ്റ്റാമ്പ്", "ഒപ്പിടും മുമ്പ്"), ("ഇ-സ്റ്റാമ്പിംഗ്", "ലഭ്യമാണ്"), ("രജിസ്ട്രേഷൻ", "കാലാവധി അനുസരിച്ച്")], total=("സ്റ്റാമ്പില്ലാത്തത്", "തെളിവിന് തടസ്സം")),
 ["കടലാസ് ഒപ്പിടും മുമ്പ് സ്റ്റാമ്പ് നോക്കുക.", "ഇത് പൊതുവായ വിവരം; സ്വന്തം കരാറിന് വക്കീലിനോട് ചോദിക്കുക."],
 "ഒപ്പിനൊപ്പം\nസ്റ്റാമ്പും", CTA_CONTRACT, mentor="B", series=SER, ep=5, next="ആൽബം പ്രിന്റർ വൈകിപ്പിച്ചാൽ?", scene="home", theme="faq",
 cap_ml="കേരള സ്റ്റാമ്പ് ആക്റ്റ്, 1959 പ്രകാരം ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാർ, കുറവുള്ള ഡ്യൂട്ടിയും പിഴയും അടയ്ക്കുന്നത് വരെ തെളിവായി സ്വീകരിക്കാതിരിക്കാം. ഇ-സ്റ്റാമ്പിംഗ് ലഭ്യമാണ്; ചില കാലാവധിക്ക് മുകളിലുള്ള വാടക കരാറുകൾ രജിസ്റ്റർ ചെയ്യണം. നിങ്ങളുടെ വാടക കരാർ സ്റ്റാമ്പ് ചെയ്തതാണോ?",
 cap_en="Daisy signed her studio lease on plain paper. Under the Kerala Stamp Act, 1959, an agreement that is not properly stamped can be refused as evidence until the deficit duty and a penalty are paid. E-stamping is available, and leases above a certain term must also be registered. Is your lease stamped?",
 cap_mg="Kerala Stamp Act, 1959 prakaaram shariyaayi stamp cheyyaattha karaar, kuravulla dutyum pizhayum adaykkunnathu vare thelivaayi sweekarikkaathirikkaam. E-stamping labhyamaanu; chila kaalaavadhikku mukalilulla vaadaka karaarukal register cheyyanam. Ningalude vaadaka karaar stamp cheythathaano?")

toon("kcx06", "vendor_deal", "B", {"A": "ഡെയ്സി", "B": "അപ്പൂപ്പൻ", "C": "ടോമി"}, "കല്യാണം ഞായറാഴ്ച.\nആൽബം പ്രിന്റർ:\n\"അടുത്ത മാസം\"", [
 ("C", "ഡെയ്സീ, പ്രിന്റർ ആൽബം അടുത്ത മാസമേ തരൂ എന്ന്. കുടുംബം ഇപ്പോൾ തന്നെ വിളിക്കുന്നു."),
 ("A", "അപ്പൂപ്പാ, അവനോട് ഞാൻ ഫോണിൽ പറഞ്ഞതാണ് രണ്ടാഴ്ച എന്ന്."),
 ("B", "ഫോണിലെ വാക്കിന് ഭാരം കുറവാണ് മോളേ. സപ്ലയർ കരാറിൽ എന്ത്, എപ്പോൾ, എങ്ങനെ എന്ന് എഴുതണം."),
 ("C", "പ്രിന്റിൽ നിറം തെറ്റിയാലോ?"),
 ("B", "അതും എഴുതണം. ഗുണനിലവാരം, വൈകിയാൽ എന്ത്, കേടുണ്ടെങ്കിൽ എന്ത്. ഇനി ഓർഡറിന് മുമ്പ് ഇത് ഒപ്പിടുക.")],
 dict(title="സപ്ലയർ കരാർ", rows=[("എന്ത്, എത്ര", "വ്യക്തമായി"), ("എപ്പോൾ എത്തിക്കും", "തീയതിയോടെ"), ("വൈകൽ, കേട്", "എന്ത് ചെയ്യും")], total=("ഫോണിലെ വാക്ക്", "തെളിവ് കുറവ്")),
 ["നിന്റെ ക്ലയന്റിന് കൊടുത്ത വാക്ക് സപ്ലയറുടെ കരാറിലും വേണം.", "ഇത് പൊതുവായ വിവരം; സ്വന്തം കേസിന് വക്കീലിനെ കാണുക."],
 "ക്ലയന്റിന് കൊടുത്ത വാക്ക്\nസപ്ലയറുടെ കരാറിലും", CTA_VENDOR, mentor="B", series=SER, ep=6, next="കൂടെയുള്ള ഫോട്ടോഗ്രാഫർ ടീം വിട്ടാൽ?", scene="shop", theme="new",
 cap_ml="സപ്ലയർ കരാറിൽ എന്ത്, എത്ര, എപ്പോൾ എത്തിക്കും, ഗുണനിലവാരം, വൈകിയാലും കേടുണ്ടെങ്കിലും എന്ത് എന്നിവ എഴുതണം. ക്ലയന്റിന് നിങ്ങൾ കൊടുത്ത തീയതി സപ്ലയറുടെ കരാറിലും ഉണ്ടാകണം. നിങ്ങളുടെ സപ്ലയർമാരുമായി കരാർ ഉണ്ടോ?",
 cap_en="Daisy's album printer said next month, though she had agreed two weeks on the phone. A supplier agreement should state what, how much, delivery date, quality, and what happens on delay or defects, so the date you give your client is backed by your supplier's contract. Do you have one with your suppliers?",
 cap_mg="Supplier karaaril enthu, ethra, eppol etthikkum, gunanilavaaram, vaikiyaalum kedundenkilum enthu enniva ezhuthanam. Clientinu ningal kodutha theeyathi supplierude karaarilum undaakanam. Ningalude suppliermaarumaayi karaar undo?")
