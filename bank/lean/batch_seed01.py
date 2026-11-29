# lean seed (29 Nov evening): toon series ep 1-4 + 3 3D reels. Facts only from topics.FACTS_LEAN. No prices, no promised success, no statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("lnx01", "app_first_trap", "B", {"A": "മീര", "B": "അമ്മൂമ്മ", "C": "അനു"}, "ആറ് മാസം\nആപ്പ് ഉണ്ടാക്കി.\nആരും വന്നില്ല", [
 ("A", "അമ്മൂമ്മേ, ട്യൂഷൻ ബുക്ക് ചെയ്യാൻ ആപ്പ് ഉണ്ടാക്കി. ഒരു രക്ഷിതാവും ഉപയോഗിക്കുന്നില്ല."),
 ("C", "ആദ്യം ആരോടെങ്കിലും ചോദിച്ചോ?"),
 ("B", "ആപ്പിന് മുമ്പ് ചെറിയ ടെസ്റ്റ്: ഒരു വാട്സ്ആപ്പ് ഗ്രൂപ്പ്, ബുക്കിംഗ് കൈകൊണ്ട്. ആളുകൾ വന്നാൽ മാത്രം ആപ്പ്.")],
 dict(title="ആദ്യം ടെസ്റ്റ്", rows=[("ആപ്പിന് മുമ്പ്", "കൈകൊണ്ട് ചെയ്യുക"), ("നോക്കേണ്ടത്", "ആളുകൾ വരുന്നോ"), ("പിന്നെ", "ആപ്പ്")], total=("ആദ്യം ആപ്പ്", "വലിയ റിസ്ക്")),
 ["ആപ്പിന് മുമ്പ് ആ സർവീസ് കൈകൊണ്ട് ചെയ്തുനോക്കുക.", "ആളുകൾ ആവർത്തിച്ച് വരുന്നോ എന്ന് നോക്കുക."],
 "ആപ്പല്ല,\nആദ്യം തെളിവ്", topics.CTA_LEAN, mentor="B", series="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ", ep=1, next="ആളുകൾ പറഞ്ഞത് സത്യമോ?", scene="office", theme="faq")

toon("lnx02", "interview_mistake", "B", {"A": "മീര", "B": "അമ്മൂമ്മ"}, "എല്ലാവരും\n'നല്ല ഐഡിയ'\nഎന്ന് പറഞ്ഞു", [
 ("A", "അമ്മൂമ്മേ, ഇരുപത് പേരോട് ചോദിച്ചു. എല്ലാവരും വാങ്ങും എന്ന് പറഞ്ഞു!"),
 ("B", "'വാങ്ങുമോ' എന്ന് ചോദിച്ചാൽ എല്ലാവരും 'ഉവ്വ്' പറയും. 'കഴിഞ്ഞ തവണ എന്ത് ചെയ്തു, എത്ര കൊടുത്തു' എന്ന് ചോദിക്ക്.")],
 dict(title="നല്ല ചോദ്യം", rows=[("ചോദിക്കരുത്", "വാങ്ങുമോ?"), ("ചോദിക്കുക", "കഴിഞ്ഞ തവണ എന്ത് ചെയ്തു?"), ("ചോദിക്കുക", "എത്ര കൊടുത്തു?")], total=("അഭിനന്ദനം", "തെളിവല്ല")),
 ["കഴിഞ്ഞ കാര്യങ്ങളെക്കുറിച്ച് ചോദിക്കുക.", "പണം കൊടുത്തതാണ് ശരിയായ തെളിവ്."],
 "അഭിനന്ദനമല്ല,\nപെരുമാറ്റം", topics.CTA_LEAN, mentor="B", series="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ", ep=2, next="പ്രീ-ഓർഡർ ടെസ്റ്റ്", scene="busstop", theme="faq")

toon("lnx03", "preorder_test", "B", {"A": "മീര", "B": "അമ്മൂമ്മ", "C": "ദിവ്യ"}, "എത്ര ഓർഡർ\nവന്നാൽ\nജയിച്ചു?", [
 ("C", "മീരേ, പ്രീ-ഓർഡർ പേജ് ഇട്ടല്ലോ. എത്ര വന്നാൽ തുടരും?"),
 ("A", "അത്... നോക്കിയിട്ട് തീരുമാനിക്കാം."),
 ("B", "അങ്ങനെയല്ല. ടെസ്റ്റിന് മുമ്പേ പാസ് മാർക്ക് എഴുതി വെക്കണം. അല്ലെങ്കിൽ ഏത് ഫലവും നല്ലതായി തോന്നും.")],
 dict(title="പ്രീ-ഓർഡർ ടെസ്റ്റ്", rows=[("മുമ്പേ", "പാസ് മാർക്ക് എഴുതുക"), ("അളക്കുന്നത്", "പണം നൽകിയ ഓർഡർ"), ("വേണ്ടത്", "റീഫണ്ട് നിബന്ധന")], total=("പിന്നെ", "ഫലം നോക്കി തീരുമാനം")),
 ["ടെസ്റ്റിന് മുമ്പ് പാസ് മാർക്ക് എഴുതി വെക്കുക.", "പ്രീ-ഓർഡറിന് വ്യക്തമായ റീഫണ്ടും സത്യസന്ധമായ ഡെലിവറി തീയതിയും പറയുക."],
 "പാസ് മാർക്ക്\nആദ്യം", topics.CTA_LEAN, mentor="B", series="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ", ep=3, next="തുടരണോ മാറ്റണോ?", scene="office", theme="faq")

