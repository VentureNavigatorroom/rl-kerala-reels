# fundfit batch 03 (2 Dec, 00:17 slot): 3D explainers + mistakes. CURRICULUM fundfit angles 1, 3, 5, 6, 7, 8, 9, 12 (deeper). Facts only from topics.FACTS_FUNDFIT. Never promise a loan, sanction, subsidy, rate or investor.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CF, CW = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

# explainer: collateral
duo('ffd012', 'profitable_shop', 'A', 'office', 'ബാങ്ക് ചോദിച്ചു:\n"കൊളാറ്ററൽ\nഉണ്ടോ?"', [
 ('V', 'V', 'സൗമ്യേ, ബാങ്ക് കൊളാറ്ററൽ ഉണ്ടോ എന്ന് ചോദിച്ചു. എന്താ അത്?'),
 ('A', 'A', 'ഹരീ, ലോൺ തിരിച്ചടച്ചില്ലെങ്കിൽ ബാങ്കിന് എടുക്കാവുന്ന ഈട്. വീടോ സ്ഥലമോ പോലെ.'),
 ('V', 'V', 'എനിക്ക് ഈട് വെക്കാൻ ഒന്നുമില്ല.'),
 ('A', 'A', 'സി.ജി.ടി.എം.എസ്.ഇ എന്ന സർക്കാർ ഗ്യാരന്റിയിൽ യോഗ്യതയുള്ള യൂണിറ്റുകൾക്ക് ഈട് ഇല്ലാതെ ലോൺ കിട്ടാം. തീരുമാനം ബാങ്കിന്റേത്.'),
 ('V', 'wide', 'ഈട് ഇല്ലെന്ന് കരുതി വാതിൽ അടയ്ക്കണ്ട.'),
 ('A', 'wide', 'ആദ്യം ചോദിച്ചു നോക്ക്.')],
 'ഈട് ഇല്ലെങ്കിലും\nചോദിച്ചു നോക്ക്', CF, theme='faq',
 cap_ml='കൊളാറ്ററൽ എന്നാൽ ലോണിന് വെക്കുന്ന ഈട്. സി.ജി.ടി.എം.എസ്.ഇ (സർക്കാർ പിന്തുണയുള്ള ക്രെഡിറ്റ് ഗ്യാരന്റി) വഴി യോഗ്യതയുള്ള മൈക്രോ, ചെറുകിട യൂണിറ്റുകൾക്ക് ഈട് ഇല്ലാതെ ലോൺ നൽകാൻ ബാങ്കുകൾക്ക് കഴിയും; അനുമതി ബാങ്കിന്റെ തീരുമാനമാണ്. നിങ്ങൾ ഇത് ബാങ്കിനോട് ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en="Collateral is security you pledge for a loan. Under CGTMSE, a government-backed credit guarantee, member banks can give eligible micro and small units loans without collateral; approval is still the bank's decision. Have you asked your bank?",
 cap_mg='Collateral ennaal loan-nu vekkunna eedu. CGTMSE (sarkkaar pinthunayulla credit guarantee) vazhi yogyathayulla micro, cherukida unit-ukalkku eedu illaathe loan nalkaan bank-ukalkku kazhiyum; anumathi bank-inte theerumaanamaanu. Ningal ithu bank-inodu chodichittundo?')

