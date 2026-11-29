# gtm seed (29 Nov evening): toon series ep 1-4 + 3 3D reels. Facts only from topics.FACTS_GTM. No prices, no promised sales, no statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("jmx01", "first_customers", "B", {"A": "അഖിൽ", "B": "അപ്പൂപ്പൻ", "C": "ദിവ്യ"}, "എന്റെ കസ്റ്റമർ:\nഎല്ലാവരും!", [
 ("A", "അപ്പൂപ്പാ, എന്റെ ഹെൽത്തി സ്നാക്സ് എല്ലാവർക്കും പറ്റും. അതുകൊണ്ട് എല്ലാവരോടും വിൽക്കാം."),
 ("C", "എല്ലാവരോടും എന്ന് പറഞ്ഞാൽ ആരോടും ഇല്ല എന്നാ."),
 ("B", "ശരിയാ. ആദ്യം ഒരു കൂട്ടം മതി. ഉദാഹരണത്തിന് ഒരു ടൗണിലെ ജിമ്മിൽ പോകുന്നവർ. അവർ എവിടെ, എങ്ങനെ വാങ്ങുന്നു എന്ന് നോക്ക്.")],
 dict(title="ആദ്യ കസ്റ്റമർ", rows=[("ആര്", "ഒരു കൂട്ടം"), ("എവിടെ", "ഒരു സ്ഥലം"), ("പ്രശ്നം", "ഒന്ന്")], total=("എല്ലാവരും", "ആരുമല്ല")),
 ["ആദ്യ കസ്റ്റമറെ ഒറ്റ വാക്യത്തിൽ എഴുതുക.", "അവർ ഇപ്പോൾ എവിടെ വാങ്ങുന്നു എന്ന് കണ്ടെത്തുക."],
 "ഒരു കസ്റ്റമർ,\nഒരു സ്ഥലം", topics.CTA_GTM, mentor="B", series="അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ", ep=1, next="ഏത് ചാനൽ ആദ്യം?", scene="shop", theme="faq")

toon("jmx02", "d2c_launch", "B", {"A": "അഖിൽ", "B": "അപ്പൂപ്പൻ"}, "പത്ത് ചാനലും\nഒരുമിച്ച്\nതുടങ്ങി", [
 ("A", "അപ്പൂപ്പാ, ഇൻസ്റ്റഗ്രാം, വെബ്സൈറ്റ്, ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസ്, കടകൾ എല്ലാം ഒരുമിച്ച് തുടങ്ങി. ഒന്നിലും വിൽപ്പനയില്ല."),
 ("B", "എല്ലാം പകുതി ചെയ്താൽ ഒന്നും പഠിക്കില്ല. ഒരു ചാനൽ തിരഞ്ഞെടുക്ക്. അത് നന്നായി ടെസ്റ്റ് ചെയ്യ്. ഫലം നോക്കി അടുത്തത്.")],
 dict(title="ചാനൽ ടെസ്റ്റ്", rows=[("ആദ്യം", "ഒരു ചാനൽ"), ("നോക്കേണ്ടത്", "എത്ര പേർ വാങ്ങി"), ("പിന്നെ", "അടുത്ത ചാനൽ")], total=("എല്ലാം ഒരുമിച്ച്", "ഒന്നും പഠിക്കില്ല")),
 ["കസ്റ്റമർ ഇപ്പോൾ ഉള്ള ഒരു ചാനൽ തിരഞ്ഞെടുക്കുക.", "അതിൽ ഫലം കണ്ട ശേഷം മാത്രം അടുത്തത്."],
 "ഒരു ചാനൽ,\nനന്നായി", topics.CTA_FIRSTSALE, mentor="B", series="അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ", ep=2, next="ഡിസ്ട്രിബ്യൂട്ടർക്ക് മാർജിൻ", scene="office", theme="faq")

toon("jmx03", "distributor_route", "B", {"A": "അഖിൽ", "B": "അപ്പൂപ്പൻ", "C": "അജ്മൽ"}, "കടയിൽ വെക്കാൻ\nസമ്മതിച്ചു.\nപക്ഷേ ലാഭമില്ല", [
 ("C", "അഖിലേ, ഡിസ്ട്രിബ്യൂട്ടർക്കും കടയ്ക്കും മാർജിൻ കൊടുത്തപ്പോൾ നിനക്ക് എന്ത് ബാക്കി?"),
 ("A", "ഒന്നും ഇല്ല! MRP ആദ്യമേ ഇട്ടുപോയി."),
 ("B", "ഷെൽഫിലെ MRP-യിൽ നിന്ന് പിറകോട്ട് കണക്കാക്കണം. കടയുടെ മാർജിൻ, ഡിസ്ട്രിബ്യൂട്ടറുടെ മാർജിൻ, പിന്നെ നിന്റെ ലാഭം.")],
 dict(title="MRP കണക്ക്", rows=[("ഷെൽഫ് MRP", "ആദ്യം"), ("കടയുടെ മാർജിൻ", "കുറയ്ക്കുക"), ("ഡിസ്ട്രിബ്യൂട്ടർ മാർജിൻ", "കുറയ്ക്കുക")], total=("ബാക്കി", "നിന്റെ ലാഭം")),
 ["ഷെൽഫ് MRP-യിൽ നിന്ന് പിറകോട്ട് കണക്കാക്കുക.", "ബാക്കി ലാഭം പോരെങ്കിൽ ചാനൽ മാറ്റുക."],
 "MRP-യിൽ നിന്ന്\nപിറകോട്ട്", topics.CTA_GTM, mentor="B", series="അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ", ep=3, next="ആദ്യ സെയിൽ ആര് ചെയ്യും?", scene="shop", theme="faq")

