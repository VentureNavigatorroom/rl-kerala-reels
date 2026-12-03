# hire batch 05 (4 Dec, 04:17 refill): 8 3D reels, SHORT format (3 Dec rule: hook <= 7 words, 4 dialogue lines < 90 chars).
# New situations for CURRICULUM hire angles 1 (role: place, reporting, duties), 2 (job-related task), 3 (letter matches what was said),
# 6 (no gender discrimination in recruitment), 7 (referrals), 12 (mistakes). Facts only from topics.FACTS_HIRE. Never our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# faq (angle 6): a job post for an accountant that says "men only"
duo("hxd019", "hiring_mistake", "A", "bank", "അക്കൗണ്ടന്റിനെ വേണം.\n\"പുരുഷന്മാർ മാത്രം\"?", [
 ("A","wide","മനോജേ, അക്കൗണ്ടന്റിന്റെ പരസ്യത്തിൽ 'പുരുഷന്മാർ മാത്രം' എന്ന് ഇട്ടാലോ?"),
 ("V","V","ശ്രുതീ, വേണ്ട. വേതന നിയമം ജോലിക്ക് ആളെ എടുക്കുമ്പോഴും ലിംഗവിവേചനം തടയുന്നു."),
 ("A","A","ശരി. പരസ്യത്തിൽ ജോലിയും വേണ്ട കഴിവും മാത്രം എഴുതാം."),
 ("V","wide","ആണോ പെണ്ണോ അല്ല, കഴിവാണ് യോഗ്യത.")],
 "ആണോ പെണ്ണോ അല്ല,\nകഴിവാണ് യോഗ്യത", topics.CTA_HIRING, theme="faq",
 cap_ml="ജോലി പരസ്യത്തിൽ 'പുരുഷന്മാർ മാത്രം' എന്നോ 'സ്ത്രീകൾ മാത്രം' എന്നോ എഴുതും മുമ്പ് ഓർക്കുക: ലേബർ കോഡിലെ വേതന നിയമം (Code on Wages, 21 നവംബർ 2025 മുതൽ) ജോലിക്ക് ആളെ എടുക്കുന്നതിലും ഒരേ ജോലിയുടെ ശമ്പളത്തിലും ലിംഗവിവേചനം തടയുന്നു. പരസ്യത്തിൽ ജോലിയും കഴിവും മാത്രം. നിങ്ങളുടെ ജോലി പരസ്യം ഒന്ന് നോക്കിയോ?",
 cap_en="Before a job post says 'men only' or 'women only', remember: the Code on Wages (one of India's Labour Codes, in force from 21 Nov 2025) bars gender discrimination in recruitment and in pay for the same work. Put only the job and the skills in the post. Have you checked your job post?",
 cap_mg="Joli parasyathil 'purushanmaar maathram' enno 'sthreekal maathram' enno ezhuthum mumbu orkkuka: Labour Code-ile Code on Wages (21 November 2025 muthal) jolikku aale edukkunnathilum ore joliyude shambalathilum lingavivechanam vilakkunnu. Parasyathil joliyum kazhivum maathram. Ningalude joli parasyam onnu nokkiyo?")

