# kl toon 08 (4 Dec): series "ബിനുവിന്റെ പുതിയ കട", ep 13 (ep 12 teased "അടുത്ത സീസൺ"): Salma's tailoring shop from ep 12 got its licence but missed the 60-day Shops Act window; apply now on LCAS (CURRICULUM kl angles 8 + 11).
# Facts only from topics.FACTS_KL; no fee amounts, no penalties, no home-business rules. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_SHOPS, CTA_KSMART = topics.CTA_SHOPS, topics.CTA_KSMART
SER = "ബിനുവിന്റെ പുതിയ കട"

toon("lcx13", "new_shop", "B", {"A": "ബിനു", "B": "അപ്പൂപ്പൻ", "C": "സൽമ"}, "ലൈസൻസ് കിട്ടി.\nഷോപ്സ് ആക്ട് മറന്നു.\n75 ദിവസം!", [
 ("C", "ബിനൂ, പഞ്ചായത്ത് ലൈസൻസ് കിട്ടി. പക്ഷേ ഷോപ്സ് ആക്ട് മറന്നു. കട തുടങ്ങിയിട്ട് 75 ദിവസം!"),
 ("A", "അപ്പൂപ്പാ, 60 ദിവസം കഴിഞ്ഞല്ലോ. ഇനി അടുത്ത വർഷം നോക്കിയാൽ പോരേ?"),
 ("B", "പോരാ. ഇന്ന് തന്നെ LCAS-ൽ, അതായത് ലേബർ വകുപ്പിന്റെ ഓൺലൈൻ പോർട്ടലിൽ അപേക്ഷിക്ക്."),
 ("C", "പഞ്ചായത്ത് ലൈസൻസിന്റെ കോപ്പി കയ്യിലുണ്ട്. വൈകിയ ദിവസം ഇനി കൂട്ടണ്ട!")],
 dict(title="60 ദിവസം കഴിഞ്ഞെങ്കിൽ", rows=[("എപ്പോൾ", "ഇന്ന് തന്നെ"), ("എവിടെ", "LCAS പോർട്ടൽ, ഓൺലൈൻ"), ("കൂടെ", "ലൈസൻസ് കോപ്പി")], total=("കാത്തിരുന്നാൽ", "വൈകിയ ദിവസം കൂടും")),
 ["മറന്നത് ഓർത്ത ദിവസം തന്നെ അപേക്ഷിക്കുക.", "അടുത്ത കടയ്ക്ക് ലൈസൻസ് കിട്ടുന്ന ആഴ്ച തന്നെ ഷോപ്സ് ആക്ടും."],
 "ഓർത്ത ദിവസമാണ്\nശരിയായ ദിവസം", CTA_SHOPS, mentor="B", series=SER, ep=13, next="അടുത്ത സീസൺ", scene="shop", theme="faq",
 cap_ml="ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 13: കേരള ഷോപ്സ് ആൻഡ് കൊമേഴ്സ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ്സ് ആക്ട് രജിസ്ട്രേഷൻ കട തുടങ്ങി 60 ദിവസത്തിനകം വേണം. ആ സമയം കഴിഞ്ഞുപോയെങ്കിൽ അടുത്ത വർഷത്തേക്ക് മാറ്റരുത്: ഇന്ന് തന്നെ LCAS (ലേബർ കമ്മീഷണറേറ്റിന്റെ ഓൺലൈൻ പോർട്ടൽ) വഴി, തദ്ദേശ സ്ഥാപന ലൈസൻസ് കോപ്പിയോടെ അപേക്ഷിക്കൂ. നിങ്ങളുടെ കടയ്ക്ക് എത്ര ദിവസമായി?",
 cap_en="Binu's New Shop, episode 13: Salma got her panchayat licence but forgot the Shops Act registration, which is due within 60 days of starting. Past that window? Don't push it to next year: apply today online through LCAS (the Labour Commissionerate's online portal) with the local-body licence copy. How many days old is your shop?",
 cap_mg="Binuvinte puthiya kada, episode 13: Kerala Shops and Commercial Establishments Act registration kada thudangi 60 divasathinakam venam. Aa samayam kazhinjupoyenkil adutha varshathekku maattaruthu: innu thanne LCAS (Labour Commissionerate-inte online portal) vazhi, local body licence copiyode apekshikku. Ningalude kadaykku ethra divasamaayi?")
