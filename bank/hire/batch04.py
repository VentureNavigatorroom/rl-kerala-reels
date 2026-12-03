# hire batch 04 (3 Dec, 16:17 refill): 2 3D reels. CURRICULUM hire angles 3 (appointment letter for relatives too) and 12 (mistakes: offer accepted, no-show). Facts only from topics.FACTS_HIRE.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("hxd017", "shop_staff", "A", "salon", "\"ബന്ധുവല്ലേ,\nലെറ്ററൊന്നും വേണ്ട\"", [
 ("A", "wide", "വിനീതേ, എന്റെ കസിനെ സലൂണിൽ ജോലിക്കെടുത്തു. ബന്ധുവല്ലേ, ലെറ്ററൊന്നും വേണ്ടല്ലോ."),
 ("V", "V", "സോണിയാ, പുതിയ തൊഴിൽ നിയമങ്ങളായ ലേബർ കോഡ് പ്രകാരം ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം. ബന്ധുവും അതിൽ പെടും."),
 ("A", "A", "പക്ഷേ പിണങ്ങിയാൽ കുടുംബത്തിൽ പ്രശ്നമാകും."),
 ("V", "V", "അതുകൊണ്ടാണ് എഴുതേണ്ടത്. ജോലി, ശമ്പളം, സമയം, ലീവ്, നോട്ടീസ്. എഴുതിയതുണ്ടെങ്കിൽ കുടുംബത്തിലെ തർക്കവും കുറയും."),
 ("A", "wide", "ബന്ധം വീട്ടിൽ, ജോലി കടലാസിൽ."),
 ("V", "wide", "ബന്ധുവിനും അതേ ലെറ്റർ.")],
 "ബന്ധം വീട്ടിൽ,\nജോലി കടലാസിൽ", topics.CTA_HIRING, theme="faq",
 cap_ml="ബന്ധുവിനെയോ സുഹൃത്തിനെയോ ജോലിക്കെടുത്താലും ലേബർ കോഡ് (21 നവംബർ 2025 മുതലുള്ള പുതിയ തൊഴിൽ നിയമങ്ങൾ) പ്രകാരം അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം. ജോലി, ശമ്പളം, സമയം, ലീവ്, നോട്ടീസ് എഴുതിയാൽ പിന്നീട് കുടുംബത്തിലും തർക്കം കുറയും. നിങ്ങളുടെ ടീമിൽ ബന്ധുക്കളുണ്ടോ?",
 cap_en="Even when you hire a relative or a friend, the Labour Codes (India's new labour laws in force from 21 Nov 2025) require an appointment letter. Writing down the job, pay, hours, leave and notice also keeps family arguments down later. Do you have relatives on your team?",
 cap_mg="Bandhuvineyo suhruthineyo jolikkeduthaalum Labour Code (21 November 2025 muthalulla puthiya thozhil niyamangal) prakaaram appointment letter venam. Joli, shampalam, samayam, leave, notice ezhuthiyaal pinneedu kudumbathilum tharkkam kurayum. Ningalude team-il bandhukkalundo?")

duo("hxd018", "hiring_mistake", "B", "hotellobby", "ഓഫർ സ്വീകരിച്ചു.\nജോയിനിംഗ് ദിവസം\nആള് വന്നില്ല", [
 ("A", "wide", "ജെയ്സണേ, റിസപ്ഷനിലേക്ക് ഒരാൾ ഓഫർ സ്വീകരിച്ചു. ഇന്ന് ജോയിനിംഗ്. ആള് വന്നില്ല, ഫോണും എടുക്കുന്നില്ല."),
 ("V", "V", "നീതൂ, രണ്ടാമത് നല്ലതായി തോന്നിയ ആളോട് എന്ത് പറഞ്ഞു?"),
 ("A", "A", "ആളെ കിട്ടി എന്ന് പറഞ്ഞ് വിട്ടു."),
 ("V", "V", "ഓഫർ എഴുതി കൊടുക്ക്, ജോയിനിംഗ് തീയതിയോടെ. ഒരാഴ്ച മുമ്പ് വിളിച്ച് ഉറപ്പാക്ക്. അതുവരെ രണ്ടാമത്തെയാളെയും മര്യാദയോടെ അറിയിച്ച് നിർത്ത്."),
 ("A", "wide", "ജോയിൻ ചെയ്യുന്ന ദിവസം വരെ ഹയറിംഗ് തീർന്നിട്ടില്ല."),
 ("V", "wide", "കസേരയിൽ ഇരിക്കും വരെ കാത്തിരിക്ക്.")],
 "കസേരയിൽ ഇരിക്കും വരെ\nഹയറിംഗ് തീർന്നിട്ടില്ല", topics.CTA_HIRING, theme="new",
 cap_ml="ഓഫർ സ്വീകരിച്ച ആൾ ജോയിൻ ചെയ്യാതിരിക്കാം. ഓഫർ എഴുതി കൊടുക്കൂ, ജോയിനിംഗ് തീയതിയോടെ. ഒരാഴ്ച മുമ്പ് വിളിച്ച് ഉറപ്പാക്കൂ. ആൾ ജോയിൻ ചെയ്യും വരെ രണ്ടാമത്തെ നല്ല ആളെയും മര്യാദയോടെ വിവരം അറിയിച്ച് നിർത്തൂ. നിങ്ങൾക്ക് ഇത് സംഭവിച്ചിട്ടുണ്ടോ?",
 cap_en="Someone who accepts an offer may still not turn up. Give the offer in writing with the joining date, call a week before to confirm, and keep your second-best candidate politely informed until the person has actually joined. Has this happened to you?",
 cap_mg="Offer sweekaricha aal join cheyyaathirikkaam. Offer ezhuthi kodukku, joining theeyathiyode. Oraazhcha mumbu vilichu urappaakku. Aal join cheyyum vare randaamatthe nalla aaleyum maryaadayode vivaram ariyichu nirtthu. Ningalkku ithu sambhavichittundo?")
