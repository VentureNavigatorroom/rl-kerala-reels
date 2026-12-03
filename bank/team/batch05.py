# team batch 05 (4 Dec, 04:17 refill): 4 3D reels, SHORT format (3 Dec rule). New situations for CURRICULUM team angles
# 2 (fair process: hear their side first), 5 (written conduct rules), 7 (leave rules for festivals), 12 (mistakes: nobody asks
# why good staff leave). Facts only from topics.FACTS_TEAM; good practice otherwise. Never our fee; disputes to a labour lawyer.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# new (angle 2): an online customer complaint; the owner wants to fire the waiter the same day
duo("wxd019", "warning_process", "A", "foodcourt", "കസ്റ്റമറുടെ പരാതി.\nസ്റ്റാഫിനോട് ഒന്നും\nചോദിച്ചില്ല", [
 ("A","wide","ഡെന്നിസേ, ഒരു കസ്റ്റമർ ഓൺലൈനിൽ പരാതി ഇട്ടു. ആ വെയ്റ്ററെ ഇന്ന് തന്നെ വിടട്ടെ?"),
 ("V","V","മരിയേ, ആദ്യം അവനോട് പ്രശ്നം പറയ്, അവന്റെ ഭാഗം കേൾക്ക്. എല്ലാം എഴുതി വെക്ക്."),
 ("A","A","ശരി. ബില്ലും ക്യാമറയും നോക്കിയിട്ട് മതി തീരുമാനം."),
 ("V","wide","ഒരു ഭാഗം കേട്ട് വിധി പറയരുത്.")],
 "രണ്ട് ഭാഗവും കേട്ടിട്ട്\nതീരുമാനം", topics.CTA_EXIT, theme="new",
 cap_ml="ഒരു കസ്റ്റമർ പരാതി വന്നാൽ ഉടനെ പിരിച്ചുവിടരുത്. ന്യായമായ നടപടി: സ്റ്റാഫിനോട് പ്രശ്നം പറയുക, അവരുടെ ഭാഗം കേൾക്കുക, തെളിവുകൾ നോക്കുക, എല്ലാം എഴുതി വെക്കുക. തർക്കമായാൽ ഒരു ലേബർ വക്കീലിനെ കാണുക. റെസ്റ്റോറന്റ് നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Don't fire someone the moment a customer complains. Fair process: tell the staff member the issue, hear their side, look at the evidence and write it all down. If it turns into a dispute, see a labour lawyer. Send this to someone running a restaurant.",
 cap_mg="Oru customer paraathi vannaal udane pirichuvidaruthu. Nyaayamaaya nadapadi: staff-inodu prashnam parayuka, avarude bhaagam kelkkuka, thelivukal nokkuka, ellaam ezhuthi vekkuka. Tharkkamaayaal oru labour vakkeeline kaanuka. Restaurant nadathunna oraalkku ayakkoo.")

# new (angle 5): two staff fight in the team chat group at night
duo("wxd020", "hr_policy", "B", "railway", "സ്റ്റാഫ് ഗ്രൂപ്പിൽ\nരാത്രി വഴക്ക്", [
 ("A","wide","ദിനേശേ, ഇന്നലെ രാത്രി സ്റ്റാഫ് ഗ്രൂപ്പിൽ രണ്ടുപേർ തമ്മിൽ വഴക്ക്. എല്ലാവരും കണ്ടു."),
 ("V","V","ഷീബേ, നമുക്ക് എഴുതിയ പെരുമാറ്റ നിയമമുണ്ടോ? ഗ്രൂപ്പ് എന്തിന്, എപ്പോൾ എന്ന്?"),
 ("A","A","ഇല്ല. രണ്ടുപേരോടും വെവ്വേറെ സംസാരിക്കാം. പിന്നെ എല്ലാവർക്കും ഒരു പേജ് നിയമം."),
 ("V","wide","നിയമം വഴക്കിന് മുമ്പ് വേണം.")],
 "നിയമം എഴുതിയാൽ\nവഴക്ക് കുറയും", topics.CTA_POSH, theme="new",
 cap_ml="എഴുതിയ എച്ച്ആർ നിയമങ്ങളിൽ (സമയം, ലീവ്, ഹാജർ, പെരുമാറ്റം, ഫോൺ, ഡാറ്റ) ഓഫീസ് ഗ്രൂപ്പിലെ പെരുമാറ്റവും ചേർക്കാം: എന്തിന്, ഏത് സമയം, എങ്ങനെ സംസാരിക്കണം. വഴക്ക് വന്നാൽ ഗ്രൂപ്പിലല്ല, ഓരോരുത്തരോടും നേരിട്ട്. നിങ്ങളുടെ ടീമിന് ഇങ്ങനെ ഒരു നിയമമുണ്ടോ?",
 cap_en="Your written HR policies (hours, leave, attendance, conduct, devices, data) can cover the team chat too: what it is for, at what times, and how people speak there. If a fight starts, talk to each person directly, not in the group. Does your team have a rule like this?",
 cap_mg="Ezhuthiya HR niyamangalil (samayam, leave, haajar, perumaattam, phone, data) office group-ile perumaattavum cherkkaam: enthinu, ethu samayam, engane samsaarikkanam. Vazhakku vannaal group-ilalla, ororutharodum nerittu. Ningalude team-inu ingane oru niyamamundo?")