# explainer: investor exit
duo('ffd013', 'profitable_shop', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\n"എന്റെ എക്സിറ്റ്\nഎങ്ങനെ?"', [
 ('A', 'wide', 'ജോസേ, ഇൻവെസ്റ്റർ ചോദിച്ചു: എന്റെ എക്സിറ്റ് എങ്ങനെ? എനിക്ക് മനസ്സിലായില്ല.'),
 ('V', 'V', 'റീനാ, ഇൻവെസ്റ്റർ പണം തിരിച്ചെടുക്കുന്ന വഴിയാണ് എക്സിറ്റ്. പിന്നീടുള്ള റൗണ്ടിൽ ഷെയർ വിൽക്കൽ, കമ്പനി വിൽപ്പന, ലിസ്റ്റിംഗ്.'),
 ('A', 'A', 'എന്റെ ഒരു ഹോം സ്റ്റേക്ക് അതൊന്നും ഇല്ല.'),
 ('V', 'V', 'അപ്പോൾ ഇൻവെസ്റ്റർ ചേരില്ല. ലാഭമുള്ള ഒറ്റ ബിസിനസിന് ലോൺ ആയിരിക്കാം കൂടുതൽ ചേരുന്നത്.'),
 ('A', 'wide', 'എക്സിറ്റ് ഇല്ലെങ്കിൽ ഇൻവെസ്റ്ററും ഇല്ല.'),
 ('V', 'wide', 'അതാണ് കണക്ക്.')],
 'എക്സിറ്റ് ഇല്ലെങ്കിൽ\nഇൻവെസ്റ്ററും ഇല്ല', CF, theme='faq',
 cap_ml='എക്സിറ്റ് എന്നാൽ ഇൻവെസ്റ്റർ പണം തിരിച്ചെടുക്കുന്ന വഴി: പിന്നീടുള്ള റൗണ്ടിൽ ഷെയർ വിൽക്കൽ, കമ്പനി വിൽപ്പന, ലിസ്റ്റിംഗ്. പല മടങ്ങ് വളരാനും എക്സിറ്റിനും സാധ്യതയില്ലാത്ത ഒറ്റ ബിസിനസിന് ലോൺ കൂടുതൽ ചേരാം. നിങ്ങളുടെ ബിസിനസ് ഏതാണ്?',
 cap_en="Exit is how an investor gets money back later: selling shares in a later round, a sale of the company or a listing. A single business without that path may suit a loan better. Which kind is yours?",
 cap_mg='Exit ennaal investor panam thiricheddukkunna vazhi: pinneedulla round-il share vilkkal, company vilppana, listing. Pala madangu valaraanum exit-num saadhyathayillaattha otta business-nu loan kooduthal cheraam. Ningalude business ethaanu?')

# explainer: cash discount
duo('ffd014', 'stock_credit', 'A', 'library', '"ഇപ്പോൾ അടച്ചാൽ\nകിഴിവ്" എന്ന്\nസപ്ലയർ', [
 ('V', 'V', 'അമ്പിളീ, സപ്ലയർ പറഞ്ഞു: ഇപ്പോൾ പണം തന്നാൽ കിഴിവ്, 60 ദിവസം കഴിഞ്ഞ് തന്നാൽ കിഴിവില്ല.'),
 ('A', 'A', 'ഷിബൂ, നേരത്തെ അടച്ചാലുള്ള കിഴിവ്. കടം എടുക്കുമ്പോൾ ആ കിഴിവ് നഷ്ടമാകുന്നു.'),
 ('V', 'V', 'അപ്പോൾ ആ കടത്തിനും ഒരു ചെലവുണ്ട്.'),
 ('A', 'A', 'അതെ. ആ നഷ്ടം ഒരു വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന്റെ പലിശയുമായി താരതമ്യം ചെയ്ത് നോക്ക്.'),
 ('V', 'wide', 'സൗജന്യ കടം എന്നൊന്നില്ല.'),
 ('A', 'wide', 'കണക്ക് നോക്കിയാൽ കാണാം.')],
 'സൗജന്യ കടം\nഎന്നൊന്നില്ല', CW, theme='faq',
 cap_ml='നേരത്തെ പണം നൽകിയാൽ സപ്ലയർ തരുന്ന കിഴിവ്. കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ആ കിഴിവ് നഷ്ടമാകും. അത് ഒരു വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന്റെ പലിശയുമായി താരതമ്യം ചെയ്യുക. നിങ്ങളുടെ സപ്ലയർ കിഴിവ് തരാറുണ്ടോ?',
 cap_en="Many suppliers give a small saving for paying early. Buying stock on credit means losing it. Compare that loss with the interest on a working-capital loan. Does your supplier offer one?",
 cap_mg='Nerathe panam nalkiyaal supplier tharunna kizhivu. Kadamaayi stock edukkumbol aa kizhivu nashtamaakum. Athu oru working capital loan-inte palishayumaayi thaaratamyam cheyyuka. Ningalude supplier kizhivu tharaarundo?')