# new (angle 7 + 2): a staff member's friend, referred for a technician job
duo("hxd020", "shop_staff", "B", "mobileshop", "സ്റ്റാഫിന്റെ കൂട്ടുകാരൻ.\nഇന്റർവ്യൂ വേണോ?", [
 ("A","wide","ഫഹദേ, നമ്മുടെ ടെക്നീഷ്യന്റെ കൂട്ടുകാരൻ ജോലി ചോദിക്കുന്നു. നേരെ എടുക്കട്ടെ?"),
 ("V","V","ഹന്നാ, റെഫറൽ നല്ല വഴിയാണ്. പക്ഷേ എല്ലാവരോടും ചോദിക്കുന്ന അതേ ചോദ്യങ്ങൾ."),
 ("A","A","പിന്നെ ഒരു ഫോൺ നന്നാക്കാനുള്ള ചെറിയ ടാസ്കും. എല്ലാവർക്കും ഒരേ അളവ്."),
 ("V","wide","ശുപാർശ വാതിൽ വരെ, ബാക്കി കഴിവ്.")],
 "ശുപാർശ വാതിൽ വരെ,\nബാക്കി കഴിവ്", topics.CTA_INTERVIEW, theme="new",
 cap_ml="സ്റ്റാഫ് കൊണ്ടുവരുന്ന ആളുകൾ (റെഫറൽ) നല്ല ഉറവിടമാണ്. പക്ഷേ അവർക്കും മറ്റുള്ളവരോട് ചോദിക്കുന്ന അതേ ചോദ്യങ്ങളും ജോലിയുമായി ബന്ധമുള്ള ഒരു ചെറിയ ടാസ്കും വേണം. അപ്പോൾ എല്ലാവർക്കും ന്യായം, ടീമിനും വിശ്വാസം. നിങ്ങളുടെ ടീമിൽ റെഫറൽ വഴി വന്നവരുണ്ടോ?",
 cap_en="People your staff refer are a good source of hires. But they should get the same questions as everyone else and a short job-related task. That is fair to every candidate and keeps the team's trust. Did anyone on your team come through a referral?",
 cap_mg="Staff konduvarunna aalukal (referral) nalla uravidamaanu. Pakshe avarkkum mattullavarodu chodikkunna athe chodyangalum joliyumaayi bandhamulla oru cheriya task-um venam. Appol ellaavarkkum nyaayam, team-inu vishwaasavum. Ningalude team-il referral vazhi vannavarundo?")

# new (angle 1 + 12): a developer thought the job was work-from-home; the place of work was never written
duo("hxd021", "tech_hire", "A", "cafe", "ജോയിൻ ചെയ്ത് ഒരു മാസം:\n\"ഓഫീസിൽ വരണോ?\"", [
 ("A","wide","റോഷനേ, പുതിയ ഡെവലപ്പർ പറയുന്നു, വീട്ടിൽ നിന്നുള്ള ജോലിയാണെന്നായിരുന്നു ധാരണ."),
 ("V","V","ആൽവിനേ, റോളിൽ ജോലിസ്ഥലം എഴുതിയിരുന്നോ? ജോലിയും സമയവും പോലെ സ്ഥലവും വേണം."),
 ("A","A","ഇല്ല. ഇനി രണ്ടുപേരും സംസാരിച്ച് തീരുമാനിച്ചത് ലെറ്ററിൽ എഴുതാം."),
 ("V","wide","എവിടെ ജോലി എന്നതും റോളിന്റെ ഭാഗം.")],
 "എവിടെ ജോലി എന്നതും\nറോളിന്റെ ഭാഗം", topics.CTA_HIRING, theme="new",
 cap_ml="ഓഫീസിലോ വീട്ടിലോ രണ്ടും ചേർന്നോ? ആളെ എടുക്കും മുമ്പ് റോൾ എഴുതുമ്പോൾ ജോലികൾ, കഴിവുകൾ, സമയം, ശമ്പള റേഞ്ച്, ആരോട് റിപ്പോർട്ട് ചെയ്യണം എന്നതിനൊപ്പം ജോലിസ്ഥലവും എഴുതുക. പിന്നീട് അത് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലും. ടെക് ടീം നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Office, home or both? When you write the role before hiring, put down the place of work along with the tasks, skills, hours, pay band and who they report to, and carry it into the appointment letter. Send this to someone running a tech team.",
 cap_mg="Office-ilo veettilo randum chernno? Aale edukkum mumbu role ezhuthumbol jolikal, kazhivukal, samayam, shambala range, aarodu report cheyyanam ennathinoppam jolisthalavum ezhuthuka. Pinneedu athu appointment letter-ilum. Tech team nadathunna oraalkku ayakkoo.")

