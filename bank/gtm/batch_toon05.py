# gtm toon series ep 10 (4 Dec, 08:17 refill), SHORT format. The first distributor: write the sales script from founder-led
# sales first, then hand it over; the distributor's margin comes back from the shelf MRP. Facts only from topics.FACTS_GTM; no statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("jmx10", "distributor_route", "B", {"A": "അഖിൽ", "B": "അപ്പൂപ്പൻ"}, "ഡിസ്ട്രിബ്യൂട്ടർ ചോദിച്ചു:\n\"കടക്കാരോട്\nഞാൻ എന്ത് പറയും?\"", [
 ("A", "അപ്പൂപ്പാ, ആദ്യ ഡിസ്ട്രിബ്യൂട്ടർ റെഡി. പക്ഷേ കടക്കാരോട് എന്ത് പറയണമെന്ന് ചോദിക്കുന്നു."),
 ("B", "നീ ഇതുവരെ കൈകൊണ്ട് വിറ്റില്ലേ? കടക്കാർ ചോദിച്ച സംശയങ്ങൾ എഴുതിയിട്ടുണ്ടോ?"),
 ("A", "ഉണ്ട്. എക്സ്പയറി, തിരിച്ചെടുക്കൽ, അവരുടെ മാർജിൻ. മൂന്നിനും എന്റെ മറുപടിയും."),
 ("B", "അതാണ് സെയിൽസ് സ്ക്രിപ്റ്റ്. ഒരു പേജിൽ എഴുതി അയാൾക്ക് കൊടുക്ക്.")],
 {"title": "ഡിസ്ട്രിബ്യൂട്ടർക്ക് കൊടുക്കേണ്ടത്", "rows": [("സംശയങ്ങൾ", "നീ കേട്ടത്"), ("മറുപടികൾ", "ഒരു പേജ് സ്ക്രിപ്റ്റ്"), ("മാർജിൻ", "എംആർപിയിൽ നിന്ന് പിറകോട്ട്")], "total": ("ആദ്യ മാസം", "കൂടെ ഒരു റൗണ്ട്")},
 ["ആദ്യം നീ വിൽക്ക്, പിന്നെ എഴുത്.", "സ്ക്രിപ്റ്റ് ഇല്ലാത്ത ഡിസ്ട്രിബ്യൂട്ടർ വെറും ഡെലിവറി."], "ആദ്യം നീ വിൽക്ക്,\nപിന്നെ അവർ", topics.CTA_GTM,
 mentor="B", series="അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ", ep=10, next="രണ്ടാമത്തെ ടൗൺ", scene="shop", theme="new",
 cap_ml="അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ, എപ്പിസോഡ് 10: ഡിസ്ട്രിബ്യൂട്ടറെ ഏൽപ്പിക്കും മുമ്പ് ഫൗണ്ടർ തന്നെ കുറച്ച് കടകളിൽ വിൽക്കുക; കടക്കാർ ചോദിക്കുന്ന സംശയങ്ങളും നിങ്ങളുടെ മറുപടികളും ഒരു പേജ് സെയിൽസ് സ്ക്രിപ്റ്റാക്കി കൊടുക്കുക. ഡിസ്ട്രിബ്യൂട്ടർക്കും കടയ്ക്കും സ്വന്തം മാർജിൻ വേണം, അത് MRP-യിൽ (പരമാവധി വിൽപ്പന നിരക്ക്) നിന്ന് പിറകോട്ട് കണക്കാക്കുക. നിങ്ങളുടെ കടക്കാർ ആദ്യം ചോദിക്കുന്നത് എന്ത്?",
 cap_en="Akhil's First Customers, episode 10: before you hand over to a distributor, sell to a few shops yourself; turn the shopkeepers' questions and your answers into a one-page sales script and give it to them. The distributor and the shop each need their own margin, worked back from the MRP (the maximum retail rate printed on the pack, tax included). What do shopkeepers ask you first?",
 cap_mg="Akhilinte aadya customer-maar, episode 10: distributor-e elppikkum mumbu founder thanne kurachu kadakalil vilkkuka; kadakkaar chodikkunna samshayangalum ningalude marupadikalum oru page sales script aakki kodukkuka. Distributor-kkum kadaykkum swantham margin venam, athu MRP-yil (paramaavadhi vilppana nirakku) ninnu pirakottu kanakkaakkuka. Ningalude kadakkaar aadyam chodikkunnathu enthu?")