# explainer: LLP before an investor
duo('ffd015', 'partnership_raise', 'B', 'classroom', 'ഇൻവെസ്റ്റർ പറഞ്ഞു:\n"ആദ്യം\nഎൽഎൽപി ആക്കൂ"', [
 ('A', 'wide', 'ബിനോയ്, ഇൻവെസ്റ്റർ പറഞ്ഞു: ആദ്യം എൽഎൽപി ആക്കൂ, അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ്. ഞങ്ങൾ പാർട്ണർഷിപ്പ് ഫേം ആണ്.'),
 ('V', 'V', 'ശാലിനീ, പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയർ ഇല്ല. ഇൻവെസ്റ്റർ ചേരാൻ പാർട്ണർ ആകണം, ബാധ്യതയും പങ്കിടണം.'),
 ('A', 'A', 'എൽഎൽപി എന്നാൽ എന്താ?'),
 ('V', 'V', 'ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ്: പാർട്ണർമാരുടെ വ്യക്തിപരമായ ബാധ്യത പരിമിതം. പക്ഷേ ഷെയർ വേണമെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ്.'),
 ('A', 'wide', 'ആദ്യം ഘടന, പിന്നെ ഇൻവെസ്റ്റർ.'),
 ('V', 'wide', 'എല്ലാ പാർട്ണർമാരുടെയും സമ്മതത്തോടെ.')],
 'ആദ്യം ഘടന,\nപിന്നെ ഇൻവെസ്റ്റർ', CF, theme='faq',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയർ ഇല്ല: ഇൻവെസ്റ്റർ പാർട്ണർ ആയി ബാധ്യത പങ്കിടണം, അല്ലെങ്കിൽ ബിസിനസ് ആദ്യം എൽഎൽപി (പാർട്ണർമാരുടെ ബാധ്യത പരിമിതമായ പാർട്ണർഷിപ്പ്) അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് ആകണം. എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം പ്രധാനം. നിങ്ങളുടെ ബിസിനസ് ഏത് തരത്തിലാണ്?',
 cap_en="A partnership firm has no shares: an investor must join as a partner and share liability, or the business first becomes an LLP (limited liability partnership) or a private limited company. Every partner's consent matters. What form is your business?",
 cap_mg='Partnership firm-nu share illa: investor partner aayi baadhyatha pankidanam, allenkil business aadyam LLP (partner-maarude baadhyatha parimithamaaya partnership) allenkil private limited aakanam. Ella partner-maarudeyum sammatham pradhaanam. Ningalude business ethu roopathilaanu?')

# explainer: IEC for direct import
duo('ffd016', 'stock_credit', 'A', 'metro', 'ചൈനയിൽ നിന്ന്\nനേരിട്ട് സ്റ്റോക്ക്.\nലാഭം ഉറപ്പ്?', [
 ('V', 'V', 'അഞ്ജനേ, ഡീലറിൽ നിന്ന് വാങ്ങാതെ ചൈനയിൽ നിന്ന് നേരിട്ട് സ്റ്റോക്ക് വരുത്തിയാൽ ലാഭം ഉറപ്പല്ലേ?'),
 ('A', 'A', 'റിജോ, ആദ്യം ഐ.ഇ.സി വേണം: ഇറക്കുമതിക്കും കയറ്റുമതിക്കും വേണ്ട ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്.'),
 ('V', 'V', 'പിന്നെ?'),
 ('A', 'A', 'കസ്റ്റംസ് ഡ്യൂട്ടി, ഉൽപ്പന്നത്തിന്റെ നിയമങ്ങൾ. ഇതെല്ലാം കൂട്ടിയ ശേഷമുള്ള ചെലവ് ഡീലറുടേതുമായി താരതമ്യം ചെയ്യ്.'),
 ('V', 'wide', 'മുഴുവൻ ചെലവ് കണ്ടിട്ട് തീരുമാനം.'),
 ('A', 'wide', 'അതാണ് ശരി.')],
 'മുഴുവൻ ചെലവ്\nകണ്ടിട്ട് തീരുമാനം', CW, theme='faq',
 cap_ml='നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ ഐ.ഇ.സി (ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്) വേണം; കസ്റ്റംസ് ഡ്യൂട്ടിയും ഉൽപ്പന്ന നിയമങ്ങളും വരും. എല്ലാം കൂട്ടിയ ചെലവ് ഡീലറിൽ നിന്നുള്ളതുമായി താരതമ്യം ചെയ്ത് തീരുമാനിക്കുക. നിങ്ങൾ ഇറക്കുമതി ആലോചിക്കുന്നുണ്ടോ?',
 cap_en='Importing stock directly needs an IEC (Import Export Code) and brings customs duty and product rules. Compare the full landed cost with buying from a dealer before you decide. Are you thinking of importing?',
 cap_mg='Nerittu irakkumathi cheyyaan IEC (Import Export Code) venam; customs duty-um ulpanna niyamangalum varum. Ellaam koottiya chelavu dealer-il ninnullathumaayi thaaratamyam cheythu theerumaanikkuka. Ningal irakkumathi aalochikkunnundo?')

