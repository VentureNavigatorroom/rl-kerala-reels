# Investor batch 08 (3 Dec, 08:17 IST run). Invented names, sectors and towns. Facts only from topics.FACTS_INV.
# FACTS_INV angles are nearly all covered in batches 01-07; only a fresh investor-side checklist added here.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_INVEST, CTA_TERMSHEET, CTA_FUNDING = topics.CTA_INVEST, topics.CTA_TERMSHEET, topics.CTA_FUNDING

# Investor side: retired bank clerk asks "I paid; how do I know it was done properly?" -> 4 checks in order
duo("vd051", "angel", "A", "veranda", "\"ചെക്ക് കൊടുത്തു.\nകൈയിൽ ഒരു\nനന്ദി മെസേജ് മാത്രം\"", [
 ("A","wide","ബാലേട്ടാ, മരുമകന്റെ ഹോംസ്റ്റേ സ്റ്റാർട്ടപ്പിൽ പൈസ ഇട്ടു. കൈയിൽ ഒരു നന്ദി മെസേജ് മാത്രം. അത് മതിയോ?"),
 ("V","V","ശാന്തേ, മെസേജ് സ്നേഹം. ആദ്യം ചോദിക്കേണ്ടത്: ഷെയർഹോൾഡർമാരുടെ സ്പെഷ്യൽ റെസല്യൂഷൻ പാസ്സാക്കിയോ, PAS-4 ഓഫർ കത്ത് കിട്ടിയോ?"),
 ("A","A","പൈസ ഞാൻ എന്റെ സ്വന്തം അക്കൗണ്ടിൽ നിന്നാ അയച്ചത്."),
 ("V","wide","അത് ശരി. ഇനി 60 ദിവസത്തിനുള്ളിൽ ഷെയർ അലോട്ട് ചെയ്യണം, 15 ദിവസത്തിനുള്ളിൽ PAS-3 ഫയൽ ചെയ്യണം. അതിന്റെ കോപ്പി ചോദിക്കൂ."),
 ("A","A","അപ്പോ മരുമകനോട് ചോദിക്കേണ്ടത് സ്നേഹമല്ല, കടലാസ്."),
 ("V","wide","പൈസ ബന്ധത്തിൽ, രേഖ കണക്കിൽ.")],
 "പൈസ ബന്ധത്തിൽ,\nരേഖ കണക്കിൽ", CTA_INVEST, theme="crm",
 cap_ml="ബന്ധുവിന്റെ സ്റ്റാർട്ടപ്പിൽ പൈസ ഇട്ട്, കൈയിൽ ഒരു നന്ദി മെസേജ് മാത്രമോ? ചോദിക്കേണ്ടത്: സ്പെഷ്യൽ റെസല്യൂഷൻ, PAS-4 ഓഫർ കത്ത്, 60 ദിവസത്തിനുള്ളിൽ ഷെയർ അലോട്ട്മെന്റ്, 15 ദിവസത്തിനുള്ളിൽ PAS-3 (അലോട്ട്മെന്റ് രജിസ്ട്രാറെ അറിയിക്കുന്ന ഫോം). ഇതിൽ എത്രയെണ്ണം നിങ്ങളുടെ കൈയിലുണ്ട്?",
 cap_en="Invested in a relative's startup and all you have is a thank-you message? Ask for: the special resolution, the PAS-4 offer letter, allotment of shares within 60 days and PAS-3 (the form telling the Registrar about the allotment) within 15 days. How many of these do you have?",
 cap_mg="Bandhuvinte startup-il paisa ittu, kayyil oru nandi message maathramo? Chodikkendathu: special resolution, PAS-4 offer kathu, 60 divasathinullil share allotment, 15 divasathinullil PAS-3 (allotment Registrar-e ariyikkunna form). Ithil ethra ennam ningalude kayyilundu?")
