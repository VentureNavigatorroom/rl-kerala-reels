# lean toon series ep 9 (4 Dec, 04:17 refill), SHORT format (4 dialogue lines). After the school pilot: judge it by the pass mark set
# before the test, count only paid orders, then continue / change one thing / pivot. Facts only from topics.FACTS_LEAN; no statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("lnx09", "pivot_point", "B", {"A": "മീര", "B": "അമ്മൂമ്മ"}, "പൈലറ്റ് കഴിഞ്ഞു.\nഒരു സ്കൂൾ മാത്രം\nപണം തന്നു", [
 ("A", "അമ്മൂമ്മേ, മൂന്ന് സ്കൂൾ പൈലറ്റ് ചെയ്തു. ഒന്ന് പണം തന്നു. രണ്ടെണ്ണം അടുത്ത വർഷം എന്ന്."),
 ("B", "പൈലറ്റിന് മുമ്പ് എഴുതിയ പാസ് മാർക്ക് എന്തായിരുന്നു?"),
 ("A", "മൂന്നിൽ രണ്ട് പണം തരണം. 'അടുത്ത വർഷം' പണമല്ലല്ലോ."),
 ("B", "അപ്പോൾ ഒരു കാര്യം മാറ്റി വീണ്ടും: സ്കൂളിന്റെ ബജറ്റ് സമയത്ത് തന്നെ അടുത്ത പൈലറ്റ്.")],
 {"title": "പൈലറ്റിന് ശേഷം", "rows": [("പാസ് മാർക്ക്", "മൂന്നിൽ രണ്ട്"), ("കിട്ടിയത്", "ഒന്ന്"), ("അടുത്ത ടെസ്റ്റ്", "ഒരു മാറ്റം മാത്രം")], "total": ("എണ്ണുന്നത്", "പണം മാത്രം")},
 ["വാക്കല്ല, പണമാണ് തെളിവ്.", "ഒരു സമയം ഒരു മാറ്റം."], "'അടുത്ത വർഷം'\nഒരു ഓർഡറല്ല", topics.CTA_PIVOT,
 mentor="B", series="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ", ep=9, next="പുതിയ കസ്റ്റമർ, അതേ ഉൽപ്പന്നം", scene="home", theme="faq",
 cap_ml="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ, എപ്പിസോഡ് 9: പൈലറ്റ് (കുറച്ച് കസ്റ്റമർമാരുമായി ചെറിയ ട്രയൽ) കഴിഞ്ഞാൽ ടെസ്റ്റിന് മുമ്പ് എഴുതിയ പാസ് മാർക്കുമായി ഒത്തുനോക്കൂ; പണം തന്നതും പ്രീ-ഓർഡറും മാത്രം എണ്ണൂ, 'അടുത്ത വർഷം' എണ്ണരുത്. പിന്നെ തുടരുക, ഒരു കാര്യം മാറ്റുക, അല്ലെങ്കിൽ പിവറ്റ്. നിങ്ങളുടെ അവസാന ടെസ്റ്റിന്റെ പാസ് മാർക്ക് എന്തായിരുന്നു?",
 cap_en="Meera's Small Tests, episode 9: after a pilot (a small trial with a few customers), compare the result with the pass mark you wrote before the test; count only payments and pre-orders, not 'next year'. Then continue, change one thing, or pivot. What was the pass mark of your last test?",
 cap_mg="Meerayude cheriya test-ukal, episode 9: pilot (kurachu customer-maarumaayi cheriya trial) kazhinjaal test-inu mumbu ezhuthiya pass mark-umaayi othunokkoo; panam thannathum pre-order-um maathram ennoo, 'adutha varsham' ennaruthu. Pinne thudaruka, oru kaaryam maattuka, allenkil pivot. Ningalude avasaana test-inte pass mark enthaayirunnu?")