# mistake: equity to avoid EMI
duo('ffd017', 'profitable_shop', 'B', 'gym', '"ഇ.എം.ഐ വേണ്ട,\nപാർട്ണറെ\nചേർക്കാം"', [
 ('A', 'wide', 'ദീപൂ, ലോണിന്റെ ഇ.എം.ഐ പേടിയാണ്. പണം ഇട്ട് ഒരാളെ പാർട്ണർ ആക്കിയാൽ മാസം തോറും അടവില്ല.'),
 ('V', 'V', 'നിമ്മീ, ഇ.എം.ഐ എന്നാൽ മാസ തവണ. ലോൺ അടച്ചു കഴിഞ്ഞാൽ തീരും.'),
 ('A', 'A', 'പാർട്ണർക്ക് കൊടുക്കുന്നതോ?'),
 ('V', 'V', 'ലാഭത്തിന്റെ പങ്ക് എല്ലാ വർഷവും, അവർ ഉള്ളിടത്തോളം. കട നന്നായി ഓടിയാൽ അത് പലിശയേക്കാൾ കൂടാം.'),
 ('A', 'wide', 'ഇ.എം.ഐ തീരും, പങ്ക് തീരില്ല.'),
 ('V', 'wide', 'രണ്ടും കണക്കിട്ട് നോക്ക്.')],
 'ഇ.എം.ഐ തീരും,\nപങ്ക് തീരില്ല', CF, theme='faq',
 cap_ml='ഇ.എം.ഐ (ലോണിന്റെ മാസ തവണ) ലോൺ അടച്ചു തീർന്നാൽ അവസാനിക്കും. പാർട്ണർക്കോ ഇൻവെസ്റ്റർക്കോ കൊടുക്കുന്ന ലാഭവിഹിതം അവർ ഉള്ളിടത്തോളം തുടരും. ലാഭമുള്ള ബിസിനസിൽ അത് പലിശയേക്കാൾ കൂടാം. രണ്ടും കണക്കിട്ട് നോക്കിയിട്ടുണ്ടോ?',
 cap_en="An EMI (monthly loan instalment) ends once the loan is repaid. A profit share to a partner or investor goes on as long as they hold it, and in a profitable business it can cost more than interest. Have you compared both?",
 cap_mg='EMI (loan-inte maasa thavana) loan adachu theernnaal avasaanikkum. Partner-kko investor-kko kodukkunna laabhavihitham avar ullidatholam thudarum. Laabhamulla business-il athu palishayekkaal koodaam. Randum kanakkittu nokkiyittundo?')

