# tm tips 03 (3 Dec, 08:17 run, session A): tm had 0 unposted tips. theme="tip", 3D scenes. Facts only from topics.FACTS_TM.
# Never promise registration, never fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("tmt011", "d2c_brand", "A", "mall", "ഫയൽ ചെയ്ത പിറ്റേന്ന്\nലേബലിൽ ®.\nഅത് തെറ്റാ", [
 ("A","wide","ജാഫറേ, ട്രേഡ്‌മാർക്ക് ഇന്നലെ ഫയൽ ചെയ്തു. പുതിയ ബാഗ് ലേബലിൽ വട്ടത്തിലെ R ഇടാൻ പ്രസ്സിൽ പറഞ്ഞു."),
 ("V","V","സുമയ്യേ, നിർത്ത്. ഫയൽ ചെയ്താൽ ഇടാവുന്നത് TM മാത്രം."),
 ("A","A","R എപ്പോഴാ?"),
 ("V","wide","രജിസ്ട്രേഷൻ കിട്ടിയ ശേഷം മാത്രം. അതുവരെ R ഇട്ടാൽ ഇല്ലാത്ത രജിസ്ട്രേഷൻ അവകാശപ്പെടുന്നതാവും."),
 ("A","A","അപ്പോ ഇപ്പോൾ TM, പിന്നെ R."),
 ("V","wide","ഫയൽ ചെയ്താൽ TM, രജിസ്റ്റർ ആയാൽ R.")],
 "ഫയൽ ചെയ്താൽ TM,\nരജിസ്റ്റർ ആയാൽ R", topics.CTA_BRAND, theme="tip",
 cap_ml="ട്രേഡ്‌മാർക്ക് ഫയൽ ചെയ്ത ഉടനെ ലേബലിൽ ® ഇടാൻ പോകുന്നോ? ഫയൽ ചെയ്ത ശേഷം ഉപയോഗിക്കാവുന്നത് TM; ® രജിസ്ട്രേഷൻ കിട്ടിയ ശേഷം മാത്രം. നിങ്ങളുടെ ലേബലിൽ ഇപ്പോൾ ഏതാ?",
 cap_en="About to print ® on your label the day after filing a trademark? After filing you can use TM; ® only after registration. Which one is on your label now?",
 cap_mg="Trademark file cheytha udane label-il ® idaan pokunno? File cheytha shesham upayogikkaavunnathu TM; ® registration kittiya shesham maathram. Ningalude label-il ippol ethaa?")

duo("tmt012", "food_brand", "B", "thattukada", "ട്രേഡ്‌മാർക്കിന്\nകലണ്ടറിൽ\nരണ്ട് തീയതി", [
 ("V","wide","സിജോ, തട്ടുകടയുടെ പേരിന് ട്രേഡ്‌മാർക്ക് അപേക്ഷ കൊടുത്തു. ഇനി എന്തെങ്കിലും ഓർക്കാനുണ്ടോ?"),
 ("A","A","ബിജൂ, രണ്ട് തീയതി. ഒബ്ജക്ഷൻ വന്നാൽ മറുപടി 30 ദിവസത്തിനുള്ളിൽ. പോർട്ടലും ഇമെയിലും ഇടയ്ക്ക് നോക്കണം."),
 ("V","V","രണ്ടാമത്തേത്?"),
 ("A","wide","രജിസ്റ്റർ ആയാൽ പത്ത് വർഷം സാധുത, പിന്നെ പുതുക്കാം. ആ തീയതി ഇപ്പോഴേ ഫോണിൽ ഇട്."),
 ("V","V","ഒന്ന് മുപ്പത് ദിവസം, മറ്റേത് പത്ത് വർഷം."),
 ("A","wide","രണ്ടും മറന്നാൽ, പേര് കൈവിടാം.")],
 "30 ദിവസവും\n10 വർഷവും", topics.CTA_TRADEMARK, theme="tip",
 cap_ml="ട്രേഡ്‌മാർക്ക് അപേക്ഷിച്ചോ? കലണ്ടറിൽ രണ്ട് തീയതി: ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി; രജിസ്റ്റർ ആയാൽ 10 വർഷം സാധുത, പിന്നെ പുതുക്കൽ. നിങ്ങളുടെ ഫോണിൽ ഈ തീയതികൾ ഉണ്ടോ?",
 cap_en="Filed a trademark? Two dates for your calendar: reply to any objection within 30 days, and once registered it is valid for 10 years, then renewable. Are both dates in your phone?",
 cap_mg="Trademark apekshicho? Calendar-il randu theeyathi: objection vannaal 30 divasathinullil marupadi; register aayaal 10 varsham saadhutha, pinne puthukkal. Ningalude phone-il ee theeyathikal undo?")
