# fundfit batch 04 (3 Dec, 19:17 slot): CURRICULUM fundfit angles 11 (season stock = working capital, not equity) and 6 (CGTMSE ceiling). Facts only from topics.FACTS_FUNDFIT. Never promise a loan, sanction, subsidy, rate or investor.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CF, CW = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

duo('ffd020', 'stock_credit', 'A', 'home', 'ഓണത്തിന് മുമ്പ്\nസ്റ്റോക്കിന് പണം.\nകടയുടെ ഷെയർ കൊടുക്കണോ?', [
 ('V', 'V', 'ലക്ഷ്മീ, ഓണത്തിന് മുമ്പ് തുണിക്കടയിൽ ഇരട്ടി സ്റ്റോക്ക് വേണം. ഒരു സുഹൃത്ത് ഷെയറിന് പണം തരാമെന്ന്.'),
 ('A', 'A', 'ഹരീ, ആ പണം എത്ര മാസത്തേക്കാണ്?'),
 ('V', 'V', 'സീസൺ കഴിഞ്ഞാൽ സ്റ്റോക്ക് വിറ്റ് തീരും. മൂന്നോ നാലോ മാസം.'),
 ('A', 'A', 'അതിന് ക്യാഷ് ക്രെഡിറ്റ് പോലുള്ള വർക്കിംഗ് ക്യാപിറ്റൽ ലിമിറ്റ് നോക്ക്. ഷെയർ കൊടുത്താൽ ലാഭത്തിന്റെ പങ്ക് എന്നും പോകും.'),
 ('V', 'wide', 'സീസണിന്റെ ആവശ്യത്തിന് എന്നേക്കുമുള്ള പങ്ക് വേണ്ട.'),
 ('A', 'wide', 'കുറച്ചു മാസത്തെ ആവശ്യം, കുറച്ചു മാസത്തെ പണം.')],
 'കുറച്ചു മാസത്തെ ആവശ്യം,\nകുറച്ചു മാസത്തെ പണം', CW,
 cap_ml='സീസൺ സ്റ്റോക്ക് പോലെ കുറച്ചു മാസത്തെ ആവശ്യത്തിന് ബിസിനസിന്റെ ഷെയർ കൊടുക്കും മുമ്പ് ക്യാഷ് ക്രെഡിറ്റ്, ഓവർഡ്രാഫ്റ്റ് പോലുള്ള വർക്കിംഗ് ക്യാപിറ്റൽ ലിമിറ്റ് (ദൈനംദിന നടത്തിപ്പിനുള്ള ബാങ്ക് സൗകര്യം) നോക്കുക. ഷെയർ കൊടുത്താൽ ലാഭത്തിന്റെ പങ്ക് എന്നും പോകും. നിങ്ങളുടെ സീസൺ ഏതാണ്?',
 cap_en='For a few months of need, like festival-season stock, look at a working-capital limit such as cash credit or overdraft before giving away a share of the business. Equity takes a share of profit for as long as the investor holds it. What is your busy season?',
 cap_mg='Season stock pole kuracchu maasatthe aavashyatthinu business-inte share kodukkum mumbu cash credit, overdraft polulla working capital limit nokkuka. Share koduthaal laabhatthinte panku ennum pokum. Ningalude season ethaanu?')

duo('ffd021', 'profitable_shop', 'B', 'library', '"ഈടില്ലാത്ത ലോൺ\nചെറിയ തുകയ്ക്ക്\nമാത്രം" എന്ന് കേട്ടു', [
 ('A', 'A', 'ദീപക്കേ, ഫാക്ടറി മെഷീന് വലിയ ലോൺ വേണം. ഈടില്ലാത്ത ലോൺ ചെറിയ തുകയ്ക്ക് മാത്രമെന്ന് ഒരാൾ പറഞ്ഞു.'),
 ('V', 'V', 'നേഹേ, സി.ജി.ടി.എം.എസ്.ഇ എന്ന കേന്ദ്ര ക്രെഡിറ്റ് ഗ്യാരന്റി സ്കീമിൽ ഗ്യാരന്റി പരിധി 2025 ഏപ്രിൽ 1 മുതൽ 10 കോടി വരെയാണ്.'),
 ('A', 'A', 'അപ്പോൾ 10 കോടി വരെ ബാങ്ക് തരുമോ?'),
 ('V', 'V', 'അതല്ല. അത് പരമാവധി പരിധിയാണ്. യോഗ്യതയും എത്ര കൊടുക്കണമെന്നും ബാങ്ക് തീരുമാനിക്കും.'),
 ('A', 'wide', 'കേട്ടതല്ല, ബാങ്കിനോട് നേരിട്ട് ചോദിക്കണം.'),
 ('V', 'wide', 'പരിധി സ്കീമിന്റേത്, തീരുമാനം ബാങ്കിന്റേത്.')],
 'പരിധി സ്കീമിന്റേത്,\nതീരുമാനം ബാങ്കിന്റേത്', CF,
 cap_ml='സി.ജി.ടി.എം.എസ്.ഇ (മൈക്രോ, ചെറുകിട സംരംഭങ്ങൾക്കുള്ള കേന്ദ്ര ക്രെഡിറ്റ് ഗ്യാരന്റി പദ്ധതി) ഗ്യാരന്റി പരിധി 2025 ഏപ്രിൽ 1 മുതൽ 5 കോടിയിൽ നിന്ന് 10 കോടിയായി. ഇത് പരമാവധി പരിധി മാത്രം; ലോൺ കൊടുക്കണോ, എത്ര എന്നത് ബാങ്കിന്റെ തീരുമാനം. നിങ്ങൾ ബാങ്കിനോട് ചോദിച്ചോ?',
 cap_en="The CGTMSE (credit guarantee scheme for micro and small enterprises) guarantee ceiling rose from 5 crore to 10 crore from 1 April 2025. It is only the maximum; whether to lend, and how much, is the bank's decision. Have you asked your bank?",
 cap_mg='CGTMSE guarantee paridhi 2025 April 1 muthal 5 kodiyil ninnu 10 kodiyaayi. Ithu paramaavadhi paridhi maathram; loan kodukkano, ethra ennathu bank-inte theerumaanam. Ningal bankinodu chodiccho?')
