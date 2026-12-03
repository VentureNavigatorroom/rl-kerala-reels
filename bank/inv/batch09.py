# Investor batch 09 (3 Dec, 08:17 IST run, second session). Glossary explainers for inv terms. Invented names, sectors and towns.
# Facts only from topics.FACTS_INV. No amounts beyond statutory ones, no company values, no promises, no investment advice.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_INVEST, CTA_TERMSHEET, CTA_FUNDING = topics.CTA_INVEST, topics.CTA_TERMSHEET, topics.CTA_FUNDING

# Explainer: What is an SSA? (vs SHA) -> SSA = buying the new shares; SHA = living together after
duo("vd052", "founder_raising", "A", "office", "\"SSA-യും SHA-യും\nഒന്നല്ലേ?\nഒരക്ഷരമല്ലേ മാറ്റം\"", [
 ("A","wide","രാഹുൽ, ഇൻവെസ്റ്റർ SSA-യും SHA-യും രണ്ടും അയച്ചു. ഒരക്ഷരം മാത്രമല്ലേ വ്യത്യാസം? ഒന്ന് മതിയല്ലോ."),
 ("V","V","നേഹ, SSA എന്നാൽ ഷെയർ സബ്സ്ക്രിപ്ഷൻ എഗ്രിമെന്റ്. പുതിയ ഷെയർ വാങ്ങുന്ന ഇടപാട്: എത്ര ഷെയർ, എത്ര പണം, എപ്പോൾ."),
 ("A","A","അപ്പോ SHA?"),
 ("V","wide","SHA, ഷെയർഹോൾഡേഴ്സ് എഗ്രിമെന്റ്. പണം വന്ന ശേഷം എല്ലാവരും ഒരുമിച്ച് എങ്ങനെ പോകും എന്ന നിയമം: ബോർഡ്, ഷെയർ കൈമാറ്റം."),
 ("A","A","ഒന്ന് കല്യാണം, മറ്റേത് കുടുംബജീവിതം."),
 ("V","wide","SSA വാങ്ങൽ, SHA ഒരുമിച്ചുള്ള ജീവിതം.")],
 "SSA വാങ്ങൽ,\nSHA ഒരുമിച്ചുള്ള ജീവിതം", CTA_TERMSHEET, theme="faq",
 cap_ml="SSA-യും SHA-യും ഒന്നാണെന്ന് കരുതിയോ? SSA (ഷെയർ സബ്സ്ക്രിപ്ഷൻ എഗ്രിമെന്റ്) പുതിയ ഷെയർ വാങ്ങുന്ന ഇടപാടാണ്; SHA (ഷെയർഹോൾഡേഴ്സ് എഗ്രിമെന്റ്) അതിനു ശേഷം ഷെയർഹോൾഡർമാരുടെ അവകാശങ്ങളും നിയമങ്ങളും. ക്രമം: ടേം ഷീറ്റ്, SSA, SHA. നിങ്ങളുടെ കയ്യിൽ ഏതൊക്കെയുണ്ട്?",
 cap_en="Think SSA and SHA are the same? The SSA (share subscription agreement) is the deal to buy new shares; the SHA (shareholders' agreement) sets everyone's rights afterwards. The order: term sheet, SSA, SHA. Which ones do you have?",
 cap_mg="SSA-yum SHA-yum onnaanennu karuthiyo? SSA (share subscription agreement) puthiya share vaangunna idapaadu aanu; SHA (shareholders' agreement) athinu shesham shareholders-nte avakaashangalum niyamangalum. Kramam: term sheet, SSA, SHA. Ningalude kayyil ethokkeyund?")

