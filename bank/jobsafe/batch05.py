# jobsafe batch 05 (4 Dec, 08:17 refill): day quota 4 3D reels, SHORT format (3 employer / HR side, 1 job seeker). New situations
# for CURRICULUM jobsafe angles 8 (dues in 2 working days), 7 (post-exit non-compete), 2 (50% wage rule), 9 (originals without receipt).
# Facts only from topics.FACTS_JOBSAFE. No blame, no company or person named, never "ഫീസ്", never our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_OFFERCHECK, CTA_PFCHECK = topics.CTA_OFFERCHECK, topics.CTA_PFCHECK

# employer (angle 8): a mechanic resigns mid-month; the owner plans to pay on the usual salary day
duo("jsd015", "employer_fix", "A", "garage", "മെക്കാനിക്ക് ഇന്ന് പോകും.\nബാക്കി കാശ്\nഎന്ന് കൊടുക്കും?", [
 ("A", "wide", "ജിതിനേ, മെക്കാനിക്ക് ഇന്ന് പോകുന്നു. ബാക്കി ശമ്പളം അടുത്ത മാസം ഒന്നിന് കൊടുത്താൽ മതിയോ?"),
 ("V", "V", "ഐശ്വര്യേ, പോരാ. പോകുന്നവർക്ക് ബാക്കി വേതനം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം കൊടുക്കണം."),
 ("A", "A", "ശരി. ഇന്ന് തന്നെ കണക്ക് തീർത്ത് ഒപ്പിട്ട രസീതും വാങ്ങാം."),
 ("V", "wide", "പോകുന്നവരോടുള്ള മര്യാദ, നിൽക്കുന്നവർ കാണും.")],
 "പോകുന്നവരോടുള്ള മര്യാദ,\nനിൽക്കുന്നവർ കാണും", CTA_OFFERCHECK, theme="crm",
 cap_ml="സ്റ്റാഫ് രാജിവെച്ചാൽ ബാക്കി ശമ്പളം അടുത്ത ശമ്പള ദിവസം വരെ വെക്കരുത്. വേതന നിയമം (Code on Wages) പ്രകാരം പോകുന്ന ജോലിക്കാരന്റെ ബാക്കി വേതനം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം കൊടുക്കണം. കണക്ക് എഴുതി, ഒപ്പിട്ട രസീത് വാങ്ങുക. പൊതുവിവരം മാത്രം. നിങ്ങളുടെ അവസാന ശമ്പളം എത്ര ദിവസത്തിൽ കിട്ടി?",
 cap_en="When a staff member resigns, don't hold their pending pay until the next salary day. Under the Code on Wages, wages due to an employee who leaves must be paid within two working days. Write the settlement down and get a signed receipt. General information only. How quickly did you get your last pay?",
 cap_mg="Staff raajivechaal baakki shambalam adutha shambala divasam vare vekkaruthu. Code on Wages prakaaram pokunna jolikkaarante baakki vethanam randu pravrutthi divasathinakam kodukkanam. Kanakku ezhuthi, oppitta raseethu vaanguka. Pothuvivaram maathram. Ningalude avasaana shambalam ethra divasathil kitti?")

# employer (angle 7): a tuition centre owner wants a "no teaching anywhere for 2 years after leaving" line in the letter
duo("jsd016", "bond_clause", "B", "park", "\"പോയാൽ രണ്ട് വർഷം\nവേറെ എവിടെയും\nപഠിപ്പിക്കരുത്\"", [
 ("A", "wide", "അനന്തൂ, ട്യൂഷൻ സെന്ററിലെ ടീച്ചർമാരുടെ ലെറ്ററിൽ ഈ വരി ചേർത്താലോ?"),
 ("V", "V", "ഗായത്രീ, പോയ ശേഷം ജോലി തടയുന്ന വരി ഇന്ത്യയിൽ പൊതുവെ നിലനിൽക്കില്ല."),
 ("A", "A", "അപ്പോൾ നോട്ടുകളും കുട്ടികളുടെ വിവരങ്ങളും രഹസ്യമെന്ന് വ്യക്തമായി എഴുതാം."),
 ("V", "wide", "ആളെ കെട്ടിയിടണ്ട, വിവരം സൂക്ഷിച്ചാൽ മതി.")],
 "ആളെ കെട്ടിയിടണ്ട,\nവിവരം സൂക്ഷിക്കൂ", CTA_OFFERCHECK, theme="faq",
 cap_ml="ജോലി വിട്ട ശേഷം മറ്റൊരിടത്ത് ജോലി ചെയ്യുന്നത് തടയുന്ന വരി (പോസ്റ്റ്-എംപ്ലോയ്മെന്റ് നോൺ-കോംപീറ്റ്) ഇന്ത്യയിൽ പൊതുവെ നിലനിൽക്കില്ല. പകരം രഹസ്യമായി സൂക്ഷിക്കേണ്ട വിവരങ്ങൾ എന്തെന്ന് വ്യക്തമായി എഴുതുക. പൊതുവിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ലെറ്ററിൽ ഇങ്ങനെ ഒരു വരിയുണ്ടോ?",
 cap_en="A clause stopping someone from working elsewhere after they leave (a post-employment non-compete) is generally void in India. Instead, write clearly what information must stay confidential. General information, not legal advice. Does your letter have a line like this?",
 cap_mg="Joli vitta shesham mattoridathu joli cheyyunnathu thadayunna vari (post-employment non-compete) Indiayil pothuve nilanilkkilla. Pakaram rahasyamaayi sookshikkenda vivarangal enthennu vyakthamaayi ezhuthuka. Pothuvivaram maathram, niyamopadeshamalla. Ningalude letter-il ingane oru variyundo?")