# new (angle 12): two good designers left in three months and nobody asked why
duo("wxd021", "resignation", "A", "park", "നല്ല സ്റ്റാഫ് പോയി.\nകാരണം ആരും ചോദിച്ചില്ല", [
 ("A","wide","അനന്തൂ, മൂന്ന് മാസത്തിൽ രണ്ട് നല്ല ഡിസൈനർമാർ പോയി. ഇനിയും പോകുമോ?"),
 ("V","V","ഗായത്രീ, പോകുമ്പോൾ ഒരു ചെറിയ സംസാരം: എന്താണ് നന്നായത്, എന്താണ് മാറേണ്ടത്?"),
 ("A","A","അവസാന ദിവസത്തെ ചെക്ക്‌ലിസ്റ്റിൽ അതും ചേർക്കാം."),
 ("V","wide","പോകുന്നവരുടെ വാക്ക്, നിൽക്കുന്നവർക്ക്.")],
 "പോകുന്നവരുടെ വാക്ക്,\nനിൽക്കുന്നവർക്ക്", topics.CTA_EXIT, theme="new",
 cap_ml="നല്ല സ്റ്റാഫ് പോകുമ്പോൾ അവസാന ദിവസം ഒരു ചെറിയ സംസാരം വെക്കൂ: എന്താണ് നന്നായത്, എന്താണ് മാറേണ്ടത്. അതേ ദിവസം ലാപ്ടോപ്പും ഡാറ്റയും ആക്സസും തിരിച്ചെടുക്കൂ, റിലീവിംഗ് ലെറ്ററും കൊടുക്കൂ. ടീം ലീഡ് ചെയ്യുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="When good staff leave, hold a short talk on the last day: what worked and what should change. On the same day, take back the laptop, data and account access, and hand over the relieving letter. Send this to someone who leads a team.",
 cap_mg="Nalla staff pokumbol avasaana divasam oru cheriya samsaaram vekkoo: enthaanu nannaayathu, enthaanu maarendathu. Athe divasam laptop-um data-yum access-um thirichedukkoo, relieving letter-um kodukkoo. Team lead cheyyunna oraalkku ayakkoo.")

# new (angle 7): every staff member wants the same three days off for Onam
duo("wxd022", "hr_policy", "B", "homestay", "ഓണത്തിന് എല്ലാവർക്കും\nഒരേ ദിവസം ലീവ്", [
 ("A","wide","ജോമോനേ, ഓണത്തിന് എല്ലാ സ്റ്റാഫും ഒരേ മൂന്ന് ദിവസം ലീവ് ചോദിച്ചു. ബുക്കിംഗ് ഫുൾ."),
 ("V","V","ടീനേ, ഉത്സവ ലീവിന് നിയമമുണ്ടോ? ആദ്യം ചോദിച്ചവർക്കോ, ഊഴം വെച്ചോ?"),
 ("A","A","ഇല്ല. ഈ വർഷം എല്ലാവരോടും സംസാരിച്ച് ഊഴം. അടുത്ത വർഷത്തേക്ക് നേരത്തെ ഒരു ലീവ് പ്ലാൻ."),
 ("V","wide","ഉത്സവം വരും മുമ്പ് നിയമം വരണം.")],
 "ഉത്സവത്തിന് മുമ്പ്\nലീവ് നിയമം", topics.CTA_POSH, theme="new",
 cap_ml="ഓണം, ക്രിസ്മസ്, പെരുന്നാൾ: ഉത്സവ ദിവസങ്ങളിലെ ലീവ് എങ്ങനെ കൊടുക്കും എന്ന് എഴുതിയ ലീവ് നിയമത്തിൽ നേരത്തെ പറയുക (ഊഴം, എത്ര ദിവസം മുമ്പ് ചോദിക്കണം). എല്ലാവർക്കും ഒരേ നിയമം, തർക്കം കുറവ്. ഹോട്ടലോ ഹോംസ്റ്റേയോ നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Onam, Christmas, Eid: say in your written leave policy, well in advance, how festival leave is given (turns, how many days ahead to ask). One rule for everyone means fewer arguments. Send this to someone running a hotel or homestay.",
 cap_mg="Onam, Christmas, Perunnaal: ulsava divasangalile leave engane kodukkum ennu ezhuthiya leave niyamathil nerathe parayuka (oozham, ethra divasam mumbu chodikkanam). Ellaavarkkum ore niyamam, tharkkam kuravu. Hotel-o homestay-o nadathunna oraalkku ayakkoo.")
