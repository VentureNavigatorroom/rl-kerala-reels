# lean toon series ep 10 (4 Dec, 08:17 refill), SHORT format. Pivot by changing the customer, same product: keep what the
# school pilot taught, write a new pass mark before the next test. Facts only from topics.FACTS_LEAN; no statistics.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("lnx10", "pivot_point", "B", {"A": "മീര", "B": "അമ്മൂമ്മ"}, "സ്കൂളുകൾ പതുക്കെ.\nട്യൂഷൻ സെന്ററുകൾ\nവാങ്ങുമോ?", [
 ("A", "അമ്മൂമ്മേ, സ്കൂളുകൾ തീരുമാനിക്കാൻ മാസങ്ങൾ എടുക്കുന്നു. ട്യൂഷൻ സെന്ററുകളോട് ചോദിച്ചാലോ?"),
 ("B", "ഉൽപ്പന്നം അതേ, കസ്റ്റമർ മാറ്റം. അതും പിവറ്റാണ്. സ്കൂളിൽ പഠിച്ചത് കളയണ്ട."),
 ("A", "അപ്പോൾ ആദ്യം പുതിയ പാസ് മാർക്ക്: അഞ്ചിൽ രണ്ട് സെന്റർ ഒരു മാസത്തേക്ക് പണം തരണം."),
 ("B", "അതേ. എഴുതിയിട്ട് തുടങ്ങ്. പിന്നെ എണ്ണം നോക്കി മാത്രം തീരുമാനം.")],
 {"title": "കസ്റ്റമർ മാറ്റുമ്പോൾ", "rows": [("ഉൽപ്പന്നം", "അതേ"), ("പഠിച്ചത്", "കൂടെ കൊണ്ടുപോകുക"), ("പാസ് മാർക്ക്", "പുതിയത്, ആദ്യം")], "total": ("തെളിവ്", "പണം മാത്രം")},
 ["പിവറ്റ് പൂജ്യത്തിൽ നിന്നല്ല.", "പുതിയ ടെസ്റ്റിന് പുതിയ പാസ് മാർക്ക്."], "പിവറ്റ് പൂജ്യത്തിൽ\nനിന്നല്ല", topics.CTA_PIVOT,
 mentor="B", series="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ", ep=10, next="ആദ്യ സെന്റർ വീണ്ടും വാങ്ങുമോ?", scene="home", theme="new",
 cap_ml="മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ, എപ്പിസോഡ് 10: ഉൽപ്പന്നം അതേ വെച്ച് കസ്റ്റമറെ മാറ്റുന്നതും പിവറ്റാണ് (പഠിച്ചത് കൈവിടാതെ കസ്റ്റമറോ പ്രശ്നമോ ചാനലോ മാറ്റൽ). പുതിയ ടെസ്റ്റിന് മുമ്പ് പുതിയ പാസ് മാർക്ക് എഴുതുക; പണം തന്നവരെ മാത്രം എണ്ണുക. ഒരു പിവറ്റ് ആലോചിക്കുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Meera's Small Tests, episode 10: keeping the product and changing the customer is also a pivot (changing the customer, problem or channel while keeping what you learned). Write a new pass mark before the new test, and count only those who paid. Send this to someone thinking about a pivot.",
 cap_mg="Meerayude cheriya testukal, episode 10: ulpannam athe vechu customer-e maattunnathum pivot aanu (padichathu kaividaathe customer-o prashnamo channel-o maattal). Puthiya test-inu mumbu puthiya pass mark ezhuthuka; panam thannavare maathram ennuka. Oru pivot aalochikkunna oraalkku ayakkoo.")
