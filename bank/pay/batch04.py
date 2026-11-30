# pay batch 04 (30 Nov, 12:17 slot): 3D duo reels, curriculum angles 3, 4, 6, 7 (explainers first). Facts only from topics.FACTS_PAY.
# Never promise an incentive; inspections and disputes go to a labour-law professional. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ESIC, CTA_PAYROLL = topics.CTA_ESIC, topics.CTA_PAYROLL

# new (explainer): "What is ESIC?" a hospital receptionist sees ESI on her slip
duo("pyd010", "ten_staff", "B", "hospital", "സ്ലിപ്പിൽ 'ESI'\nഎന്ന് ഒരു കട്ടിംഗ്.\nഅതെന്താ?", [
 ("A","wide","ജോസഫ് സാറേ, ഈ മാസം സ്ലിപ്പിൽ ESI എന്ന് ഒരു ചെറിയ കട്ടിംഗ്. അതെന്താ?"),
 ("V","V","ലക്ഷ്മീ, ESIC, അതായത് എംപ്ലോയീസ് സ്റ്റേറ്റ് ഇൻഷുറൻസ്. ജോലിക്കാർക്കുള്ള ഇൻഷുറൻസ് പദ്ധതിയാ."),
 ("A","A","എല്ലാ സ്ഥാപനത്തിലും ഉണ്ടോ?"),
 ("V","V","10-ഓ അതിൽ കൂടുതലോ ജോലിക്കാരുള്ളിടത്ത്. മാസം 21,000 രൂപ വരെ ശമ്പളമുള്ളവർക്ക്. നിന്റെ ഭാഗം 0.75%, ഞങ്ങളുടേത് 3.25%."),
 ("A","wide","ആശുപത്രിയിൽ ജോലി ചെയ്യുന്ന എനിക്കും ഒരു ഇൻഷുറൻസ്.")],
 "ESIC: ജോലിക്കാർക്കുള്ള\nഇൻഷുറൻസ്, 10+ സ്റ്റാഫ്", CTA_ESIC, theme="new",
 cap_ml="ESIC എന്താണ്? എംപ്ലോയീസ് സ്റ്റേറ്റ് ഇൻഷുറൻസ് കോർപ്പറേഷൻ: ജോലിക്കാർക്കുള്ള ഇൻഷുറൻസ് പദ്ധതി. 10-ഓ അതിൽ കൂടുതലോ ജോലിക്കാരുള്ള സ്ഥാപനങ്ങളിൽ, മാസം 21,000 രൂപ വരെ ശമ്പളമുള്ളവർക്ക്. ജോലിക്കാരന്റെ ഭാഗം 0.75%, തൊഴിലുടമയുടേത് 3.25%. നിങ്ങളുടെ സ്ലിപ്പിൽ ESI ഉണ്ടോ?",
 cap_en="What is ESIC? The Employees' State Insurance Corporation: an insurance scheme for workers in establishments with 10 or more employees, for wages up to 21,000 rupees a month. The employee pays 0.75% and the employer 3.25%. Is ESI on your slip?",
 cap_mg="ESIC enthaanu? Employees' State Insurance Corporation: jolikkaarkkulla insurance padhathi. 10-o athil kooduthalo jolikkaarulla sthaapanangalil, maasam 21,000 rupees vare shambalamullavarkku. Jolikkaarante bhaagam 0.75%, thozhiludamayudethu 3.25%. Ningalude slip-il ESI undo?")