toon("lnx04", "pivot_point", "B", {"A": "മീര", "B": "അമ്മൂമ്മ"}, "ടെസ്റ്റ് പാസായില്ല.\nഎല്ലാം\nനിർത്തണോ?", [
 ("A", "അമ്മൂമ്മേ, രക്ഷിതാക്കൾ പണം കൊടുത്തില്ല. പക്ഷേ ടീച്ചർമാർ ഇത് ചോദിക്കുന്നു. എല്ലാം നിർത്തണോ?"),
 ("B", "നിർത്തണ്ട. പഠിച്ചത് വെച്ച് ഒരു കാര്യം മാറ്റുക: കസ്റ്റമർ ടീച്ചർമാർ ആകട്ടെ. അതാണ് പിവറ്റ്. വീണ്ടും ചെറിയ ടെസ്റ്റ്.")],
 dict(title="ടെസ്റ്റിന് ശേഷം", rows=[("പാസ് മാർക്ക് കിട്ടി", "തുടരുക"), ("കുറച്ച് കിട്ടി", "ഒന്ന് മാറ്റുക"), ("ഒട്ടും ഇല്ല", "പിവറ്റ്")], total=("പിവറ്റ്", "പൂജ്യത്തിൽ നിന്നല്ല")),
 ["ആര് പണം കൊടുത്തു, ആര് കൊടുത്തില്ല എന്ന് നോക്കുക.", "ഒരു സമയം ഒരു കാര്യം മാത്രം മാറ്റുക."],
 "പിവറ്റ് എന്നാൽ\nപഠിച്ച് മാറൽ", topics.CTA_PIVOT, mentor="B", series="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ", ep=4, next="അടുത്ത സീസൺ", scene="office", theme="faq")

duo('lnd001', 'mvp_builder', 'A', 'office', 'MVP എന്നാൽ\nചെറിയ ആപ്പ്\nഅല്ല', [('A', 'wide', 'രാഹുലേ, MVP-ക്ക് പകുതി ഫീച്ചറുള്ള ആപ്പ് ഉണ്ടാക്കാൻ പോകുന്നു.'), ('V', 'V', 'നേഹ, നിനക്ക് ഏറ്റവും സംശയമുള്ള കാര്യം എന്താ?'), ('A', 'A', 'ആളുകൾ പണം തരുമോ എന്ന്.'), ('V', 'V', 'എങ്കിൽ ആപ്പ് വേണ്ട. ഒരു പേജിൽ പ്രീ-ഓർഡർ എടുത്ത് നോക്ക്. അതാണ് നിന്റെ MVP.'), ('A', 'wide', 'സംശയം ടെസ്റ്റ് ചെയ്യുന്ന ഏറ്റവും ചെറിയ കാര്യം.'), ('V', 'wide', 'അതാണ് MVP.')],
 'ഏറ്റവും ചെറിയ\nടെസ്റ്റ്', topics.CTA_LEAN, theme='faq',
 cap_ml='MVP (മിനിമം വയബിൾ പ്രോഡക്റ്റ്) എന്നാൽ പകുതി ഫീച്ചറുള്ള ആപ്പ് അല്ല. നിങ്ങളുടെ ഏറ്റവും വലിയ സംശയം ടെസ്റ്റ് ചെയ്യുന്ന ഏറ്റവും ചെറിയ കാര്യമാണ്: ഒരു പ്രീ-ഓർഡർ പേജ്, കൈകൊണ്ട് ചെയ്യുന്ന സർവീസ്, കുറച്ച് പേരുമായി ഒരു പൈലറ്റ്. നിങ്ങളുടെ ഏറ്റവും വലിയ സംശയം എന്താണ്?',
 cap_en="An MVP (minimum viable product) is not a half-built app. It's the smallest thing that tests your biggest doubt: a pre-order page, a service done by hand, or a pilot with a few customers. What's your biggest doubt right now?",
 cap_mg='MVP (minimum viable product) ennaal pakuthi feature-ulla app alla. Ningalude ettavum valiya samshayam test cheyyunna ettavum cheriya kaaryamaanu: oru pre-order page, kaikondu cheyyunna service, kurachu perumaayi oru pilot. Ningalude ettavum valiya samshayam enthaanu?')

