# Udyam batch 08 (1 Dec): "What is X?" explainers (Udyam, MSME, CGTMSE, priority sector lending, 43B(h)). Facts only from topics.FACTS_UD.
# Never mention a fee; never promise a loan, subsidy or recovery. People, firms, towns and numbers invented.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_UDYAM, CTA_MSME = topics.CTA_UDYAM, topics.CTA_MSME

duo("yd052", "service_unit", "A", "gym", "\"ഉദ്യം ഉണ്ടോ?\"\nഅത് ഒരു ലോൺ\nസ്കീം അല്ലേ?", [
 ("A","wide","ജസ്റ്റിനേ, ഒരു കമ്പനിയുടെ ഫിറ്റ്നസ് കോൺട്രാക്ടിന് ഉദ്യം നമ്പർ ചോദിച്ചു. അത് ലോൺ സ്കീം അല്ലേ?"),
 ("V","V","റിയേ, അല്ല. ഉദ്യം എന്നത് സർക്കാരിന്റെ MSME രജിസ്ട്രേഷൻ ആണ്. ചെറുകിട ബിസിനസ് എന്ന ഔദ്യോഗിക അടയാളം."),
 ("A","A","എങ്ങനെ എടുക്കും? ഓഫീസിൽ പോകണോ?"),
 ("V","wide","ഓൺലൈനായി, ആധാർ വെച്ച്. പാനും, ഉണ്ടെങ്കിൽ GST നമ്പറും. സ്വയം പ്രഖ്യാപനം. പുതുക്കൽ ഇല്ല, പക്ഷേ വിവരം മാറിയാൽ പുതുക്കണം."),
 ("A","A","അപ്പോ ലോൺ അല്ല, ലോണിനും ടെൻഡറിനും സഹായിക്കുന്ന ഒരു അടയാളം."),
 ("V","V","ഉദ്യം വാതിലാണ്, ഉറപ്പല്ല.")],
 "ഉദ്യം = സർക്കാരിന്റെ\nMSME രജിസ്ട്രേഷൻ", CTA_UDYAM, theme="faq",
 cap_ml="ഉദ്യം രജിസ്ട്രേഷൻ: സർക്കാരിന്റെ MSME രജിസ്ട്രേഷൻ. ഓൺലൈൻ, ആധാർ അടിസ്ഥാനം, പാനും ഉണ്ടെങ്കിൽ GSTIN-ഉം, സ്വയം പ്രഖ്യാപനം. പുതുക്കൽ ഇല്ല, വിവരങ്ങൾ മാറിയാൽ അപ്ഡേറ്റ് ചെയ്യണം. ലോൺ ഉറപ്പല്ല. നിങ്ങൾക്ക് ഉദ്യം ഉണ്ടോ?",
 cap_en="Udyam registration is the government's MSME registration: online, Aadhaar-based, with PAN and GSTIN if you have one, by self-declaration. No renewal, but keep details updated. It is not a loan. Do you have one?",
 cap_mg="Udyam registration: sarkkaarinte MSME registration. Online, Aadhaar adisthaanam, PAN-um undenkil GSTIN-um, swayam prakhyaapanam. Puthukkal illa, vivarangal maariyaal update cheyyanam. Loan urappalla. Ningalkku Udyam undo?")

duo("yd053", "manufacturer", "B", "classroom", "\"നമ്മൾ MSME ആണോ?\"\nകുട്ടിയുടെ ചോദ്യം,\nഅച്ഛന് ഉത്തരമില്ല", [
 ("A","wide","ആദർശേ, ക്ലാസിൽ കുട്ടികൾ ചോദിച്ചു, അവരുടെ അച്ഛന്റെ ചെറിയ സോപ്പ് യൂണിറ്റ് MSME ആണോ എന്ന്. MSME എന്നാൽ കൃത്യമായി?"),
 ("V","V","നിമ്മീ, മൈക്രോ, സ്മോൾ, മീഡിയം എന്റർപ്രൈസസ്. സൂക്ഷ്മ, ചെറുകിട, ഇടത്തരം സംരംഭങ്ങൾ."),
 ("A","A","ഏത് വിഭാഗം എന്ന് എങ്ങനെ അറിയും?"),
 ("V","wide","രണ്ട് കാര്യം നോക്കും: മെഷീനിലും മറ്റുമുള്ള നിക്ഷേപം, പിന്നെ ടേൺഓവർ. രണ്ടും ആ വിഭാഗത്തിന്റെ പരിധിക്കുള്ളിൽ വേണം."),
 ("A","A","ഒന്ന് കടന്നാലോ?"),
 ("V","V","ഒന്ന് കടന്നാൽ മതി, അടുത്ത വിഭാഗത്തിലേക്ക് കയറും.")],
 "MSME: നിക്ഷേപവും\nടേൺഓവറും രണ്ടും", CTA_MSME, theme="faq",
 cap_ml="MSME എന്നാൽ മൈക്രോ, സ്മോൾ, മീഡിയം എന്റർപ്രൈസസ്. 1 ഏപ്രിൽ 2025 മുതൽ നിക്ഷേപവും ടേൺഓവറും രണ്ടും ആ വിഭാഗത്തിന്റെ പരിധിക്കുള്ളിൽ വേണം; ഒന്ന് കടന്നാൽ അടുത്ത വിഭാഗം. നിങ്ങളുടെ ബിസിനസ് ഏത് വിഭാഗത്തിൽ?",
 cap_en="MSME means micro, small and medium enterprises. Since 1 April 2025 both investment and turnover must sit within a category's limits; crossing either moves you up. Which category is your business in?",
 cap_mg="MSME ennaal micro, small, medium enterprises. 1 April 2025 muthal nikshepavum turnover-um randum aa vibhaagathinte paridhikkullil venam; onnu kadannaal aduttha vibhaagam. Ningalude business ethu vibhaagathil?")