# faq (explainer): "What is EPF?" a bank clerk's cousin starts a small firm and hears "PF"
duo("pyd011", "twenty_staff", "B", "bank", "\"PF എടുക്കണം\"\nഎന്ന് അക്കൗണ്ടന്റ്.\nPF എന്നാൽ?", [
 ("V","wide","ശ്രുതീ, ഓഫീസിൽ ഇപ്പോ 22 പേരായി. അക്കൗണ്ടന്റ് PF എടുക്കണം എന്ന് പറയുന്നു. സത്യത്തിൽ PF എന്നാൽ എന്താ?"),
 ("A","A","മനോജേ, EPF, എംപ്ലോയീസ് പ്രൊവിഡന്റ് ഫണ്ട്. സ്റ്റാഫിന്റെ ഭാവിക്ക് ശമ്പളത്തിൽ നിന്നും നിന്നിൽ നിന്നും മാസം മാറ്റിവെക്കുന്ന തുക."),
 ("V","V","ആർക്കൊക്കെ ബാധകം?"),
 ("A","A","20-ഓ അതിൽ കൂടുതലോ ജോലിക്കാരുള്ളിടത്ത്. 2026 സെപ്റ്റംബർ 17 മുതൽ ശമ്പള പരിധി മാസം 25,000 രൂപ."),
 ("V","wide","22 പേർക്കും ഒരു സമ്പാദ്യപ്പെട്ടി. ഞാൻ വൈകിയോ എന്ന് ഇന്ന് തന്നെ നോക്കണം.")],
 "EPF: 20+ സ്റ്റാഫ്,\nപരിധി 25,000", CTA_PAYROLL, theme="faq",
 cap_ml="EPF എന്താണ്? എംപ്ലോയീസ് പ്രൊവിഡന്റ് ഫണ്ട്: ജോലിക്കാരുടെ ഭാവിക്കായി എല്ലാ മാസവും ശമ്പളത്തിൽ നിന്നും തൊഴിലുടമയിൽ നിന്നും തുക മാറ്റിവെക്കുന്ന ഫണ്ട്. 20-ഓ അതിൽ കൂടുതലോ ജോലിക്കാരുള്ള സ്ഥാപനങ്ങൾക്ക്; ശമ്പള പരിധി 2026 സെപ്റ്റംബർ 17 മുതൽ മാസം 25,000 രൂപ. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര പേരുണ്ട്?",
 cap_en="What is EPF? The Employees' Provident Fund: money set aside every month from the salary and from the employer for the employee's future. It applies to establishments with 20 or more employees; the wage ceiling is 25,000 rupees a month from 17 Sep 2026. How many staff do you have?",
 cap_mg="EPF enthaanu? Employees' Provident Fund: jolikkaarude bhaavikkaayi ella maasavum shambalathil ninnum thozhiludamayil ninnum thuka maattivekkunna fund. 20-o athil kooduthalo jolikkaarulla sthaapanangalkku; shambala paridhi 2026 September 17 muthal maasam 25,000 rupees. Ningalude sthaapanathil ethra perundu?")