# Explainer: What is PAS-4? -> the private placement offer letter, before any money
duo("vd053", "founder_raising", "B", "library", "ഇൻവെസ്റ്റർ ചോദിച്ചു:\n\"PAS-4 എവിടെ?\"\nഫൗണ്ടർ: \"അതെന്താ?\"", [
 ("A","wide","അനൂപ്, അമ്മാവന്റെ സുഹൃത്ത് ഇൻവെസ്റ്റ് ചെയ്യാം എന്ന് പറഞ്ഞു. അവർ ചോദിക്കുന്നു PAS-4 എവിടെയെന്ന്."),
 ("V","V","ഗ്രീഷ്മ, PAS-4 പ്രൈവറ്റ് പ്ലേസ്മെന്റിന്റെ ഓഫർ ലെറ്റർ. ആരെ, എത്ര ഷെയറിന്, ഏത് നിരക്കിൽ ക്ഷണിക്കുന്നു എന്ന് എഴുതിയ കത്ത്."),
 ("A","A","ആദ്യം പണം വാങ്ങി, കത്ത് പിന്നെ അയക്കാമോ?"),
 ("V","wide","ഇല്ല. ആദ്യം സ്പെഷ്യൽ റെസലൂഷൻ, പിന്നെ PAS-4, അതിനു ശേഷം മാത്രം ഇൻവെസ്റ്ററുടെ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന് പണം."),
 ("A","A","അപ്പോ ക്ഷണക്കത്ത് ഇല്ലാതെ സദ്യ ഇല്ല."),
 ("V","wide","കത്ത് ആദ്യം, പണം പിന്നെ.")],
 "കത്ത് ആദ്യം,\nപണം പിന്നെ", CTA_FUNDING, theme="faq",
 cap_ml="PAS-4 എന്താണെന്ന് അറിയാമോ? പ്രൈവറ്റ് പ്ലേസ്മെന്റിൽ (തിരഞ്ഞെടുത്ത ആളുകൾക്ക് പുതിയ ഷെയർ നൽകൽ) സ്പെഷ്യൽ റെസലൂഷൻ കഴിഞ്ഞ് അയക്കുന്ന ഓഫർ ലെറ്ററാണ് PAS-4; പണം അതിനു ശേഷം, ഇൻവെസ്റ്ററുടെ സ്വന്തം ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് മാത്രം. നിങ്ങൾ ഏത് ഘട്ടത്തിലാ?",
 cap_en="Know what PAS-4 is? In a private placement (issuing new shares to chosen people), PAS-4 is the offer letter sent after the special resolution; the money comes only after it, and only from the investor's own bank account. Which step are you at?",
 cap_mg="PAS-4 enthaanennu ariyaamo? Private placement-il (therenjedutha aalukalkku puthiya share nalkal) special resolution kazhinju ayakkunna offer letter aanu PAS-4; paisa athinu shesham, investor-ude swantham bank account-il ninnu maathram. Ningal ethu ghattathila?")

