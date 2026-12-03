# val tips 04 (3 Dec, tips helper): theme="tip", 3D scene. Facts only from topics.FACTS_VAL (a valuation is for a specific purpose and date;
# a report is usually treated as current only for a few months and needs updating as the business progresses). New angle: a big
# contract signed after the report. Never a value, never a fee. Only 1 tip: the other val fact angles are all used (qv001-060, qvt001-012, qvx01-09).
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("qvt013", "raising_round", "A", "office", "മാർച്ചിൽ റിപ്പോർട്ട്.\nമെയിൽ വലിയ കരാർ.\nജൂലൈയിൽ പഴയ കണക്ക്?", [
 ("V","wide","അഞ്ജനേ, മാർച്ചിൽ എടുത്ത വാല്യുവേഷൻ റിപ്പോർട്ട് വെച്ച് ജൂലൈയിൽ നമ്മുടെ ആദ്യ ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുക്കാം, അല്ലേ?"),
 ("A","A","ഷാനവാസേ, വാല്യുവേഷൻ, അതായത് കമ്പനിയുടെ മൂല്യം കണക്കാക്കിയ റിപ്പോർട്ട്, ഒരു ആവശ്യത്തിനും ഒരു തീയതിക്കും ഉള്ളതാണ്."),
 ("V","V","മൂന്ന് മാസമല്ലേ ആയുള്ളൂ."),
 ("A","wide","അതിനിടയിൽ ഫ്ലാറ്റ് ബിൽഡറുമായി വലിയ ചാർജിംഗ് കരാർ ഒപ്പിട്ടു. ബിസിനസ് മാറിയാൽ റിപ്പോർട്ട് പുതുക്കണോ എന്ന് വാല്യുവറോട് ചോദിക്ക്."),
 ("V","V","അപ്പോ കരാറിന്റെ കോപ്പിയും കൊണ്ട് പോകാം."),
 ("A","wide","കമ്പനി വളർന്നാൽ, കണക്കും കൂടെ വളരണം.")],
 "കമ്പനി വളർന്നാൽ,\nകണക്കും കൂടെ\nവളരണം", topics.CTA_VALUATION, theme="tip", names=("അഞ്ജന", "ഷാനവാസ്"),
 cap_ml="വാല്യുവേഷൻ റിപ്പോർട്ട് (കമ്പനിയുടെ മൂല്യം കണക്കാക്കിയ രേഖ) ഒരു ആവശ്യത്തിനും ഒരു തീയതിക്കും ഉള്ളതാണ്, സാധാരണ കുറച്ച് മാസത്തേക്ക് മാത്രം നിലവിലുള്ളതായി കാണും. റിപ്പോർട്ടിന് ശേഷം വലിയ കരാർ പോലെ ബിസിനസ് മാറിയാൽ, ഷെയർ കൊടുക്കും മുമ്പ് പുതുക്കണോ എന്ന് വാല്യുവറോട് ചോദിക്കുക. നിങ്ങളുടെ റിപ്പോർട്ടിന് എത്ര മാസം പഴക്കമുണ്ട്?",
 cap_en="A valuation report (the document working out what the company is worth) is for one purpose and one date, and is usually treated as current only for a few months. If the business has changed since, say a big contract, ask the valuer whether it needs updating before you issue shares. How old is your report?",
 cap_mg="Valuation report (company-yude moolyam kanakkaakkiya rekha) oru aavashyathinum oru theeyathikkum ullathaanu, saadhaarana kurachu maasathekku maathram nilavilullathaayi kaanum. Report-inu shesham valiya karaar pole business maariyaal, share kodukkum munpu puthukkano ennu valuer-odu chodikkuka. Ningalude report-inu ethra maasam pazhakkamundu?")
