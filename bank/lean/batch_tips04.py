# lean tips 04 (4 Dec, 08:17 refill), theme="tip", SHORT format. CURRICULUM lean angles 1 (riskiest assumption first: pay /
# reach / deliver) and 9 (one change per test). Facts only from topics.FACTS_LEAN. No statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("lnt011", "mvp_builder", "A", "salon", "മൂന്ന് സംശയം.\nഏത് ആദ്യം\nടെസ്റ്റ് ചെയ്യും?", [
 ("A", "wide", "വിനീതേ, വീട്ടിൽ ചെന്ന് ബ്രൈഡൽ മേക്കപ്പ്. ആളുകൾ പണം തരുമോ, കണ്ടെത്തുമോ, എത്താനാകുമോ?"),
 ("V", "V", "സോണിയേ, മൂന്നും എഴുത്. ഏറ്റവും പേടിയുള്ളത് ഏതാ? അതാണ് ആദ്യ ടെസ്റ്റ്."),
 ("A", "A", "പണം തരുമോ എന്നത്. ഒരു ചെറിയ അഡ്വാൻസ് ബുക്കിംഗ് വെച്ച് നോക്കാം."),
 ("V", "wide", "ഏറ്റവും പേടിയുള്ള സംശയം ആദ്യം.")],
 "ഏറ്റവും പേടിയുള്ള\nസംശയം ആദ്യം", topics.CTA_LEAN, theme="tip",
 cap_ml="ടിപ്പ്: പുതിയ സംരംഭത്തിന്റെ മൂന്ന് വലിയ സംശയങ്ങൾ എഴുതൂ: ആളുകൾ പണം തരുമോ? അവരിലേക്ക് എത്താനാകുമോ? നമുക്ക് ചെയ്തു കൊടുക്കാനാകുമോ? ഏറ്റവും പേടിയുള്ളത് (റിസ്കിയസ്റ്റ് അസംപ്ഷൻ) ആദ്യം ചെറിയ ചെലവിൽ ടെസ്റ്റ് ചെയ്യുക, ബാക്കി പിന്നെ. നിങ്ങളുടെ ഏറ്റവും വലിയ സംശയം ഏത്?",
 cap_en="Tip: write the three big doubts about a new venture: will people pay? can we reach them? can we deliver? Test the scariest one (the riskiest assumption) first and cheaply, the rest later. What is your biggest doubt?",
 cap_mg="Tip: puthiya samrambhathinte moonnu valiya samshayangal ezhuthoo: aalukal panam tharumo? avarilekku etthaanaakumo? namukku cheythu kodukkaanaakumo? Ettavum pediyullathu (riskiest assumption) aadyam cheriya chelavil test cheyyuka, baakki pinne. Ningalude ettavum valiya samshayam ethu?")

duo("lnt012", "pivot_point", "B", "akshaya", "ടെസ്റ്റ് പാളി.\nനാല് കാര്യം\nമാറ്റിയിരുന്നു", [
 ("A", "wide", "രമേശേട്ടാ, രണ്ടാമത്തെ ടെസ്റ്റിൽ നിരക്കും പരസ്യവും സമയവും സ്ഥലവും മാറ്റി. എന്നിട്ടും പാളി."),
 ("V", "V", "സുധേ, നാലും മാറ്റിയാൽ ഏതാണ് പ്രശ്നം എന്ന് എങ്ങനെ അറിയും?"),
 ("A", "A", "ശരിയാ. അടുത്തതിൽ ഒന്ന് മാത്രം മാറ്റാം, ബാക്കി അതേപടി."),
 ("V", "wide", "ഒരു ടെസ്റ്റ്, ഒരു മാറ്റം, ഒരു പാഠം.")],
 "ഒരു ടെസ്റ്റ്,\nഒരു മാറ്റം", topics.CTA_PIVOT, theme="tip",
 cap_ml="ടിപ്പ്: ടെസ്റ്റ് പാസ് മാർക്കിൽ എത്തിയില്ലെങ്കിൽ ഒരു കാര്യം മാത്രം മാറ്റി വീണ്ടും നോക്കൂ: നിരക്കോ ചാനലോ സന്ദേശമോ സമയമോ, ഒന്ന്. ഒരുമിച്ച് എല്ലാം മാറ്റിയാൽ എന്താണ് ഫലം ഉണ്ടാക്കിയതെന്ന് അറിയില്ല. നിങ്ങളുടെ അടുത്ത ടെസ്റ്റിൽ എന്ത് മാറ്റും?",
 cap_en="Tip: if a test misses its pass mark, change only one thing and try again: the rate, the channel, the message or the timing, just one. Change everything at once and you never learn what made the difference. What will you change in your next test?",
 cap_mg="Tip: test pass mark-il etthiyillenkil oru kaaryam maathram maatti veendum nokkoo: nirakko channel-o sandeshamo samayamo, onnu. Orumichu ellaam maattiyaal enthaanu phalam undaakkiyathennu ariyilla. Ningalude adutha test-il enthu maattum?")