# Explainer: non-repatriation basis -> treated as domestic, no FC-GPR
duo("vd054", "nri_investor", "A", "gulfoffice", "\"ഗൾഫിൽ നിന്നുള്ള പണം,\nഅപ്പോ RBI ഫോം\nനിർബന്ധം അല്ലേ?\"", [
 ("A","wide","ആസിഫ്, ഷാർജയിലുള്ള ഞാൻ അനിയന്റെ ടൂർ കമ്പനിയിൽ ഇടുന്നു. ലാഭം നാട്ടിൽ തന്നെ മതി. എന്നാലും RBI ഫോം വേണോ?"),
 ("V","V","ഷഹാന, അത് നോൺ-റിപാട്രിയേഷൻ അടിസ്ഥാനം. പണം വിദേശത്തേക്ക് തിരിച്ചുകൊണ്ടുപോകില്ല എന്ന രീതി."),
 ("A","A","അതിൽ എന്താ മാറ്റം?"),
 ("V","wide","അങ്ങനെയുള്ള NRI നിക്ഷേപം നാട്ടിലെ നിക്ഷേപം പോലെ കണക്കാക്കും. FC-GPR വേണ്ട. ഷെയർ, കരാർ, ഫയലിംഗ് പതിവുപോലെ വേണം."),
 ("A","A","പ്രവാസി ആയാലും പണം നാട്ടിൽ നിന്നാൽ നാട്ടുകാരി."),
 ("V","wide","പണം എവിടെ നിൽക്കും, അതാ രീതി തീരുമാനിക്കുന്നത്.")],
 "പണം എവിടെ നിൽക്കും,\nഅതാ രീതി", CTA_INVEST, theme="faq",
 cap_ml="പ്രവാസി നിക്ഷേപത്തിന് എപ്പോഴും RBI ഫോം വേണോ? നോൺ-റിപാട്രിയേഷൻ അടിസ്ഥാനത്തിലുള്ള (പണം വിദേശത്തേക്ക് തിരിച്ചു കൊണ്ടുപോകാത്ത) NRI നിക്ഷേപം നാട്ടിലെ നിക്ഷേപം പോലെ; FC-GPR വേണ്ട. ഷെയർ, കരാർ, ഫയലിംഗ് പതിവുപോലെ. നിങ്ങളുടെ നിക്ഷേപകൻ ഏത് രീതി?",
 cap_en="Does every NRI investment need an RBI form? NRI investment on a non-repatriation basis (money not taken back abroad) is treated as domestic, so no FC-GPR. Shares, agreement and filings are still needed as usual. Which basis is your investor on?",
 cap_mg="Pravaasi nikshepathinu eppozhum RBI form veno? Non-repatriation basis-il ulla (paisa videshathekku thirichu kondupokaatha) NRI nikshepam naattile nikshepam pole; FC-GPR venda. Share, karaar, filing pathivupole. Ningalude investor ethu reethi?")

# Myth: angel tax still scares off a small angel -> abolished for all investors from FY 2024-25
duo("vd055", "founder_raising", "C", "veranda", "\"എന്റെ പണം ഇട്ടാൽ\nഏഞ്ചൽ ടാക്സ് വരും\"\nറിട്ടയേർഡ് മാഷ് പിന്മാറി", [
 ("A","wide","ബാലേട്ടാ, മാഷ് ചക്ക ചിപ്സ് യൂണിറ്റിൽ ഇടാൻ റെഡിയായിരുന്നു. ഏഞ്ചൽ ടാക്സ് പേടിച്ച് പിന്മാറി."),
 ("V","V","ശാന്തേ, ഏഞ്ചൽ ടാക്സ് എന്നാൽ ഷെയർ ന്യായമൂല്യത്തേക്കാൾ കൂടിയ നിരക്കിൽ വിറ്റാൽ കമ്പനിക്ക് വന്നിരുന്ന നികുതി."),
 ("A","A","ഇപ്പോഴും ഉണ്ടോ?"),
 ("V","wide","2024-25 സാമ്പത്തിക വർഷം മുതൽ എല്ലാ നിക്ഷേപകർക്കും അത് നിർത്തലാക്കി. പക്ഷേ ഷെയർ, കരാർ, ഫയലിംഗ് ഒക്കെ വേണം."),
 ("A","A","അപ്പോ പേടി പഴയ പത്രത്തിലെ വാർത്ത."),
 ("V","wide","പഴയ പേടി, പുതിയ നിയമം നോക്കി മാറ്റണം.")],
 "പഴയ പേടി,\nപുതിയ നിയമം നോക്കി", CTA_INVEST, theme="faq",
 cap_ml="ഏഞ്ചൽ ടാക്സ് പേടിച്ച് നിക്ഷേപകൻ പിന്മാറിയോ? ഏഞ്ചൽ ടാക്സ് (ന്യായമൂല്യത്തിലും കൂടിയ നിരക്കിൽ ഷെയർ നൽകിയാൽ വന്നിരുന്ന നികുതി) 2024-25 സാമ്പത്തിക വർഷം മുതൽ എല്ലാ നിക്ഷേപകർക്കും നിർത്തലാക്കി. ഷെയർ, കരാർ, ഫയലിംഗ് പതിവുപോലെ വേണം. നിങ്ങൾ ഇത് കേട്ടിരുന്നോ?",
 cap_en="Did an angel back out over angel tax? Angel tax (a tax when shares were issued above fair value) was abolished for all investors from FY 2024-25. Shares, agreement and filings are still needed. Had you heard?",
 cap_mg="Angel tax pedichu investor pinmaariyo? Angel tax (nyaayamoolyathilum koodiya nirakkil share nalkiyaal vannirunna nikuthi) 2024-25 financial year muthal ella investors-num nirthalaakki. Share, karaar, filing pathivupole venam. Ningal ithu kettirunno?")