# explainer: PMEGP mainly for new units
duo('ffd018', 'returnee_expand', 'A', 'hospital', 'പി.എം.ഇ.ജി.പി\nഎന്ന് കേട്ടു.\nഅത് എന്താ?', [
 ('V', 'V', 'ആതിരേ, ബന്ധു പറഞ്ഞു പി.എം.ഇ.ജി.പി എടുക്കാൻ. അത് എന്താ?'),
 ('A', 'A', 'മനോജേ, പ്രധാനമന്ത്രിയുടെ തൊഴിൽ പദ്ധതി: സബ്സിഡിയോടുകൂടിയ ലോൺ പദ്ധതി, പ്രധാനമായും പുതിയ യൂണിറ്റുകൾക്ക്.'),
 ('V', 'V', 'എന്റെ ഇപ്പോഴുള്ള ഫാർമസി വലുതാക്കാൻ പറ്റുമോ?'),
 ('A', 'A', 'അതിന് മുമ്പ് യോഗ്യത ഉറപ്പാക്ക്. പദ്ധതി ഉറപ്പിച്ച് പ്ലാൻ ചെയ്യരുത്; അനുമതി ബാങ്കിന്റേതാണ്.'),
 ('V', 'wide', 'ആദ്യം യോഗ്യത, പിന്നെ പ്ലാൻ.'),
 ('A', 'wide', 'അതെ.')],
 'ആദ്യം യോഗ്യത,\nപിന്നെ പ്ലാൻ', CF, theme='faq',
 cap_ml='പി.എം.ഇ.ജി.പി (പ്രധാനമന്ത്രിയുടെ തൊഴിൽ സൃഷ്ടി പദ്ധതി) പ്രധാനമായും പുതിയ യൂണിറ്റുകൾക്കുള്ള സബ്സിഡിയോടുകൂടിയ ലോൺ പദ്ധതിയാണ്. നിലവിലുള്ള ബിസിനസ് വലുതാക്കാൻ ഇത് ഉറപ്പിച്ച് പ്ലാൻ ചെയ്യും മുമ്പ് യോഗ്യത പരിശോധിക്കുക. നിങ്ങളുടേത് പുതിയ യൂണിറ്റാണോ?',
 cap_en="PMEGP (Prime Minister's Employment Generation Programme) is a loan-with-subsidy scheme mainly for new units. Check eligibility before planning an expansion on it. Is yours a new unit?",
 cap_mg='PMEGP (Pradhaanamanthriyude thozhil srushti paddhathi) pradhaanamaayum puthiya unit-ukalkkulla subsidy-odukoodiya loan paddhathiyaanu. Nilavilulla business valuthaakkaan ithu urappichu plan cheyyum mumbu yogyatha parishodhikkuka. Ningaludethu puthiya unit aano?')

# mistake: rate looks high so equity
duo('ffd019', 'profitable_shop', 'B', 'beach', 'പലിശ കൂടുതലാണ്.\nഅതുകൊണ്ട്\nഇൻവെസ്റ്റർ മതി', [
 ('A', 'wide', 'അരവിന്ദേ, പലിശ കേട്ടപ്പോൾ പേടിച്ചു. ഇൻവെസ്റ്റർക്ക് 30% കൊടുക്കാം എന്ന് വെച്ചു.'),
 ('V', 'V', 'ഗീതൂ, നിന്റെ കഫേയുടെ വർഷ ലാഭത്തിന്റെ 30% എത്രയാ? അത് എല്ലാ വർഷവും പോകും.'),
 ('A', 'A', 'ഒരു വർഷത്തെ പലിശയേക്കാൾ കൂടുതലാണ്!'),
 ('V', 'V', 'അതാണ്. റേറ്റ് മാത്രം നോക്കരുത്, രണ്ടിന്റെയും ആകെ ചെലവ് താരതമ്യം ചെയ്യ്.'),
 ('A', 'wide', 'റേറ്റല്ല, ആകെ ചെലവ്.'),
 ('V', 'wide', 'അതാണ് ചോദിക്കേണ്ടത്.')],
 'റേറ്റല്ല,\nആകെ ചെലവ്', CF, theme='faq',
 cap_ml='പലിശ നിരക്ക് കൂടുതലാണെന്ന് തോന്നി ഇക്വിറ്റി കൊടുക്കുന്നത് ഒരു സാധാരണ തെറ്റാണ്. വർഷ ലാഭത്തിൽ നിന്ന് കൊടുക്കേണ്ട പങ്ക് എല്ലാ വർഷവും തുടരും; ലോണിന്റെ പലിശ അടച്ചു കഴിഞ്ഞാൽ തീരും. രണ്ടിന്റെയും ആകെ ചെലവ് താരതമ്യം ചെയ്തിട്ടുണ്ടോ?',
 cap_en="Giving equity because the interest rate looks high is a common mistake. A share of yearly profit goes on every year; loan interest ends once it's repaid. Have you compared the total cost of both?",
 cap_mg='Palisha nirakku kooduthalaanennu thonni equity kodukkunnathu oru saadhaarana thettaanu. Varsha laabhathil ninnu kodukkenda panku ella varshavum thudarum; loan-inte palisha adachu kazhinjaal theerum. Randinteyum aake chelavu thaaratamyam cheythittundo?')