# employer (angle 2): a fuel station partner wants to shift pay into allowances to cut PF
duo("jsd017", "employer_fix", "A", "petrolpump", "ബേസിക് കുറച്ചു,\nഅലവൻസ് കൂട്ടി.\nപിഎഫ് കുറയുമോ?", [
 ("A", "wide", "ഷിബൂ, പമ്പിലെ സ്റ്റാഫിന്റെ ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടിയാൽ പിഎഫ് കുറയില്ലേ?"),
 ("V", "V", "സന്തോഷേ, ഇല്ല. അലവൻസ് ശമ്പളത്തിന്റെ പകുതി കടന്നാൽ ആ ഭാഗം വേതനത്തിൽ തിരികെ കൂട്ടും."),
 ("A", "A", "എങ്കിൽ ഇപ്പോഴത്തെ പിരിവ് തന്നെ ലെറ്ററിൽ വ്യക്തമായി എഴുതാം."),
 ("V", "wide", "പേര് മാറ്റിയാൽ കണക്ക് മാറില്ല.")],
 "പേര് മാറ്റിയാൽ\nകണക്ക് മാറില്ല", CTA_PFCHECK, theme="faq",
 cap_ml="പിഎഫ് (പ്രോവിഡന്റ് ഫണ്ട്) കുറയ്ക്കാൻ ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടുന്നത് ലേബർ കോഡുകൾക്ക് ശേഷം (21 നവംബർ 2025 മുതൽ) ഫലിക്കില്ല: അലവൻസുകൾ ശമ്പളത്തിന്റെ 50% കടന്നാൽ കൂടിയ ഭാഗം വേതനത്തിൽ തിരികെ കൂട്ടും. ശമ്പളത്തിന്റെ പിരിവ് ലെറ്ററിൽ വ്യക്തമായി എഴുതുക. നിങ്ങളുടെ സാലറി സ്ലിപ്പിൽ ബേസിക് എത്ര ശതമാനം?",
 cap_en="Cutting basic pay and raising allowances to reduce PF (provident fund) no longer works after the Labour Codes (from 21 Nov 2025): allowances above 50% of pay are added back to wages. Write the pay split clearly in the letter. What share of your salary slip is basic?",
 cap_mg="PF (provident fund) kuraykkaan basic kurachu allowance koottunnathu Labour Code-ukalkku shesham (21 November 2025 muthal) phalikkilla: allowance-ukal shambalathinte 50% kadannaal koodiya bhaagam vethanathil thirike koottum. Shambalathinte pirivu letter-il vyakthamaayi ezhuthuka. Ningalude salary slip-il basic ethra shathamaanam?")

# job seeker (angle 9): a nursing candidate is told to hand over original certificates for two years
duo("jsd018", "job_seeker", "B", "hospital", "\"ഒറിജിനൽ സർട്ടിഫിക്കറ്റ്\nഇവിടെ വെക്കണം\"", [
 ("A", "wide", "ജോസഫ് ചേട്ടാ, പുതിയ ജോലിക്ക് ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് ഏൽപ്പിക്കാൻ പറയുന്നു. രസീതില്ല."),
 ("V", "V", "ലക്ഷ്മീ, ഒപ്പിട്ട രസീതില്ലാതെ കൊടുക്കരുത്. എന്തിന്, എത്ര കാലം എന്നും എഴുതി വാങ്ങ്."),
 ("A", "A", "കോപ്പികൾ എന്റെ കയ്യിലും വെക്കാം."),
 ("V", "wide", "രസീതില്ലാത്ത ഒറിജിനൽ, തിരിച്ചുകിട്ടാത്ത ഒറിജിനൽ.")],
 "രസീതില്ലെങ്കിൽ\nഒറിജിനൽ കൊടുക്കരുത്", CTA_OFFERCHECK, theme="faq",
 cap_ml="ജോലിക്ക് ചേരുമ്പോൾ ഒറിജിനൽ സർട്ടിഫിക്കറ്റുകൾ ഒപ്പിട്ട രസീതില്ലാതെ കൊടുക്കരുത്; എന്തിന്, എത്ര കാലം എന്ന് എഴുതി വാങ്ങുക, കോപ്പികൾ കയ്യിൽ വെക്കുക. തൊഴിലുടമകൾക്ക്: പരിശോധിച്ച് തിരികെ കൊടുത്ത് കോപ്പി സൂക്ഷിക്കുന്നതാണ് വിശ്വാസം. ജോലി തേടുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="When you join a job, don't hand over original certificates without a signed receipt; get in writing why they are kept and for how long, and keep copies yourself. For employers: check, return and keep copies; that builds trust. Send this to someone looking for a job.",
 cap_mg="Jolikku cherumbol original certificate-ukal oppitta raseethillaathe kodukkaruthu; enthinu, ethra kaalam ennu ezhuthi vaanguka, copy-kal kayyil vekkuka. Thozhiludamakalkku: parishodhichu thirike koduthu copy sookshikkunnathaanu vishwaasam. Joli thedunna oraalkku ayakkoo.")