# new (explainer): "What is PM-VBRY?" a cafe owner hears about government help for new hires
duo("pyd012", "new_hires_incentive", "B", "cafe", "പുതിയ സ്റ്റാഫിന്\nസർക്കാർ പൈസ?\nPM-VBRY എന്താ?", [
 ("V","wide","ആൽവിനേ, പുതിയ സ്റ്റാഫിനെ എടുത്താൽ സർക്കാർ പൈസ തരും എന്ന് കേട്ടു. PM-VBRY എന്ന്. അതെന്താ?"),
 ("A","A","റോഷാ, 2025 ഓഗസ്റ്റ് 1 മുതലുള്ള കേന്ദ്ര പദ്ധതി. EPFO-യിൽ രജിസ്റ്റർ ചെയ്ത തൊഴിലുടമകൾക്ക് അധികം എടുക്കുന്ന സ്റ്റാഫിന്."),
 ("V","V","എത്ര കിട്ടും? എല്ലാവർക്കും കിട്ടുമോ?"),
 ("A","A","ഓരോ അധിക സ്റ്റാഫിനും മാസം 3,000 രൂപ വരെ, 2 വർഷം. സ്റ്റാഫ് 6 മാസമെങ്കിലും നിൽക്കണം, വേറെ നിബന്ധനകളും ഉണ്ട്."),
 ("V","wide","'വരെ' എന്ന വാക്കും നിബന്ധനകളും ആദ്യം വായിക്കണം.")],
 "PM-VBRY: 3,000 'വരെ',\nനിബന്ധനകളോടെ", CTA_PAYROLL, theme="new",
 cap_ml="PM-VBRY എന്താണ്? 2025 ഓഗസ്റ്റ് 1 മുതലുള്ള കേന്ദ്ര തൊഴിൽ പ്രോത്സാഹന പദ്ധതി: EPFO-യിൽ (പ്രൊവിഡന്റ് ഫണ്ട് ഓഫീസ്) രജിസ്റ്റർ ചെയ്ത തൊഴിലുടമകൾക്ക് ഓരോ അധിക സ്റ്റാഫിനും മാസം 3,000 രൂപ വരെ, 2 വർഷത്തേക്ക്. തുക ശമ്പള നിരക്ക് നോക്കി മാറും, സ്റ്റാഫ് 6+ മാസം നിൽക്കണം, കുറഞ്ഞ എണ്ണം പുതിയ നിയമനങ്ങളും വേണം. നിങ്ങൾ EPFO-യിൽ രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ?",
 cap_en="What is PM-VBRY? A central hiring incentive from 1 Aug 2025: EPFO-registered employers (EPFO is the provident fund office) can get up to 3,000 rupees a month per additional employee for 2 years, subject to conditions: the amount depends on the wage slab, the employee stays 6+ months, and a minimum number of new hires. Are you registered with EPFO?",
 cap_mg="PM-VBRY enthaanu? 2025 August 1 muthalulla kendra thozhil prolsaahana padhathi: EPFO-yil (provident fund office) register cheytha thozhiludamakalkku oro adhika staff-inum maasam 3,000 rupees vare, 2 varshathekku. Thuka shambala nirakku nokki maarum, staff 6+ maasam nilkkanam, kuranja ennam puthiya niyamanangalum venam. Ningal EPFO-yil register cheythittundo?")

# faq: a textile shop's senior salesman earns above 21,000 and asks why ESI stopped for him
duo("pyd013", "ten_staff", "B", "textile", "\"എന്റെ ESI\nകട്ടിംഗ് നിന്നു.\nഎന്നെ ഒഴിവാക്കിയോ?\"", [
 ("V","wide","രമ്യേ, ശമ്പളം കൂട്ടിയ മാസം മുതൽ എന്റെ സ്ലിപ്പിൽ ESI കട്ടിംഗ് ഇല്ല. എന്നെ മാത്രം ഒഴിവാക്കിയോ?"),
 ("A","A","പ്രകാശേട്ടാ, ESIC-ക്ക് ഒരു ശമ്പള പരിധിയുണ്ട്, മാസം 21,000 രൂപ. ചേട്ടന്റെ പുതിയ ശമ്പളം അതിന് മുകളിലല്ലേ?"),
 ("V","V","അതെ. അപ്പോ അത് പരിധി കടന്നതുകൊണ്ടാ?"),
 ("A","A","അതെ. ഏത് മാസം മുതൽ എന്നത് കോൺട്രിബ്യൂഷൻ കാലയളവ് നോക്കിയാ, ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച്. ടീമിനോട് ഉറപ്പാക്കാം."),
 ("V","wide","ശമ്പളം കൂടി, കട്ടിംഗ് കുറഞ്ഞു. രണ്ടും ഒരേ കാരണം.")],
 "ESIC ശമ്പള പരിധി:\nമാസം 21,000", CTA_ESIC, theme="faq",
 cap_ml="ശമ്പളം കൂടിയപ്പോൾ ESI കട്ടിംഗ് നിന്നോ? ESIC (ജോലിക്കാർക്കുള്ള ഇൻഷുറൻസ്) ശമ്പള പരിധി മാസം 21,000 രൂപയാണ്. എന്ന് മുതൽ മാറും എന്നത് കോൺട്രിബ്യൂഷൻ കാലയളവ് (ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച്) നോക്കി അറിയുന്നവരോട് ഉറപ്പാക്കുക. നിങ്ങളുടെ ശമ്പളം പരിധിക്ക് അടുത്താണോ?",
 cap_en="ESI deduction stopped after a raise? The ESIC (workers' insurance) wage ceiling is 21,000 rupees a month. When the change applies depends on the contribution periods (Apr-Sep, Oct-Mar), so confirm with someone who knows. Is your salary near the ceiling?",
 cap_mg="Shambalam koodiyappol ESI cutting ninno? ESIC (jolikkaarkkulla insurance) shambala paridhi maasam 21,000 rupees aanu. Ennu muthal maarum ennathu contribution kaalayalavu (April-September, October-March) nokki ariyunnavarodu urappaakkuka. Ningalude shambalam paridhikku aduthaano?")

