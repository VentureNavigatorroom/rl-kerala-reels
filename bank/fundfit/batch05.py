# fundfit batch 05 (4 Dec, 08:17 refill, helper A): SHORT 3D reels (4 dialogue lines), sub-angles not yet used:
# CURRICULUM fundfit angle 6 (CGTMSE: no third-party guarantor; "What is SIDBI?" explainer), angle 3 (an investor's
# no is not a verdict on a profitable shop), angle 7 (the investor's side: joining a partnership means sharing liability).
# Facts only from topics.FACTS_FUNDFIT. Never promise a loan, sanction, subsidy, rate or investor; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CF, CW = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

duo('ffd022', 'profitable_shop', 'A', 'bank', 'അളിയൻ ജാമ്യം\nനിൽക്കില്ല.\nലോൺ പോയോ?', [
 ('V', 'V', 'ശ്രുതീ, പ്രസ്സിന്റെ ലോണിന് അളിയൻ ജാമ്യം നിൽക്കുമെന്ന് കരുതി. അവൻ പിന്മാറി.'),
 ('A', 'A', 'മനോജേ, സി.ജി.ടി.എം.എസ്.ഇ ചോദിച്ചോ? ചെറുകിട യൂണിറ്റുകൾക്ക് സർക്കാർ ക്രെഡിറ്റ് ഗ്യാരന്റി.'),
 ('V', 'V', 'അതിൽ ജാമ്യക്കാരൻ വേണ്ടേ?'),
 ('A', 'wide', 'യോഗ്യതയുള്ള യൂണിറ്റിന് ഈടും ജാമ്യക്കാരനും ഇല്ലാതെ ലോൺ കൊടുക്കാം. തീരുമാനം ബാങ്കിന്റേത്.')],
 'ജാമ്യക്കാരനില്ലെങ്കിലും\nബാങ്കിനോട് ചോദിക്കാം', CF, theme='faq',
 cap_ml='ലോണിന് ജാമ്യം നിൽക്കാൻ ആരുമില്ലെങ്കിൽ വഴി അടഞ്ഞു എന്നല്ല. സി.ജി.ടി.എം.എസ്.ഇ (മൈക്രോ, ചെറുകിട സംരംഭങ്ങൾക്കുള്ള സർക്കാർ ക്രെഡിറ്റ് ഗ്യാരന്റി പദ്ധതി) വഴി അംഗമായ ബാങ്കുകൾക്ക് യോഗ്യതയുള്ള യൂണിറ്റുകൾക്ക് ഈടും മൂന്നാമതൊരാളുടെ ജാമ്യവും ഇല്ലാതെ ലോൺ നൽകാം. ലോൺ കൊടുക്കണോ എന്നത് ബാങ്കിന്റെ തീരുമാനം. നിങ്ങളുടെ ബാങ്കിനോട് ഇത് ചോദിച്ചോ?',
 cap_en="His brother-in-law backed out of standing guarantor for the loan. Under CGTMSE (the government's credit guarantee for micro and small enterprises), member banks can lend to eligible units without collateral or a third-party guarantee. Whether to lend is still the bank's decision. Have you asked your bank about it?",
 cap_mg='Loan-inu jaamyam nilkkaan aarumillenkil vazhi adanju ennalla. CGTMSE (micro, cherukida samrambhangalkkulla sarkkaar credit guarantee padhathi) vazhi angamaaya bank-ukalkku yogyathayulla unit-ukalkku eedum moonnaamathoraalude jaamyavum illaathe loan nalkaam. Loan kodukkano ennathu bank-inte theerumaanam. Ningalude bankinodu ithu chodiccho?')