duo("yd054", "loan_seeker", "A", "hospital", "ബാങ്ക്: \"CGTMSE വഴി\nനോക്കാം\"\nഅത് ആര്?", [
 ("A","wide","ജോസഫേ, ലാബ് വിപുലീകരിക്കാൻ ലോണിന് പോയി. ഈട് ഇല്ല എന്ന് പറഞ്ഞപ്പോൾ മാനേജർ CGTMSE എന്ന് പറഞ്ഞു."),
 ("V","V","ലക്ഷ്മീ, അത് ഈട് ഇല്ലാത്ത ലോണുകൾക്ക് ബാങ്കിന് ഗ്യാരണ്ടി നൽകുന്ന ഒരു ട്രസ്റ്റിന്റെ സ്കീം. മൈക്രോ, സ്മോൾ സംരംഭങ്ങൾക്ക്."),
 ("A","A","അപ്പോ ലോൺ ഉറപ്പായി, അല്ലേ?"),
 ("V","wide","ഇല്ല. ലോൺ കൊടുക്കണോ എന്ന് ബാങ്ക് തന്നെ തീരുമാനിക്കും. ഉദ്യം ഉണ്ടെങ്കിൽ ഇത്തരം സ്കീമുകളിലേക്ക് വഴി തുറക്കാം."),
 ("A","A","ഗ്യാരണ്ടി ബാങ്കിന്, തീരുമാനവും ബാങ്കിന്."),
 ("V","V","ഈട് വേണ്ടെന്ന് പറഞ്ഞാൽ, കണക്ക് വേണ്ടെന്ന് അർത്ഥമില്ല.")],
 "CGTMSE: ഈടില്ലാ\nലോണിന് ബാങ്കിനുള്ള ഗ്യാരണ്ടി", CTA_MSME, theme="faq",
 cap_ml="CGTMSE: ഈട് ഇല്ലാത്ത MSME ലോണുകൾക്ക് ബാങ്കിന് ഗ്യാരണ്ടി നൽകുന്ന ക്രെഡിറ്റ് ഗ്യാരണ്ടി സ്കീം. ഉദ്യം രജിസ്ട്രേഷൻ ഇത്തരം സ്കീമുകൾക്ക് സഹായിക്കും, പക്ഷേ ലോൺ തീരുമാനം ബാങ്കിന്റേതാണ്, ഉറപ്പില്ല. ഈട് ആയിരുന്നോ നിങ്ങളുടെ തടസ്സം?",
 cap_en="CGTMSE is a credit guarantee scheme that backs banks on collateral-free MSME loans. Udyam registration helps you reach such schemes, but the bank decides on the loan; nothing is guaranteed. Was collateral your hurdle?",
 cap_mg="CGTMSE: eedu illaatha MSME loan-ukalkku bank-inu guarantee nalkunna credit guarantee scheme. Udyam registration itharam scheme-ukalkku sahaayikkum, pakshe loan theerumaanam bank-intethaanu, urappilla. Eedu aayirunno ningalude thadassam?")