# crm (invented): a mobile-shop owner counts on PM-VBRY but was never registered with EPFO
duo("pyd014", "new_hires_incentive", "B", "mobileshop", "മൂന്ന് പേരെ എടുത്തു.\nPM-VBRY കിട്ടും എന്ന്\nകണക്കും കൂട്ടി", [
 ("V","wide","ഹന്നേ, മൂന്ന് പുതിയ സെയിൽസ് സ്റ്റാഫിനെ എടുത്തു. PM-VBRY കിട്ടും എന്ന് കണക്കാക്കിയാ ശമ്പളം ഉറപ്പിച്ചത്."),
 ("A","A","ഫഹദേ, നമ്മുടെ കട EPFO-യിൽ രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ? പദ്ധതി EPFO-യിൽ രജിസ്റ്റർ ചെയ്ത തൊഴിലുടമകൾക്കാ."),
 ("V","V","ഇല്ല. 20 പേർ ആകാത്തതുകൊണ്ട് PF എടുത്തിട്ടില്ല."),
 ("A","A","എങ്കിൽ ആ കണക്ക് മാറ്റിവെക്ക്. ശമ്പളം കടയുടെ വരുമാനം നോക്കി ഉറപ്പിക്ക്. ഇൻസെന്റീവ് ഉറപ്പില്ലാത്ത ബോണസ് പോലെയാ."),
 ("V","wide","ഫോൺ വിൽക്കുന്നതിന് മുമ്പ് സ്റ്റോക്ക് നോക്കണം. സ്കീമിന് മുമ്പ് യോഗ്യത നോക്കണം.")],
 "ആദ്യം EPFO രജിസ്ട്രേഷൻ,\nപിന്നെ PM-VBRY കണക്ക്", CTA_PAYROLL, theme="crm",
 cap_ml="PM-VBRY ഇൻസെന്റീവ് കണക്കാക്കി ശമ്പളം ഉറപ്പിച്ചോ? പദ്ധതി EPFO-യിൽ (പ്രൊവിഡന്റ് ഫണ്ട് ഓഫീസ്) രജിസ്റ്റർ ചെയ്ത തൊഴിലുടമകൾക്കാണ്, വേറെ നിബന്ധനകളോടെ. ഉറപ്പില്ലാത്ത ഇൻസെന്റീവ് വെച്ചല്ല, ബിസിനസിന്റെ വരുമാനം വെച്ച് ശമ്പളം പ്ലാൻ ചെയ്യുക. നിങ്ങളുടെ സ്ഥാപനം EPFO-യിൽ ഉണ്ടോ?",
 cap_en="Fixed salaries counting on the PM-VBRY incentive? It is for EPFO-registered employers (EPFO is the provident fund office), with other conditions too. Plan pay on the business's income, not on an incentive that isn't certain. Is your firm registered with EPFO?",
 cap_mg="PM-VBRY incentive kanakkaakki shambalam urappicho? Padhathi EPFO-yil (provident fund office) register cheytha thozhiludamakalkkaanu, vere nibandhanakalode. Urappillaatha incentive vechalla, business-inte varumaanam vechu shambalam plan cheyyuka. Ningalude sthaapanam EPFO-yil undo?")