duo('ffd023', 'profitable_shop', 'B', 'cafe', 'ലാഭമുള്ള കഫേ.\nഎന്നിട്ടും ഇൻവെസ്റ്റർ "ഇല്ല"', [
 ('V', 'V', 'ആൽവിനേ, ഇൻവെസ്റ്റർ ഇല്ല എന്ന് പറഞ്ഞു. എന്റെ കഫേ നല്ല ലാഭത്തിലാണ്, എന്നിട്ടും!'),
 ('A', 'A', 'റോഷനേ, അവർ തേടുന്നത് പല മടങ്ങ് വളരുന്ന ബിസിനസും, പിന്നീട് പണം തിരിച്ചെടുക്കാനുള്ള വഴിയും.'),
 ('V', 'V', 'അപ്പോ എന്റെ കഫേ മോശമാണോ?'),
 ('A', 'wide', 'ഒരിക്കലുമല്ല. നന്നായി നടക്കുന്ന ഒരു കഫേയ്ക്ക് പലപ്പോഴും ലോൺ ആണ് ചേരുക.')],
 'ഇൻവെസ്റ്ററുടെ ഇല്ല,\nകഫേയുടെ തോൽവിയല്ല', CF, theme='faq',
 cap_ml='ലാഭമുള്ള കഫേയ്ക്ക് ഇൻവെസ്റ്റർ ഇല്ല പറഞ്ഞാൽ അത് ബിസിനസ് മോശമാണെന്നല്ല. ഇക്വിറ്റി ഇൻവെസ്റ്റർമാർ സാധാരണ തേടുന്നത് പല മടങ്ങ് വളരാവുന്ന ബിസിനസും എക്സിറ്റും (പിന്നീട് അവരുടെ പണം തിരിച്ചെടുക്കാനുള്ള വഴി). നന്നായി നടക്കുന്ന ഒറ്റ സ്ഥാപനത്തിന് പലപ്പോഴും ലോൺ ആണ് ചേരുക; ലോൺ അനുവദിക്കുന്നത് ബാങ്കിന്റെ തീരുമാനം. നിങ്ങളുടെ ബിസിനസ് ഏത് തരം?',
 cap_en="A profitable café, and the investor still said no. That's not a verdict on the café: equity investors usually look for businesses that can grow many times over and give them an exit (a way to get their money back later). A single well-run café often suits a loan better, and approval is the bank's decision. Which kind is yours?",
 cap_mg='Laabhamulla cafe-kku investor illa paranjaal athu business moshamaanennalla. Equity investor-maar saadhaarana thedunnathu pala madangu valaraavunna business-um exit-um (pinneedu avarude panam thiricchedukkaanulla vazhi). Nannaayi nadakkunna otta sthaapanatthinu palappozhum loan aanu cheruka; loan anuvadikkunnathu bank-inte theerumaanam. Ningalude business ethu tharam?')

duo('ffd024', 'partnership_raise', 'A', 'textile', 'പണം മാത്രം ഇടാൻ വന്നു.\nബാധ്യതയും കിട്ടി?', [
 ('A', 'A', 'പ്രകാശേ, ഞങ്ങളുടേത് പാർട്ണർഷിപ്പാ, ഷെയറില്ല. പണം ഇട്ട് പാർട്ണറായി ചേർന്നാൽ മതി.'),
 ('V', 'V', 'രമ്യേ, പാർട്ണറായാൽ കടയുടെ ബാധ്യതയും എന്റേതാകില്ലേ? ഞാൻ പണം ഇടാൻ മാത്രമാ വന്നത്.'),
 ('A', 'A', 'അതെ, ബാധ്യത പങ്കിടും. അല്ലെങ്കിൽ ആദ്യം എൽ.എൽ.പിയോ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയോ ആക്കണം.'),
 ('V', 'wide', 'ഏത് വഴിയായാലും എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം വേണം. ആദ്യം അവരോട് ചോദിക്ക്.')],
 'പാർട്ണർഷിപ്പിൽ പണത്തോടൊപ്പം\nബാധ്യതയും', CF, theme='faq',
 cap_ml='പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിൽ ഷെയറില്ല: പണം ഇടുന്നയാൾ പാർട്ണറായി ചേർന്നാൽ സ്ഥാപനത്തിന്റെ ബാധ്യതയും പങ്കിടും. അല്ലെങ്കിൽ ആദ്യം സ്ഥാപനം എൽ.എൽ.പി (ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ്) അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആക്കണം. ഏത് വഴിയിലും എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം പ്രധാനം. പാർട്ണർഷിപ്പിൽ പണം ഇടാൻ ആലോചിക്കുന്ന ഒരാൾക്ക് അയക്കൂ.',
 cap_en="He came to put money in and was told to join as a partner. A partnership firm has no shares: an investor who joins as a partner shares the firm's liability, or the business first becomes an LLP (limited liability partnership) or a private limited company. Either way, every partner's consent matters. Send this to someone thinking of investing in a partnership.",
 cap_mg='Partnership sthaapanatthil share-illa: panam idunnayaal partner-aayi chernnaal sthaapanatthinte baadhyathayum pankidum. Allenkil aadyam sthaapanam LLP (limited liability partnership) allenkil private limited company aakkanam. Ethu vazhiyilum ella partner-maarudeyum sammatham pradhaanam. Partnership-il panam idaan aalochikkunna oraalkku ayakku.')