duo("yd055", "trader_ud", "C", "metro", "\"പ്രയോറിറ്റി\nസെക്ടർ ലെൻഡിംഗ്\"\nകടക്കാർക്കും ഉദ്യം?", [
 ("A","wide","കിരണേ, എന്റെ ഹോൾസെയിൽ പലചരക്ക് കടയ്ക്ക് ഉദ്യം എടുക്കാമോ? ബാങ്കിൽ പ്രയോറിറ്റി സെക്ടർ എന്ന് കേട്ടു."),
 ("V","V","അഞ്ജലീ, എടുക്കാം. റീട്ടെയിൽ, ഹോൾസെയിൽ കച്ചവടക്കാർക്ക് 2021 ജൂലൈ മുതൽ പറ്റും. പക്ഷേ ഒരു കാര്യത്തിന് മാത്രം."),
 ("A","A","എന്ത് കാര്യം?"),
 ("V","wide","പ്രയോറിറ്റി സെക്ടർ ലെൻഡിംഗ്: ബാങ്കുകൾ മുൻഗണനയോടെ നൽകേണ്ട വായ്പ. അതിൽ നീ പെടും. 45 ദിവസ സംരക്ഷണം ഇല്ല."),
 ("A","A","അപ്പോ ബയർ വൈകിയാൽ ആ നിയമം എനിക്കല്ല."),
 ("V","V","കച്ചവടക്കാരന് വായ്പാ വഴി, നിർമ്മാതാവിന് പണ സംരക്ഷണം.")],
 "കച്ചവടക്കാർക്ക് ഉദ്യം:\nവായ്പാ മുൻഗണനയ്ക്ക് മാത്രം", CTA_UDYAM, theme="faq",
 cap_ml="പ്രയോറിറ്റി സെക്ടർ ലെൻഡിംഗ്: ബാങ്കുകൾ മുൻഗണന നൽകേണ്ട മേഖലകൾക്കുള്ള വായ്പ. റീട്ടെയിൽ, ഹോൾസെയിൽ കച്ചവടക്കാർക്ക് 2021 ജൂലൈ മുതൽ ഉദ്യം എടുക്കാം, ഈ ആവശ്യത്തിന് മാത്രം; 45 ദിവസത്തെ പണ സംരക്ഷണം ഇല്ല. ലോൺ ഉറപ്പല്ല. നിങ്ങൾ കച്ചവടക്കാരനോ നിർമ്മാതാവോ?",
 cap_en="Priority sector lending is credit banks must direct to set sectors. Retail and wholesale traders can take Udyam since July 2021, but only for this; they don't get the 45-day payment protection. No loan is guaranteed. Trader or maker?",
 cap_mg="Priority sector lending: bank-ukal munganana nalkenda mekhalakalkkulla vaaypa. Retail, wholesale kachavadakkaarkku 2021 July muthal Udyam edukkaam, ee aavashyathinu maathram; 45 divasathe pana samrakshanam illa. Loan urappalla. Ningal kachavadakkaarano nirmmaathaavo?")

duo("yd056", "supplier_unpaid", "B", "office", "ബയറുടെ CA വിളിച്ചു:\n\"മാർച്ചിന് മുമ്പ്\nനിങ്ങൾക്ക് പണം തരും\"", [
 ("A","wide","രാഹുലേ, നാല് മാസം പിടിച്ചുവെച്ച പേയ്‌മെന്റ് മാർച്ചിന് മുമ്പ് തരാം എന്ന് ബയറുടെ CA വിളിച്ചു. പെട്ടെന്ന് എന്താ ഈ സ്നേഹം?"),
 ("V","V","നേഹേ, നാൽപ്പത്തിമൂന്ന് ബി എച്ച് ആയിരിക്കും. ആദായനികുതി നിയമത്തിലെ ഒരു വകുപ്പ്."),
 ("A","A","അത് എന്ത് പറയുന്നു?"),
 ("V","wide","മൈക്രോ, സ്മോൾ സപ്ലയർക്ക് സമയത്തിന് പണം കൊടുക്കാത്ത ബയർക്ക്, കൊടുക്കുന്നത് വരെ ആ ചെലവ് നികുതിയിൽ കുറയ്ക്കാൻ പറ്റില്ല."),
 ("A","A","അതുകൊണ്ടാണ് ഇപ്പോ ധൃതി."),
 ("V","V","നിന്റെ ഉദ്യം അവരുടെ ടാക്സ് ഫയലിലും ശബ്ദിക്കും.")],
 "വൈകിയ പണം,\nബയറുടെ നികുതി ഇളവ് പോകും", CTA_MSME, theme="faq",
 cap_ml="43B(h): മൈക്രോ, സ്മോൾ സപ്ലയർക്ക് സമയത്തിന് (15 ദിവസം, അല്ലെങ്കിൽ എഴുതി സമ്മതിച്ച 45 ദിവസം വരെ) പണം കൊടുക്കാത്ത ബയർക്ക്, കൊടുക്കുന്നത് വരെ ആ ചെലവിന് ആദായനികുതി ഇളവ് ഇല്ല. പണം തിരിച്ചുകിട്ടൽ ഉറപ്പല്ല. നിങ്ങളുടെ ബയർമാർ ഇത് അറിയുമോ?",
 cap_en="Section 43B(h): a buyer who doesn't pay a micro or small supplier on time (15 days, or the agreed time up to 45 days) loses the income-tax deduction for that cost until they pay. Recovery is not guaranteed. Do your buyers know this?",
 cap_mg="43B(h): micro, small supplier-kku samayathinu (15 divasam, allenkil ezhuthi sammathicha 45 divasam vare) panam kodukkaatha buyer-kku, kodukkunnathu vare aa chelavinu income tax ilavu illa. Panam thirichu kittal urappalla. Ningalude buyer-maar ithu ariyumo?")