# crm-like (angle 3): pay said in a chat does not match the letter
duo("hxd022", "first_employee", "B", "bakery", "ചാറ്റിൽ ഒരു ശമ്പളം.\nലെറ്ററിൽ വേറൊന്ന്", [
 ("A","wide","സാബൂ, പുതിയ ആൾ പരാതി പറയുന്നു. ചാറ്റിൽ പറഞ്ഞ ശമ്പളമല്ല ലെറ്ററിൽ."),
 ("V","V","ജിഷേ, ലെറ്റർ കൊടുക്കും മുമ്പ് ചാറ്റിൽ പറഞ്ഞതുമായി ഒത്തുനോക്കിയില്ലേ?"),
 ("A","A","ഇല്ല. ബേസിക്കും അലവൻസും ആകെ തുകയും ഇന്ന് തന്നെ പിരിച്ച് എഴുതി കാണിക്കാം."),
 ("V","wide","പറഞ്ഞതും എഴുതിയതും ഒന്നാകണം.")],
 "പറഞ്ഞതും എഴുതിയതും\nഒന്നാകണം", topics.CTA_HIRING, theme="new",
 cap_ml="ഫോണിലോ ചാറ്റിലോ പറഞ്ഞ ശമ്പളവും അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലെ ശമ്പളവും വേറെ ആയാൽ ആദ്യ ആഴ്ച തന്നെ വിശ്വാസം പോകും. ലെറ്റർ കൊടുക്കും മുമ്പ് പറഞ്ഞതുമായി ഒത്തുനോക്കൂ; ബേസിക്, അലവൻസുകൾ, ആകെ എന്നിങ്ങനെ പിരിച്ച് എഴുതൂ. നിങ്ങൾ ഇതുവരെ ഇങ്ങനെ ഒത്തുനോക്കിയിട്ടുണ്ടോ?",
 cap_en="If the pay you said on a call or in a chat differs from the appointment letter, trust is gone in the first week. Before you hand over the letter, compare it with what you said, and split it clearly into basic, allowances and total. Have you ever checked this?",
 cap_mg="Phone-ilo chat-ilo paranja shambalavum appointment letter-ile shambalavum vere aayaal aadya aazhcha thanne vishwaasam pokum. Letter kodukkum mumbu paranjathumaayi othunokkoo; basic, allowances, aake enningane pirichu ezhuthoo. Ningal ithuvare ingane othunokkiyittundo?")

# new (angle 1 + 8): the new cook does not know who gives the orders
duo("hxd023", "first_employee", "A", "kitchen", "പുതിയ കുക്ക് ചോദിച്ചു:\nഎന്റെ ബോസ് ആരാ?", [
 ("A","wide","രാജേഷേ, പുതിയ കുക്ക് ചോദിക്കുന്നു, ഓർഡർ നീ പറയുമോ ഞാൻ പറയുമോ എന്ന്."),
 ("V","V","ബിന്ദൂ, ആരോട് റിപ്പോർട്ട് ചെയ്യണമെന്ന് എഴുതിയില്ല. രണ്ടുപേർ, രണ്ട് ഓർഡർ."),
 ("A","A","എങ്കിൽ ഇന്ന് തന്നെ ഒരു പേജ്: ജോലി, സമയം, ആരോട് റിപ്പോർട്ട്."),
 ("V","wide","രണ്ട് ബോസ് എന്നാൽ ഒരു ബോസുമില്ല.")],
 "രണ്ട് ബോസ് എന്നാൽ\nഒരു ബോസുമില്ല", topics.CTA_HIRING, theme="new",
 cap_ml="രണ്ട് പാർട്ണർമാർ രണ്ട് നിർദേശം കൊടുത്താൽ പുതിയ സ്റ്റാഫ് കുഴങ്ങും. റോൾ എഴുതുമ്പോൾ ജോലികൾ, സമയം, സ്ഥലം, ശമ്പള റേഞ്ച് എന്നിവയ്ക്കൊപ്പം ആരോട് റിപ്പോർട്ട് ചെയ്യണം എന്നും എഴുതുക; ആദ്യ ദിവസം അത് കാണിക്കുക. പാർട്ണർമാരോടൊപ്പം കട നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="When two partners give two sets of instructions, a new hire gets lost. When you write the role, add who they report to along with the tasks, hours, place and pay band, and show it to them on day one. Send this to someone running a business with a partner.",
 cap_mg="Randu partner-maar randu nirdesham koduthaal puthiya staff kuzhangum. Role ezhuthumbol jolikal, samayam, sthalam, shambala range ennivaykkoppam aarodu report cheyyanam ennum ezhuthuka; aadya divasam athu kaanikkuka. Partner-maarodoppam kada nadathunna oraalkku ayakkoo.")

