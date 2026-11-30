# Toon batch 04 for ud (1 Dec, 04:17 run), episodes 8-9 of "ബിനുവിന്റെ വർക്ക്ഷോപ്പ്" (season 2). Facts only from topics.FACTS_UD.
# Never a fee, never promise a loan, subsidy, tender win or recovery.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("yx08", "manufacturer", "B", {"A": "ബിനു", "B": "അപ്പൂപ്പൻ", "C": "സുരേഷ്"}, "ഉദ്യം എടുത്തത്\n4 വർഷം മുമ്പ്.\nഅതിന് ശേഷം തുറന്നിട്ടില്ല", [
 ("C", "ബിനൂ, ഉദ്യം ഒരിക്കൽ എടുത്താൽ മതി. പുതുക്കേണ്ട. ഇപ്പോ ജിഎസ്ടി കിട്ടിയതൊന്നും അതിൽ ചേർക്കേണ്ട."),
 ("A", "അപ്പൂപ്പാ, അത് ശരിയാണോ?"),
 ("B", "പുതുക്കൽ ഇല്ല എന്നത് ശരി. പക്ഷേ വിവരങ്ങൾ പുതുക്കി വെക്കണം. ജിഎസ്ടി നമ്പർ, പുതിയ മെഷീൻ, വിറ്റുവരവ്."),
 ("A", "മാറ്റിയില്ലെങ്കിലോ?"),
 ("B", "ബാങ്കോ ബയറോ നോക്കുമ്പോൾ പഴയ വിവരം കാണും. ആവശ്യമുള്ള സമയത്ത് അത് തടസ്സമാകും.")],
 dict(title="ഉദ്യം: എന്ത് ചെയ്യണം", rows=[("പുതുക്കൽ", "വേണ്ട"), ("വിവരം അപ്ഡേറ്റ്", "വേണം"), ("ജിഎസ്ടി നമ്പർ ചേർക്കൽ", "വേണം")], total=("പഴയ വിവരം", "പിന്നീട് തടസ്സം")),
 ["വർഷത്തിൽ ഒരിക്കൽ ഉദ്യം വിവരങ്ങൾ തുറന്നു നോക്കുക.", "ബിസിനസ് മാറിയാൽ രേഖയും മാറ്റുക."],
 "പുതുക്കേണ്ട,\nപക്ഷേ അപ്ഡേറ്റ് വേണം", topics.CTA_UDYAM, mentor="B", series="ബിനുവിന്റെ വർക്ക്ഷോപ്പ്", ep=8, next="സർക്കാർ ടെൻഡർ", scene="shop", theme="faq",
 cap_ml="ഉദ്യം രജിസ്ട്രേഷൻ പുതുക്കേണ്ടതില്ല, പക്ഷേ വിവരങ്ങൾ പുതുക്കി വെക്കണം: ജിഎസ്ടി നമ്പർ, നിക്ഷേപം, വിറ്റുവരവ്. ബാങ്കും ബയറും നോക്കുന്നത് അതാണ്. നിങ്ങളുടെ ഉദ്യം അവസാനം തുറന്നത് എപ്പോൾ?",
 cap_en="Udyam registration needs no renewal, but its details must be kept updated: GSTIN, investment, turnover. That is what banks and buyers see. When did you last open yours?",
 cap_mg="Udyam registration puthukkendathilla, pakshe vivarangal puthukki vekkanam: GST number, nikshepam, vittuvaravu. Bank-um buyer-um nokkunnathu athaanu. Ningalude Udyam avasaanam thurannathu eppol?")

toon("yx09", "service_unit", "B", {"A": "ബിനു", "B": "അപ്പൂപ്പൻ", "C": "സുരേഷ്"}, "\"സർക്കാർ\nടെൻഡർ? അത്\nവലിയ കമ്പനിക്ക്\"", [
 ("C", "ബിനൂ, പഞ്ചായത്ത് വണ്ടികളുടെ സർവീസ് ടെൻഡർ വന്നു. നമ്മളെപ്പോലെ ചെറിയ വർക്ക്ഷോപ്പിന് അതൊന്നും പറ്റില്ല."),
 ("A", "അപ്പൂപ്പാ, ശരിയാണോ?"),
 ("B", "ഉദ്യം ഉള്ള ചെറിയ യൂണിറ്റുകൾക്ക് സർക്കാർ ടെൻഡറുകളിൽ ചില മുൻഗണനകൾ ഉണ്ട്. ടെൻഡറിൽ തന്നെ നോക്കണം."),
 ("A", "അപ്പോ ടെൻഡർ ഉറപ്പാണോ?"),
 ("B", "ഇല്ല. മുൻഗണന എന്നാൽ ഉറപ്പല്ല. നല്ല രേഖകളും നല്ല ഓഫറും ആണ് ജയിപ്പിക്കുന്നത്.")],
 dict(title="ഉദ്യം കൊണ്ടുള്ള ഗുണങ്ങൾ", rows=[("മുൻഗണനാ ലോൺ", "അർഹത"), ("ഈടില്ലാ ലോൺ പദ്ധതി", "ബാങ്ക് തീരുമാനിക്കും"), ("സർക്കാർ ടെൻഡർ", "ചില മുൻഗണന")], total=("ഒന്നും", "ഉറപ്പല്ല")),
 ["ടെൻഡർ രേഖയിലെ എംഎസ്എംഇ ഭാഗം വായിക്കുക.", "ഉദ്യം സർട്ടിഫിക്കറ്റ് പുതിയ വിവരങ്ങളോടെ കയ്യിൽ വെക്കുക."],
 "ചെറുതായാലും\nടെൻഡർ നോക്കാം", topics.CTA_MSME, mentor="B", series="ബിനുവിന്റെ വർക്ക്ഷോപ്പ്", ep=9, next="ബയർ വൈകുമ്പോൾ", scene="shop", theme="faq",
 cap_ml="ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള ചെറിയ യൂണിറ്റുകൾക്ക് സർക്കാർ ടെൻഡറുകളിൽ ചില മുൻഗണനകൾ ഉണ്ട്. പക്ഷേ മുൻഗണന ഉറപ്പല്ല; ടെൻഡർ രേഖ വായിക്കണം. ചെറിയ വർക്ക്ഷോപ്പ് നടത്തുന്ന കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Small units with Udyam registration get certain preferences in government tenders. A preference is not a guarantee; read the tender document. Send this to a friend who runs a small workshop.",
 cap_mg="Udyam registration ulla cheriya unit-ukalkku sarkkar tender-ukalil chila munganana undu. Pakshe munganana urappalla; tender rekha vaayikkanam. Cheriya workshop nadathunna koottukaaranu ayakkoo.")