# Explainer: founder vesting in the SHA -> shares earned over time, written into the AoA too
duo("vd056", "founder_raising", "A", "rooftop", "ഇൻവെസ്റ്റർ:\n\"ഫൗണ്ടർ വെസ്റ്റിംഗ് വേണം\"\nഫൗണ്ടർ: \"എന്നെ സംശയമാണോ?\"", [
 ("A","wide","ശ്യാം, ഇൻവെസ്റ്റർ SHA-യിൽ ഫൗണ്ടർ വെസ്റ്റിംഗ് ചോദിക്കുന്നു. എന്റെ സ്വന്തം ഷെയർ ആണ്, എന്നെ സംശയമാണോ?"),
 ("V","V","ആര്യ, വെസ്റ്റിംഗ് എന്നാൽ ഷെയർ ഒരുമിച്ചല്ല, കാലക്രമേണ ഉറപ്പാകുന്ന രീതി. നടുവഴിക്ക് പോയാൽ ബാക്കി തിരിച്ചു."),
 ("A","A","അതിൽ എനിക്ക് എന്താ ഗുണം?"),
 ("V","wide","കോ-ഫൗണ്ടർ രണ്ടാം മാസം പോയാൽ വലിയ ഓഹരി കൊണ്ടുപോകില്ല. SHA-യിൽ മാത്രം പോരാ, ആർട്ടിക്കിൾസിലും എഴുതണം."),
 ("A","A","അപ്പോ ഇത് സംശയമല്ല, എല്ലാർക്കും ഒരു വേലി."),
 ("V","wide","വെസ്റ്റിംഗ് സംശയമല്ല, സുരക്ഷയാ.")],
 "വെസ്റ്റിംഗ് സംശയമല്ല,\nസുരക്ഷയാ", CTA_INVEST, theme="faq",
 cap_ml="ഇൻവെസ്റ്റർ ഫൗണ്ടർ വെസ്റ്റിംഗ് ചോദിച്ചപ്പോൾ അപമാനം തോന്നിയോ? വെസ്റ്റിംഗ് (ഷെയർ കാലക്രമേണ ഉറപ്പാകുന്ന രീതി) ഒരാൾ നേരത്തെ വിട്ടുപോയാൽ എല്ലാവരെയും സംരക്ഷിക്കും. SHA-യിലെ ഈ അവകാശം കമ്പനിയെ കെട്ടണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിലും എഴുതണം. നിങ്ങളുടെ ടീമിൽ വെസ്റ്റിംഗ് ഉണ്ടോ?",
 cap_en="Felt insulted when the investor asked for founder vesting? Vesting (shares becoming yours over time) protects everyone if someone leaves early. For this SHA right to bind the company, it must also go into the Articles of Association. Does your team have vesting?",
 cap_mg="Investor founder vesting chodichappol apamaanam thonniyo? Vesting (share kaalakramena urappaakunna reethi) oraal nerathe vittupoyaal ellaavareyum samrakshikkum. SHA-yile ee avakaasham company-ye kettanamenkil Articles of Association-ilum ezhuthanam. Ningalude team-il vesting undo?")