# new (angle 12): nobody told the candidates who were not selected
duo("hxd024", "hiring_mistake", "B", "textile", "ഇന്റർവ്യൂ കഴിഞ്ഞു.\nആർക്കും മറുപടിയില്ല", [
 ("A","wide","പ്രകാശേ, ഇന്റർവ്യൂവിന് വന്ന ഒരാൾ ചോദിക്കുന്നു, രണ്ടാഴ്ചയായി ഒരു വിവരവുമില്ലെന്ന്."),
 ("V","V","രമ്യേ, എടുക്കാത്തവർക്കും ഒരു ചെറിയ മെസേജ്: നന്ദി, ഇത്തവണ ഇല്ല. അത് മതി."),
 ("A","A","അടുത്ത തവണ ഇന്റർവ്യൂ ദിവസം തന്നെ മറുപടി എന്ന് കിട്ടുമെന്ന് പറയാം."),
 ("V","wide","'ഇല്ല' എന്നതും ഒരു മറുപടിയാണ്.")],
 "'ഇല്ല' എന്നതും\nഒരു മറുപടിയാണ്", topics.CTA_INTERVIEW, theme="new",
 cap_ml="ഇന്റർവ്യൂ കഴിഞ്ഞ് എടുക്കാത്തവരോട് ഒന്നും പറയാതിരുന്നാൽ അവർ കടയെക്കുറിച്ച് മറ്റുള്ളവരോടും അത് പറയും. ഇന്റർവ്യൂ ദിവസം തന്നെ മറുപടി എന്ന് കിട്ടുമെന്ന് പറയൂ, എടുക്കാത്തവർക്ക് ഒരു ചെറിയ നന്ദി മെസേജ് അയക്കൂ. നിങ്ങൾക്ക് ഇങ്ങനെ മറുപടി കിട്ടാതിരുന്നിട്ടുണ്ടോ?",
 cap_en="Candidates who never hear back after an interview tell others about it. Say on the interview day when they will hear from you, and send a short thank-you message to those you did not select. Have you ever been left without a reply?",
 cap_mg="Interview kazhinju edukkaathavarodu onnum parayaathirunnaal avar kadayekkurichu mattullavarodum athu parayum. Interview divasam thanne marupadi ennu kittumennu parayoo, edukkaathavarkku oru cheriya nandi message ayakkoo. Ningalkku ingane marupadi kittaathirunnittundo?")

