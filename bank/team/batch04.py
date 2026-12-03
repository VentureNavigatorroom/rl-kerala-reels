# team batch 04 (3 Dec, 16:17 refill): 2 3D reels. CURRICULUM team angles 7 (hours and weekly off in writing) and 1 / 12 (POSH committee nobody knows about). Facts only from topics.FACTS_TEAM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("wxd017", "hr_policy", "A", "akshaya", "\"ഞായറാഴ്ചയും വരണം\"\n\"അത് എവിടെ\nഎഴുതിയിട്ടുണ്ട്?\"", [
 ("A", "wide", "രമേശേ, തിരക്ക് കാരണം ഞായറാഴ്ചയും വരാൻ പറഞ്ഞു. സ്റ്റാഫ് ചോദിച്ചു: അത് എവിടെ എഴുതിയിട്ടുണ്ട്?"),
 ("V", "V", "സുധേ, ജോലി സമയവും ആഴ്ചയിലെ അവധിയും എഴുതിയ നിയമത്തിലോ ലെറ്ററിലോ ഉണ്ടോ?"),
 ("A", "A", "ഇല്ല. എല്ലാം വാക്കാൽ."),
 ("V", "V", "എഴുത്: ജോലി സമയം, അവധി ദിവസം, അധിക ജോലി വന്നാൽ എന്ത്. എല്ലാവരും വായിച്ച് അറിയട്ടെ. നിയമ സംശയം ലേബർ നിയമം അറിയുന്നവരോട്."),
 ("A", "wide", "മുൻകൂട്ടി അറിഞ്ഞാൽ പരാതി കുറയും."),
 ("V", "wide", "സമയം എഴുതിയാൽ തർക്കം കുറയും.")],
 "സമയം എഴുതൂ,\nതർക്കം കുറയ്ക്കൂ", topics.CTA_EXIT, theme="new",
 cap_ml="ജോലി സമയം, ആഴ്ചയിലെ അവധി, അധിക ജോലി വേണ്ടിവന്നാൽ എന്ത് എന്നത് വാക്കാൽ മാത്രമാണെങ്കിൽ ഓരോ തിരക്കിലും തർക്കമാകും. എഴുതിയ എച്ച്ആർ നിയമങ്ങളിലും അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലും ചേർക്കൂ, എല്ലാവരും വായിച്ച് അറിയട്ടെ. നിയമപരമായ സംശയം ലേബർ നിയമം അറിയുന്ന ആളോട് ചോദിക്കൂ. നിങ്ങളുടെ ജോലി സമയം എഴുതിയിട്ടുണ്ടോ?",
 cap_en="If working hours, the weekly off and what happens when extra work is needed are only spoken, every busy week turns into an argument. Put them in written HR policies and the appointment letter so everyone has read them. Take legal doubts to someone who knows labour law. Are your working hours in writing?",
 cap_mg="Joli samayam, aazhchayile avadhi, adhika joli vendivannaal enthu ennathu vaakkaal maathramaanenkil oro thirakkilum tharkkamaakum. Ezhuthiya HR niyamangalilum appointment letter-ilum cherkku, ellaavarum vaayichu ariyatte. Niyamaparamaaya samshayam labour niyamam ariyunna aalodu chodikku. Ningalude joli samayam ezhuthiyittundo?")

duo("wxd018", "posh_ten", "B", "handloom", "കമ്മിറ്റി ഉണ്ട്.\nആരൊക്കെയാണെന്ന്\nസ്റ്റാഫിന് അറിയില്ല", [
 ("A", "wide", "കുമാറേ, പോഷ് നിയമപ്രകാരം ഇന്റേണൽ കമ്മിറ്റി ഉണ്ടാക്കി, ഫയലിൽ വെച്ചു. ഒരു സ്റ്റാഫ് ചോദിച്ചു: പരാതി ആരോട് പറയണം?"),
 ("V", "V", "ലീലേ, കമ്മിറ്റിയിൽ ആരൊക്കെ, എങ്ങനെ പരാതി കൊടുക്കാം എന്ന് എല്ലാവർക്കും കാണാവുന്നിടത്ത് ഇട്ടോ?"),
 ("A", "A", "ഇല്ല, ഫയലിൽ മാത്രം."),
 ("V", "V", "പേരുകളും ബന്ധപ്പെടാനുള്ള വഴിയും നോട്ടീസ് ബോർഡിൽ ഇട്. പുതിയ സ്റ്റാഫിനോടും ഇന്റേണിനോടും ആദ്യ ദിവസം തന്നെ പറ."),
 ("A", "wide", "ആർക്കും അറിയാത്ത കമ്മിറ്റി ഇല്ലാത്തത് പോലെയാ."),
 ("V", "wide", "ഫയലിലല്ല, എല്ലാവരുടെയും അറിവിൽ.")],
 "ഫയലിലല്ല,\nഅറിവിൽ", topics.CTA_POSH, theme="new",
 cap_ml="POSH നിയമം (ജോലിസ്ഥലത്തെ ലൈംഗിക അതിക്രമം തടയാനുള്ള നിയമം) പ്രകാരം 10 പേരോ കൂടുതലോ ഉള്ളിടത്ത് ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം. പക്ഷേ ഫയലിൽ മാത്രം ഇരുന്നാൽ പോരാ: അംഗങ്ങളുടെ പേരും പരാതി കൊടുക്കാനുള്ള വഴിയും എല്ലാവർക്കും കാണാവുന്നിടത്ത് ഇടൂ, പുതിയ സ്റ്റാഫിനോടും ഇന്റേണിനോടും ആദ്യ ദിവസം പറയൂ. നിങ്ങളുടെ സ്റ്റാഫിന് കമ്മിറ്റി അറിയാമോ?",
 cap_en="Under the POSH Act (the law against sexual harassment at the workplace), an Internal Committee is mandatory where there are 10 or more people. A committee that lives only in a file isn't enough: put members' names and how to complain where everyone can see them, and tell new staff and interns on day one. Does your staff know who's on it?",
 cap_mg="POSH niyamam (jolisthalatthe laingika athikramam thadayaanulla niyamam) prakaaram 10 pero kooduthalo ullidathu internal committee nirbandham. Pakshe file-il maathram irunnaal poraa: angangalude perum paraathi kodukkaanulla vazhiyum ellaavarkkum kaanaavunnidathu idu, puthiya staff-inodum intern-inodum aadya divasam parayu. Ningalude staff-inu committee ariyaamo?")