duo('lnd002', 'interview_mistake', 'B', 'metro', 'അമ്മയും\nകൂട്ടുകാരും\nഐഡിയ ഇഷ്ടപ്പെട്ടു', [('A', 'wide', 'കിരണേ, വീട്ടിലും കൂട്ടുകാർക്കിടയിലും എല്ലാവർക്കും എന്റെ ഐഡിയ ഇഷ്ടമായി.'), ('V', 'V', 'അഞ്ജലീ, അവരിൽ ആരെങ്കിലും പണം തന്നോ?'), ('A', 'A', 'ഇല്ല, പക്ഷേ നല്ല ഐഡിയ എന്ന് പറഞ്ഞു.'), ('V', 'V', 'അടുപ്പമുള്ളവർ മനസ്സ് വേദനിപ്പിക്കില്ല. അറിയാത്ത കസ്റ്റമർമാരോട് കഴിഞ്ഞ തവണ എന്ത് ചെയ്തു, എത്ര കൊടുത്തു എന്ന് ചോദിക്ക്.'), ('A', 'wide', 'ഇഷ്ടമല്ല, പണമാണ് തെളിവ്.'), ('V', 'wide', 'അതെ.')],
 'ഇഷ്ടമല്ല,\nപണമാണ് തെളിവ്', topics.CTA_LEAN, theme='faq',
 cap_ml='കുടുംബവും കൂട്ടുകാരും ഐഡിയ ഇഷ്ടപ്പെട്ടു എന്നത് തെളിവല്ല. അറിയാത്ത കസ്റ്റമർമാരോട് അവർ കഴിഞ്ഞ തവണ എന്ത് ചെയ്തു, എത്ര കൊടുത്തു എന്ന് ചോദിക്കൂ. പണം, പ്രീ-ഓർഡർ, വീണ്ടും വരുന്നത്: ഇതാണ് ശരിയായ സിഗ്നൽ. നിങ്ങൾക്ക് ആരെങ്കിലും പണം തന്നോ?',
 cap_en="Family and friends liking your idea is not evidence. Ask customers you don't know what they did last time and what they paid. Payments, pre-orders and repeat use are the real signals. Has anyone paid you yet?",
 cap_mg='Kudumbavum koottukaarum idea ishtappettu ennathu thelivalla. Ariyaatha customers-inodu avar kazhinja thavana enthu cheythu, ethra koduthu ennu chodikku. Panam, pre-order, veendum varunnathu: ithaanu shariyaaya signal. Ningalkku aarenkilum panam thanno?')

duo('lnd003', 'pivot_point', 'A', 'office', 'ഒരേ സമയം\nനാല് കാര്യം\nമാറ്റി', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ, ചാനൽ, പ്രോഡക്റ്റ്, പരസ്യം എല്ലാം ഒരുമിച്ച് മാറ്റി. ഇപ്പോൾ ഓർഡർ കൂടി!'), ('V', 'V', 'നേഹ, എന്ത് കാരണം കൊണ്ടാണ് കൂടിയത്?'), ('A', 'A', 'അത്... അറിയില്ല.'), ('V', 'V', 'ഒരു സമയം ഒരു കാര്യം മാറ്റിയാലേ എന്ത് ഫലിച്ചു എന്ന് അറിയൂ. അല്ലെങ്കിൽ അടുത്ത തവണ ആവർത്തിക്കാൻ പറ്റില്ല.'), ('A', 'wide', 'ഒരു മാറ്റം, ഒരു ടെസ്റ്റ്.'), ('V', 'wide', 'എന്നിട്ട് പഠിക്കുക.')],
 'ഒരു മാറ്റം,\nഒരു ടെസ്റ്റ്', topics.CTA_PIVOT, theme='faq',
 cap_ml='എല്ലാം ഒരുമിച്ച് മാറ്റിയാൽ ഫലം കിട്ടിയാലും എന്ത് കാരണം കൊണ്ടാണ് എന്ന് അറിയില്ല. ഒരു സമയം ഒരു കാര്യം മാറ്റുക: കസ്റ്റമർ, പ്രശ്നം, അല്ലെങ്കിൽ ചാനൽ. എന്നിട്ട് ടെസ്റ്റ് ചെയ്യുക. നിങ്ങൾ അടുത്തതായി മാറ്റുന്നത് എന്താണ്?',
 cap_en="Change everything at once and, even if it works, you won't know why. Change one thing at a time (the customer, the problem or the channel), then test again. What will you change next?",
 cap_mg='Ellaam orumichu maattiyaal phalam kittiyaalum enthu kaaranam kondaanu ennu ariyilla. Oru samayam oru kaaryam maattuka: customer, prashnam, allenkil channel. Ennittu test cheyyuka. Ningal aduthathaayi maattunnathu enthaanu?')