toon("jmx04", "b2b_service_gtm", "B", {"A": "അഖിൽ", "B": "അപ്പൂപ്പൻ"}, "സെയിൽസ് ടീം\nവേണോ?", [
 ("A", "അപ്പൂപ്പാ, ഒരു സെയിൽസ് ടീമിനെ എടുത്താലോ? എനിക്ക് വിൽക്കാൻ മടിയാ."),
 ("B", "ആദ്യ സെയിലുകൾ നീ തന്നെ ചെയ്യണം. കസ്റ്റമർ എന്ത് ചോദിക്കുന്നു, എന്തിന് മടിക്കുന്നു എന്ന് നീ പഠിക്കും. പിന്നെ അത് സ്ക്രിപ്റ്റാക്കാം.")],
 dict(title="ആദ്യ സെയിൽ", rows=[("ആര് വിൽക്കും", "ഫൗണ്ടർ"), ("പഠിക്കുന്നത്", "കസ്റ്റമറുടെ സംശയം"), ("പിന്നെ", "സെയിൽസ് സ്ക്രിപ്റ്റ്")], total=("ടീം", "അതിന് ശേഷം")),
 ["ആദ്യ കസ്റ്റമർമാരോട് നേരിട്ട് സംസാരിക്കുക.", "അവരുടെ ചോദ്യങ്ങൾ എഴുതി വെക്കുക."],
 "ആദ്യം നീ,\nപിന്നെ ടീം", topics.CTA_FIRSTSALE, mentor="B", series="അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ", ep=4, next="അടുത്ത സീസൺ", scene="office", theme="faq")

duo('jmd001', 'local_shop_gtm', 'A', 'office', 'കട തുറന്നു.\nആരും\nഅറിഞ്ഞില്ല', [('A', 'wide', 'രാഹുലേ, പുതിയ ബേക്കറി തുറന്നിട്ട് രണ്ടാഴ്ച. നാട്ടുകാർ പോലും അറിഞ്ഞിട്ടില്ല.'), ('V', 'V', 'നേഹ, ആളുകൾ അടുത്തുള്ള കട തിരയുന്നത് ഫോണിലാണ്.'), ('A', 'A', 'അപ്പോൾ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ ഉണ്ടാക്കൂ. ഫോട്ടോ, സമയം, ഫോൺ നമ്പർ ഇടൂ. ആദ്യ കസ്റ്റമർമാരോട് റിവ്യൂ ചോദിക്കൂ.'), ('A', 'wide', 'പിന്നെ വാട്സ്ആപ്പിൽ ഒരു കസ്റ്റമർ ലിസ്റ്റും.'), ('V', 'wide', 'ആദ്യം അടുത്തുള്ളവർ.')],
 'ആദ്യം\nഅടുത്തുള്ളവർ', topics.CTA_GTM, theme='faq',
 cap_ml='പുതിയ കട തുറന്നാൽ ആദ്യ കസ്റ്റമർമാർ അടുത്തുള്ളവരാണ്. അവർ ഫോണിൽ തിരയുമ്പോൾ നിങ്ങളെ കാണണം: ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ, ഫോട്ടോ, സമയം, ഫോൺ നമ്പർ. പിന്നെ വാട്സ്ആപ്പിൽ ഒരു കസ്റ്റമർ ലിസ്റ്റ്. നിങ്ങളുടെ കട ഗൂഗിളിൽ കാണുമോ?',
 cap_en='When you open a local shop, your first customers live nearby, and they search on their phones. Set up a Google Business Profile with photos, hours and your number, ask early customers for reviews, and keep a WhatsApp customer list. Can people find your shop on Google?',
 cap_mg='Puthiya kada thurannaal aadya customers aduthullavaraanu. Avar phone-il thirayumpol ningale kaananam: Google Business Profile, photo, samayam, phone number. Pinne WhatsApp-il oru customer list. Ningalude kada Google-il kaanumo?')

