# price tips 03 (4 Dec, 04:17 refill): theme "tip", SHORT format (4 dialogue lines). Markup to margin in one step, a discount floor
# staff can't cross, working back from a GST-inclusive rate, a log of rate changes. Facts only from topics.FACTS_PRICE.
# Percentages and example units only: never a rupee price, never our fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("pzt009", "new_product_price", "A", "classroom", "25% മാർക്കപ്പ്.\nമാർജിൻ എത്ര?", [
 ("A","wide","ആദർശേ, ചെലവിൽ 25% കൂട്ടിയാണ് വിൽക്കുന്നത്. അപ്പോൾ മാർജിൻ എത്രയാ?"),
 ("V","V","നിമ്മീ, 25-നെ 125 കൊണ്ട് ഹരിക്ക്, അതായത് നൂറും മാർക്കപ്പും ചേർന്നതുകൊണ്ട്. 20% മാർജിൻ."),
 ("A","A","അപ്പോൾ 50% മാർക്കപ്പ് ഏകദേശം 33% മാർജിൻ. ഇനി ഷീറ്റിൽ രണ്ടും എഴുതാം."),
 ("V","wide","മാർക്കപ്പ് ചെലവിൽ, മാർജിൻ നിരക്കിൽ.")],
 "25% മാർക്കപ്പ് എന്നാൽ\n20% മാർജിൻ", topics.CTA_MARGIN, theme="tip",
 cap_ml="മാർക്കപ്പ് (ചെലവിന് മുകളിലെ ലാഭം) മാർജിനാക്കാൻ (വിൽക്കുന്ന നിരക്കിലെ ലാഭ ശതമാനം) ഒരു വഴി: മാർക്കപ്പ് ÷ (1 + മാർക്കപ്പ്). 25% മാർക്കപ്പ് = 20% മാർജിൻ, 50% മാർക്കപ്പ് = ഏകദേശം 33% മാർജിൻ. നിങ്ങളുടെ ഷീറ്റിൽ ഏതാണ് എഴുതുന്നത്?",
 cap_en="To turn a markup (profit on cost) into a margin (profit as a share of the selling price): markup ÷ (1 + markup). A 25% markup is a 20% margin; a 50% markup is about a 33% margin. Which one does your sheet show?",
 cap_mg="Markup (chelavinu mukalile laabham) margin-aakkaan (vilkkunna nirakkile laabha shathamaanam) oru vazhi: markup ÷ (1 + markup). 25% markup = 20% margin, 50% markup = ekadesham 33% margin. Ningalude sheet-il ethaanu ezhuthunnathu?")

duo("pzt010", "discount_trap", "B", "pharmacy", "സ്റ്റാഫ് ഇഷ്ടം പോലെ\nഡിസ്കൗണ്ട് കൊടുക്കുന്നു", [
 ("A","wide","പ്രവീണേ, കൗണ്ടറിലെ പയ്യൻ പരിചയക്കാർക്കെല്ലാം കുറച്ച് കൊടുക്കുന്നു. ചിലത് ചെലവിന് താഴെ."),
 ("V","V","സിനീ, ഓരോ സാധനത്തിനും ഒരു താഴത്തെ നിരക്ക് എഴുതി കൊടുക്ക്: ചെലവും ചെറിയ മാർജിനും."),
 ("A","A","അതിന് താഴെ പോകണമെങ്കിൽ എന്നോട് ചോദിക്കണം. അത് മതി."),
 ("V","wide","ഡിസ്കൗണ്ടിനും ഒരു തറ വേണം.")],
 "ഡിസ്കൗണ്ടിനും\nഒരു തറ വേണം", topics.CTA_PRICING, theme="tip",
 cap_ml="സ്റ്റാഫ് ഡിസ്കൗണ്ട് കൊടുക്കുന്ന കടകളിൽ ഓരോ സാധനത്തിനും ഒരു 'തറ നിരക്ക്' എഴുതി വെക്കൂ: ചെലവും ഏറ്റവും കുറഞ്ഞ മാർജിനും ചേർന്നത്. അതിന് താഴെ പോകണമെങ്കിൽ ഉടമയോട് ചോദിക്കണം. ഡിസ്കൗണ്ട് എപ്പോഴും ചെലവിന് മുകളിൽ. കട നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="If your staff give discounts, write a floor rate for every item: cost plus your minimum margin. Going below it needs the owner's okay. Discounts always stay above cost. Send this to someone who runs a shop.",
 cap_mg="Staff discount kodukkunna kadakalil oro saadhanathinum oru 'thara nirakku' ezhuthi vekkoo: chelavum ettavum kuranja margin-um chernnathu. Athinu thaazhe pokanamenkil udamayodu chodikkanam. Discount eppozhum chelavinu mukalil. Kada nadathunna oraalkku ayakkoo.")