# faq (angle 2): a maths test for a customer-support job
duo("hxd025", "tech_hire", "A", "library", "സപ്പോർട്ട് ജോലിക്ക്\nകണക്ക് പരീക്ഷയോ?", [
 ("A","wide","അനൂപേ, കസ്റ്റമർ സപ്പോർട്ടിലേക്ക് ആളെ എടുക്കാൻ ഞാൻ ഒരു കണക്ക് പരീക്ഷ വെച്ചു."),
 ("V","V","ഗ്രീഷ്മേ, ടാസ്ക് ജോലിയോട് ബന്ധമുള്ളതാകണം. ഒരു പരാതി മെയിലിന് മറുപടി എഴുതിക്ക്."),
 ("A","A","പത്ത് മിനിറ്റ് മതി. എല്ലാവർക്കും അതേ മെയിൽ, അതേ അളവ്."),
 ("V","wide","ചെയ്യേണ്ട ജോലി തന്നെ ടെസ്റ്റ്.")],
 "ചെയ്യേണ്ട ജോലി തന്നെ\nടെസ്റ്റ് ആക്കൂ", topics.CTA_INTERVIEW, theme="faq",
 cap_ml="ഇന്റർവ്യൂ ടാസ്ക് ജോലിയോട് ബന്ധമുള്ളതാകണം: സപ്പോർട്ട് ജോലിക്ക് ഒരു പരാതി മെയിലിന് മറുപടി, സെയിൽസിന് ഒരു ചെറിയ റോൾ പ്ലേ, അക്കൗണ്ട്സിന് ഒരു ചെറിയ ബിൽ കണക്ക്. ചെറുത്, എല്ലാവർക്കും ഒന്ന്, ഒരേ അളവിൽ നോക്കുന്നത്. നിങ്ങളുടെ ജോലിക്ക് ഏത് ടാസ്ക് ചേരും?",
 cap_en="An interview task should match the job: a reply to a complaint email for support, a short role play for sales, a small bill calculation for accounts. Keep it short, the same for everyone, and judged the same way. What task would fit your role?",
 cap_mg="Interview task joliyodu bandhamullathaakanam: support jolikku oru paraathi mail-inu marupadi, sales-inu oru cheriya role play, accounts-inu oru cheriya bill kanakku. Cheruthu, ellaavarkkum onnu, ore alavil nokkunnathu. Ningalude jolikku ethu task cherum?")

# new (angle 1 + 3): a sales hire is told to do deliveries too
duo("hxd026", "shop_staff", "B", "courier", "സെയിൽസിന് എടുത്തു.\nഇപ്പോൾ ഡെലിവറിയും", [
 ("A","wide","അരവിന്ദേ, സെയിൽസിന് എടുത്ത പയ്യനോട് ഡെലിവറിയും ചെയ്യാൻ പറഞ്ഞു. അവൻ പോകുന്നെന്ന്."),
 ("V","V","ജയേ, അവൻ സ്വീകരിച്ചത് ലെറ്ററിലെ ജോലിയല്ലേ? പുതിയ ജോലി വേണമെങ്കിൽ ആദ്യം സംസാരിക്ക്."),
 ("A","A","ശരി. സമ്മതിച്ചാൽ ലെറ്ററിലും ആ മാറ്റം എഴുതാം."),
 ("V","wide","റോൾ മാറിയാൽ ലെറ്ററും മാറണം.")],
 "റോൾ മാറിയാൽ\nലെറ്ററും മാറണം", topics.CTA_HIRING, theme="new",
 cap_ml="ഒരു ജോലിക്ക് എടുത്ത ആളെക്കൊണ്ട് പതുക്കെ വേറെ ജോലികളും ചെയ്യിക്കുന്നത് നല്ല സ്റ്റാഫ് പോകാനുള്ള പ്രധാന കാരണമാകാം. പുതിയ ജോലി വേണമെങ്കിൽ ആദ്യം സംസാരിക്കുക; സമ്മതിച്ചാൽ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലും മാറ്റം എഴുതുക. ചെറിയ കട നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Slowly piling other jobs onto someone you hired for one role is a common reason good staff leave. If you need new duties, talk first, and if they agree, write the change into the appointment letter. Send this to someone running a small shop.",
 cap_mg="Oru jolikku eduttha aalekkondu pathukke vere jolikalum cheyyikkunnathu nalla staff pokaanulla pradhaana kaaranamaakaam. Puthiya joli venamenkil aadyam samsaarikkuka; sammathichaal appointment letter-ilum maattam ezhuthuka. Cheriya kada nadathunna oraalkku ayakkoo.")