duo('jmd002', 'first_customers', 'B', 'metro', 'പരസ്യത്തിന്\nപൈസ കളഞ്ഞു.\nഒരു ഓർഡറുമില്ല', [('A', 'wide', 'കിരണേ, ആദ്യ മാസം തന്നെ പരസ്യത്തിന് നല്ലൊരു തുക ചെലവാക്കി. ഓർഡർ വന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ നീ നേരിട്ട് കണ്ടോ?'), ('A', 'A', 'ഇല്ല, പരസ്യം അത് ചെയ്യുമെന്ന് വിചാരിച്ചു.'), ('V', 'V', 'നേരിട്ട് വിൽക്കുമ്പോൾ ആണ് അവർ എന്തിന് വാങ്ങുന്നു, എന്തിന് മടിക്കുന്നു എന്ന് അറിയുന്നത്. അത് അറിഞ്ഞിട്ട് പരസ്യം.'), ('A', 'wide', 'ആദ്യം പത്ത് പേർ, കൈകൊണ്ട്.'), ('V', 'wide', 'പിന്നെ പരസ്യം.')],
 'ആദ്യം കൈകൊണ്ട്,\nപിന്നെ പരസ്യം', topics.CTA_FIRSTSALE, theme='faq',
 cap_ml='ആദ്യ കസ്റ്റമർമാരെ കിട്ടാൻ പരസ്യം മാത്രം പോരാ. ആദ്യത്തെ കുറച്ച് പേരോട് ഫൗണ്ടർ തന്നെ വിൽക്കുമ്പോൾ അവർ എന്തിന് വാങ്ങുന്നു, എന്തിന് മടിക്കുന്നു എന്ന് പഠിക്കും. അത് അറിഞ്ഞിട്ട് പരസ്യത്തിന് ചെലവാക്കൂ. നിങ്ങളുടെ ആദ്യ പത്ത് കസ്റ്റമർമാരെ നിങ്ങൾ നേരിട്ട് കണ്ടോ?',
 cap_en="Ads alone rarely bring your first customers. When the founder sells to the first few people by hand, you learn why they buy and why they hesitate; spend on ads after that. Have you met your first ten customers yourself?",
 cap_mg='Aadya customers-ine kittaan ad maathram poraa. Aadyathe kurachu perodu founder thanne vilkkumpol avar enthinu vaangunnu, enthinu madikkunnu ennu padikkum. Athu arinjittu ad-inu chelavaakku. Ningalude aadya pathu customers-ine ningal nerittu kando?')

duo('jmd003', 'b2b_service_gtm', 'A', 'office', 'പിച്ച് ഡെക്കിൽ\nGTM സ്ലൈഡ്\nകാലി', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ ചോദിച്ചു: ആദ്യ നൂറ് കസ്റ്റമർമാരെ എങ്ങനെ കിട്ടും? ഞാൻ പരുങ്ങി.'), ('V', 'V', 'നേഹ, ഡെക്കിൽ ഗോ-ടു-മാർക്കറ്റ് എന്താ എഴുതിയത്?'), ('A', 'A', 'സോഷ്യൽ മീഡിയ, പരസ്യം, പാർട്ണർഷിപ്പ്.'), ('V', 'V', 'അത് പ്ലാൻ അല്ല. ആര് ആദ്യ കസ്റ്റമർ, ഏത് ചാനൽ, ഒരാളെ കിട്ടാൻ എത്ര ചെലവ്, ഇപ്പോൾ എത്ര പേർ വാങ്ങി: ഇതാണ് വേണ്ടത്.'), ('A', 'wide', 'ഇതിനകം ഉള്ള കസ്റ്റമർമാരിൽ നിന്ന് തുടങ്ങാം.'), ('V', 'wide', 'വാക്കല്ല, കണക്ക്.')],
 'വാക്കല്ല,\nകണക്ക്', topics.CTA_GTM, theme='faq',
 cap_ml='പിച്ച് ഡെക്കിലെ ഗോ-ടു-മാർക്കറ്റ് (GTM) സ്ലൈഡിൽ "സോഷ്യൽ മീഡിയ, പരസ്യം" എന്ന് മാത്രം പോരാ. ആദ്യ കസ്റ്റമർ ആര്, ഏത് ചാനൽ, ഒരാളെ കിട്ടാനുള്ള ചെലവ്, ഇതുവരെ വാങ്ങിയവർ: ഇതാണ് ഇൻവെസ്റ്റർ നോക്കുന്നത്. നിങ്ങളുടെ GTM സ്ലൈഡിൽ എന്താണ്?',
 cap_en="'Social media, ads, partnerships' is not a go-to-market (GTM) plan. Investors look for who the first customer is, which channel, what each customer costs to win, and how many have bought so far. What does your GTM slide say?",
 cap_mg='Pitch deck-ile go-to-market (GTM) slide-il "social media, ad" ennu maathram poraa. Aadya customer aaru, ethu channel, oraale kittaanulla chelavu, ithuvare vaangiyavar: ithaanu investor nokkunnathu. Ningalude GTM slide-il enthaanu?')