duo("pzt011", "service_pricing", "A", "akshaya", "ജിഎസ്ടി ഉൾപ്പെടെ 118.\nശരിക്കുള്ള നിരക്ക്?", [
 ("A","wide","രമേശേ, ജിഎസ്ടി ഉൾപ്പെടെ 118 എന്ന് പറഞ്ഞു. എന്റെ കയ്യിൽ എത്ര നിൽക്കും?"),
 ("V","V","സുധേ, 18% ജിഎസ്ടി ആണെങ്കിൽ 118-ൽ 100 നിന്റേത്. ബാക്കി 18 നികുതിയാണ്."),
 ("A","A","അപ്പോൾ മാർജിൻ 100-ൽ നിന്നാണ് കണക്കാക്കേണ്ടത്, 118-ൽ നിന്നല്ല."),
 ("V","wide","നികുതി നിന്റെ ലാഭമല്ല.")],
 "ജിഎസ്ടി ഉൾപ്പെടെയെങ്കിൽ\nആദ്യം പിറകോട്ട്", topics.CTA_PRICING, theme="tip",
 cap_ml="ജിഎസ്ടി (ചരക്ക് സേവന നികുതി) ഉൾപ്പെടെയുള്ള നിരക്കിൽ നിന്ന് നിങ്ങളുടെ ഭാഗം കാണാൻ: നിരക്ക് ÷ (1 + ജിഎസ്ടി നിരക്ക്). 18% ആണെങ്കിൽ 118 ÷ 1.18 = 100; ബാക്കി 18 നികുതി. മാർജിൻ ആ 100-ൽ നിന്ന് കണക്കാക്കൂ. നിങ്ങൾ നിരക്ക് പറയുന്നത് ജിഎസ്ടി ഉൾപ്പെടെയാണോ?",
 cap_en="To find your share of a GST-inclusive rate (GST = goods and services tax): rate ÷ (1 + GST rate). At 18%, 118 ÷ 1.18 = 100, and the other 18 is tax. Work out your margin on that 100. Do you quote rates including GST?",
 cap_mg="GST (charakku sevana nikuthi) ulppedeyulla nirakkil ninnu ningalude bhaagam kaanaan: nirakku ÷ (1 + GST nirakku). 18% aanenkil 118 ÷ 1.18 = 100; baakki 18 nikuthi. Margin aa 100-il ninnu kanakkaakkoo. Ningal nirakku parayunnathu GST ulppedeyaano?")

duo("pzt012", "price_raise", "B", "veranda", "അവസാനം നിരക്ക് കൂട്ടിയത്\nഎന്ന്? ഓർമ്മയില്ല", [
 ("A","wide","ബാലേട്ടാ, അവസാനം നിരക്ക് കൂട്ടിയത് എന്നാണെന്ന് ഒരു കസ്റ്റമർ ചോദിച്ചു. ഓർമ്മയില്ല."),
 ("V","V","ശാന്തേ, ഒരു ബുക്ക് വെക്ക്: തീയതി, സാധനം, പഴയ നിരക്ക്, പുതിയത്, കാരണം."),
 ("A","A","കസ്റ്റമറെ അറിയിച്ച തീയതിയും അതിൽ എഴുതാം."),
 ("V","wide","കാരണം എഴുതിയാൽ പറയാനും എളുപ്പം.")],
 "തീയതി, കാരണം,\nഒരു ബുക്കിൽ", topics.CTA_PRICING, theme="tip",
 cap_ml="നിരക്ക് മാറ്റുമ്പോഴെല്ലാം ഒരു ബുക്കിലോ ഷീറ്റിലോ എഴുതൂ: തീയതി, സാധനം, പഴയ നിരക്ക്, പുതിയ നിരക്ക്, കാരണം (ചെലവ് കൂടിയത്), കസ്റ്റമറെ അറിയിച്ച തീയതി. നിരക്ക് കൂട്ടുന്നത് മുൻകൂട്ടി അറിയിപ്പോടെയും കാരണത്തോടെയും. നിങ്ങൾ അവസാനം നിരക്ക് മാറ്റിയത് എന്ന്?",
 cap_en="Every time you change a rate, note it in a book or sheet: date, item, old rate, new rate, reason (which cost went up), and the date you told customers. Raise rates with notice and a reason. When did you last change yours?",
 cap_mg="Nirakku maattumbozhellaam oru book-ilo sheet-ilo ezhuthoo: theeyathi, saadhanam, pazhaya nirakku, puthiya nirakku, kaaranam (chelavu koodiyathu), customer-e ariyicha theeyathi. Nirakku koottunnathu munkootti ariyippodeyum kaaranathodeyum. Ningal avasaanam nirakku maattiyathu ennu?")