duo('ffd025', 'returnee_expand', 'B', 'veranda', '"സിഡ്ബിയിൽ നേരിട്ട്\nപോണം" എന്ന് കേട്ടു', [
 ('V', 'V', 'ശാന്തേ, ഈടില്ലാത്ത ലോണിന് സിഡ്ബിയിൽ നേരിട്ട് പോണമെന്ന് ഒരാൾ പറഞ്ഞു. അത് എവിടെയാ?'),
 ('A', 'A', 'ബാലേട്ടാ, സിഡ്ബി ചെറുകിട വ്യവസായ വികസന ബാങ്ക്. ഗ്യാരന്റി പദ്ധതി അവരുടേത് കൂടിയാ.'),
 ('V', 'V', 'അപ്പോ ലോൺ ആര് തരും?'),
 ('A', 'wide', 'പദ്ധതിയിൽ അംഗമായ ബാങ്കുകൾ. നമ്മുടെ ബാങ്കിൽ ചോദിക്കാം; തീരുമാനം അവരുടേത്.')],
 'ഗ്യാരന്റി പിന്നിൽ,\nലോൺ നിങ്ങളുടെ ബാങ്കിൽ', CF, theme='new',
 cap_ml='സിഡ്ബി (സ്മോൾ ഇൻഡസ്ട്രീസ് ഡെവലപ്മെന്റ് ബാങ്ക് ഓഫ് ഇന്ത്യ) ചെറുകിട വ്യവസായങ്ങൾക്കുള്ള വികസന ബാങ്കാണ്. സി.ജി.ടി.എം.എസ്.ഇ (ഈടില്ലാത്ത ലോണിനുള്ള ക്രെഡിറ്റ് ഗ്യാരന്റി പദ്ധതി) എം.എസ്.എം.ഇ (മൈക്രോ, ചെറുകിട, ഇടത്തരം സംരംഭങ്ങൾ) മന്ത്രാലയവും സിഡ്ബിയും ചേർന്നതാണ്; ലോൺ നൽകുന്നത് പദ്ധതിയിൽ അംഗമായ ബാങ്കുകളും ധനസ്ഥാപനങ്ങളും, തീരുമാനവും അവരുടേത്. നിങ്ങളുടെ ബാങ്ക് അംഗമാണോ എന്ന് ചോദിച്ചോ?',
 cap_en="Told to go to SIDBI in person for a collateral-free loan? SIDBI (Small Industries Development Bank of India) is a development bank for small industries; the CGTMSE credit guarantee is run by the MSME (micro, small and medium enterprises) ministry and SIDBI, but the loans come from member banks and lenders, who also decide. Have you asked whether your bank is a member?",
 cap_mg='SIDBI (Small Industries Development Bank of India) cherukida vyavasaayangalkkulla vikasana bank-aanu. CGTMSE (eedillaattha loan-inulla credit guarantee padhathi) MSME manthraalayavum SIDBI-yum chernnathaanu; loan nalkunnathu padhathiyil angamaaya bank-ukalum dhanasthaapanangalum, theerumaanavum avarudethu. Ningalude bank angamaano ennu chodiccho?')
