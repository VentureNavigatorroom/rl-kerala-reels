# esop toon 02 (2 Dec, 12:17 slot): series "ഫർഹാനയുടെ ESOP കഥ", eps 5-6. Facts only from topics.FACTS_ESOP. Never promise option value, a payout, a valuation or tax savings; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_ESOP, CTA_OPTIONS = topics.CTA_ESOP, topics.CTA_OPTIONS
SER = "ഫർഹാനയുടെ ESOP കഥ"

toon("esx05", "investor_pool", "A", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ", "C": "ദീപക്"}, "ബോസ്:\n\"ESOP പൂൾ വെച്ചാൽ\nഎന്റെ പങ്ക് പോകും\"", [
 ("C", "ഫർഹാനേ, ഇൻവെസ്റ്റർ ESOP പൂൾ വേണമെന്ന് പറയുന്നു. അത് വെച്ചാൽ എന്റെ ശതമാനം കുറയില്ലേ?"),
 ("A", "ഉമ്മൂമ്മാ, ബോസിന്റെ പേടി ശരിയാണോ?"),
 ("B", "ശതമാനം കുറയും മോളേ. പൂളിലെ ഷെയറുകൾ കൂടി എണ്ണുമ്പോൾ എല്ലാവരുടെയും പങ്ക് ചെറുതാകും."),
 ("C", "അപ്പോൾ എത്ര ചെറിയ പൂൾ വെക്കാം?"),
 ("B", "ആദ്യം അടുത്ത കുറച്ച് വർഷം ആരെയൊക്കെ എടുക്കും എന്ന് എഴുതുക. അതിൽ നിന്ന് പൂൾ. ക്യാപ് ടേബിളിൽ അത് വ്യക്തമായി കാണിക്കുക.")],
 dict(title="ESOP പൂൾ", rows=[("പൂൾ", "ക്യാപ് ടേബിളിൽ"), ("സ്ഥാപകരുടെ ശതമാനം", "കുറയും"), ("വലിപ്പം", "നിയമന പ്ലാനിൽ നിന്ന്")], total=("ഇൻവെസ്റ്റർ", "ഇത് നോക്കും")),
 ["ചെറിയ കഷണം കൊടുത്ത് വലിയ ടീം ഉണ്ടാക്കുന്നതാണ് പൂൾ.", "ഊഹത്തിൽ നിന്നല്ല, ആരെ എടുക്കും എന്നതിൽ നിന്ന് വലിപ്പം."],
 "പൂളിന്റെ വലിപ്പം\nനിയമന പ്ലാനിൽ നിന്ന്", CTA_ESOP, mentor="B", series=SER, ep=5, next="ബോസിന് തന്നെ ESOP കിട്ടുമോ?", scene="office", theme="faq",
 cap_ml="ESOP പൂൾ (ജീവനക്കാർക്കായി മാറ്റിവെക്കുന്ന ഷെയറുകൾ) സ്ഥാപകരുടെ ശതമാനം കുറയ്ക്കും, ഇൻവെസ്റ്റർമാർ അത് ക്യാപ് ടേബിളിൽ നോക്കും. പൂളിന്റെ വലിപ്പം വരും വർഷങ്ങളിലെ നിയമന പ്ലാനിൽ നിന്ന് തീരുമാനിക്കുക. നിങ്ങളുടെ പൂൾ എങ്ങനെ തീരുമാനിച്ചു?",
 cap_en="Deepak worried the ESOP pool would shrink his share. It does: a pool (shares set aside for employees) reduces founders' percentage, and investors check it in the cap table. Size it from your hiring plan for the next few years. How did you size yours?",
 cap_mg="ESOP pool (jeevanakkaarkkaayi maattivekkunna shareukal) sthaapakarude shathamaanam kuraykkum, investormaar athu cap tableil nokkum. Poolinte valippam varum varshangalile niyamana planil ninnu theerumaanikkuka. Ningalude pool engane theerumaanicchu?")

toon("esx06", "founder_esop", "B", {"A": "ഫർഹാന", "B": "ഉമ്മൂമ്മ", "C": "ദീപക്"}, "\"ഞാൻ ഫൗണ്ടറല്ലേ,\nഎനിക്കും ESOP\nഎടുക്കാമല്ലോ\"", [
 ("C", "ഫർഹാനേ, ടീമിന് ESOP കൊടുക്കുമ്പോൾ എനിക്കും കുറച്ച് എടുക്കാമല്ലോ."),
 ("A", "ഉമ്മൂമ്മാ, ബോസിന് പത്ത് ശതമാനത്തിലധികം ഷെയർ ഉണ്ട്. പറ്റുമോ?"),
 ("B", "സാധാരണ പറ്റില്ല. പത്ത് ശതമാനത്തിലധികം ഉള്ള പ്രൊമോട്ടർമാർക്കും ഡയറക്ടർമാർക്കും ESOP ഇല്ല."),
 ("C", "ഒരു വഴിയുമില്ലേ?"),
 ("B", "ഡിപിഐഐടി അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പിന് തുടങ്ങിയത് മുതൽ പത്ത് വർഷം വരെ കൊടുക്കാം. ആദ്യം ആ രേഖ നോക്ക്.")],
 dict(title="ഫൗണ്ടർക്ക് ESOP", rows=[("10%-ൽ കൂടുതൽ ഷെയർ", "സാധാരണ ഇല്ല"), ("ഡിപിഐഐടി സ്റ്റാർട്ടപ്പ്", "ഇളവുണ്ട്"), ("ഇളവിന്റെ കാലം", "10 വർഷം വരെ")], total=("ആദ്യം", "അംഗീകാരം നോക്കുക")),
 ["നിയമം ചോദിച്ചിട്ട് എടുക്കുക, എടുത്തിട്ട് ചോദിക്കരുത്.", "ഡിപിഐഐടി അംഗീകാരം ഉണ്ടെന്ന് രേഖ കൊണ്ട് ഉറപ്പിക്കുക."],
 "നിയമം ചോദിച്ചിട്ട്\nഎടുക്കുക", CTA_OPTIONS, mentor="B", series=SER, ep=6, next="വെസ്റ്റിംഗിന് മുമ്പ് ജോലി വിട്ടാൽ?", scene="home", theme="faq",
 cap_ml="10%-ൽ കൂടുതൽ ഷെയറുള്ള പ്രൊമോട്ടർമാർക്കും ഡയറക്ടർമാർക്കും സാധാരണ ESOP കിട്ടില്ല. DPIIT (കേന്ദ്രത്തിന്റെ സ്റ്റാർട്ടപ്പ് അംഗീകാരം) ഉള്ള സ്റ്റാർട്ടപ്പിന് തുടങ്ങിയത് മുതൽ 10 വർഷം വരെ ഇളവുണ്ട്. നിങ്ങളുടെ കമ്പനിക്ക് DPIIT അംഗീകാരം ഉണ്ടോ?",
 cap_en="Deepak, a founder with over 10%, wanted ESOPs too. Normally promoters and directors holding more than 10% can't get them, but a DPIIT-recognised startup can grant them for up to 10 years from incorporation. Is your company DPIIT-recognised?",
 cap_mg="10%-il kooduthal shareulla promotermaarkkum directormaarkkum saadhaarana ESOP kittilla. DPIIT ulla startupinu thudangiyathu muthal 10 varsham vare ilavundu. Ningalude companykku DPIIT angeekaaram undo?")
