# fp tips 05 (3 Dec, tips helper): theme="tip", 3D scenes. Facts only from topics.FACTS_FP (revenue drivers: customers, rate, growth;
# numbers tied to traction; inflated numbers lose trust). New angles: customers who stop are subtracted; a rate change is its own driver. Never a fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("fpt014", "early_revenue", "A", "metro", "മാസം 50 പുതിയ\nസബ്സ്ക്രൈബർ.\nനിർത്തിയവരെ ആരും കുറച്ചില്ല", [
 ("A","wide","വരുണേ, യോഗ ക്ലാസ് ആപ്പിന്റെ പ്രൊജക്ഷനിൽ മാസം 50 പുതിയ ആളുകളെ ചേർത്തു. ഒരു വർഷം കൊണ്ട് 600!"),
 ("V","V","ശരണ്യേ, കഴിഞ്ഞ മാസം ചേർന്നവരിൽ എത്ര പേർ ഈ മാസം പുതുക്കി?"),
 ("A","A","ഹ്മ്, കുറച്ചുപേർ നിർത്തി."),
 ("V","wide","അവരെ കുറയ്ക്കാതെ 600 എഴുതിയാൽ ആ നമ്പർ ഊതിവീർപ്പിച്ചതാകും. ഓരോ മാസവും: ചേർന്നവർ, നിർത്തിയവർ, ബാക്കി. ഇപ്പോഴത്തെ കണക്കിൽ നിന്ന്."),
 ("A","A","അപ്പോ 600 അല്ല, ശരിക്കുള്ള ഒരു നമ്പർ."),
 ("V","wide","വരുന്നവരെ എണ്ണിയാൽ പോരാ, പോകുന്നവരെയും എണ്ണണം.")],
 "വരുന്നവരെ മാത്രമല്ല,\nപോകുന്നവരെയും\nഎണ്ണണം", topics.CTA_PROJECTION, theme="tip", names=("ശരണ്യ", "വരുൺ"),
 cap_ml="സബ്സ്ക്രിപ്ഷൻ ബിസിനസിന്റെ പ്രൊജക്ഷനിൽ (വരും വർഷങ്ങളുടെ കണക്ക്) പുതിയ കസ്റ്റമർമാരെ മാത്രം കൂട്ടിയാൽ നമ്പർ ഊതിവീർക്കും. ഓരോ മാസവും ചേർന്നവർ, നിർത്തിയവർ, ബാക്കി എത്ര എന്ന് ഇപ്പോഴത്തെ കണക്കിൽ നിന്ന് എഴുതുക. നിങ്ങളുടെ കസ്റ്റമർമാരിൽ എത്ര പേർ അടുത്ത മാസവും തുടരുന്നു?",
 cap_en="Adding only new customers to a subscription business's projections inflates the numbers. Each month, write who joined, who stopped and how many remain, starting from your real figures today. How many of your customers stay the next month?",
 cap_mg="Subscription business-inte projection-il (varum varshangalude kanakku) puthiya customer-mare maathram koottiyaal number oothiveerkkum. Oro maasavum chernnavar, nirthiyavar, baakki ethra ennu ippozhathe kanakkil ninnu ezhuthuka. Ningalude customer-maaril ethra per adutha maasavum thudarunnu?")

duo("fpt015", "investor_pitch", "B", "classroom", "ഏഴാം മാസം\nവരുമാനം 30% ചാടി.\n\"എങ്ങനെ?\" ഉത്തരമില്ല", [
 ("V","wide","ദേവികേ, നമ്മുടെ ട്യൂഷൻ സെന്ററിന്റെ ഷീറ്റിൽ ഏഴാം മാസം വരുമാനം പെട്ടെന്ന് 30% കൂടുന്നു. അതെന്താ?"),
 ("A","A","സനലേ, ജൂണിൽ മാസ നിരക്ക് കൂട്ടാൻ ആലോചനയുണ്ട്. ഞാൻ അത് നേരെ വരുമാനത്തിൽ ചേർത്തു."),
 ("V","V","കുട്ടികൾ കൂടിയതാണോ നിരക്ക് കൂടിയതാണോ എന്ന് ഷീറ്റ് നോക്കിയാൽ ആർക്കും മനസ്സിലാകില്ല."),
 ("A","wide","ശരിയാ. കുട്ടികളുടെ എണ്ണം ഒരു വരി, നിരക്ക് ഒരു വരി, മാറുന്ന മാസവും കാരണവും ഒരു കുറിപ്പ്. രണ്ടും ഗുണിച്ചാൽ വരുമാനം."),
 ("V","V","അപ്പോ നിരക്ക് കൂട്ടിയ ശേഷം കുട്ടികളുടെ എണ്ണം മാറിയാലും ഷീറ്റിൽ കാണാം."),
 ("A","wide","ചാട്ടം കാണിച്ചാൽ പോരാ, ചാടിയ കാരണം കാണിക്കണം.")],
 "ചാട്ടം കാണിച്ചാൽ പോരാ,\nചാടിയ കാരണം\nകാണിക്കണം", topics.CTA_FORECAST, theme="tip", names=("ദേവിക", "സനൽ"),
 cap_ml="പ്രൊജക്ഷനിൽ ഒരു മാസം വരുമാനം പെട്ടെന്ന് കൂടുന്നുണ്ടോ? കസ്റ്റമർമാരുടെ എണ്ണവും നിരക്കും വെവ്വേറെ വരികളായി എഴുതുക, നിരക്ക് മാറുന്ന മാസവും കാരണവും ഒരു കുറിപ്പായി. രണ്ടും ഗുണിച്ചാൽ വരുമാനം. നിങ്ങളുടെ ഷീറ്റിലെ ഏറ്റവും വലിയ ചാട്ടം ഏത് മാസം?",
 cap_en="Does revenue suddenly jump in one month of your projections? Write the number of customers and your rate as separate lines, with a note on the month the rate changes and why. Revenue is the two multiplied. Which month has the biggest jump in your sheet?",
 cap_mg="Projection-il oru maasam varumaanam pettennu koodunnundo? Customer-marude ennavum nirakkum vevvere varikalaayi ezhuthuka, nirakku maarunna maasavum kaaranavum oru kurippaayi. Randum gunichaal varumaanam. Ningalude sheet-ile ettavum valiya chaattam ethu maasam?")
