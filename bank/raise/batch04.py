# raise batch 04 (4 Dec, 08:17 refill, helper A): SHORT 3D reels (4 dialogue lines), first 3D pass of CURRICULUM raise
# angles 1, 2, 3, 4, 19 and 22 (until now covered only by toon / tip). Facts only from topics.FACTS_RAISE.
# Never promise funding, an investor, a valuation, a return, an exit or a timeline; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE

duo('rzd020', 'preseed_mvp', 'A', 'hospital', '"ഫണ്ട് റെയ്സിംഗ്\nഎന്നാൽ കടം"\nഅച്ഛന്റെ പേടി', [
 ('V', 'V', 'ലക്ഷ്മീ, ഫണ്ട് റെയ്സ് ചെയ്യുന്നു എന്ന് കേട്ടപ്പോൾ അച്ഛൻ ചോദിച്ചു: എത്ര കടം?'),
 ('A', 'A', 'ജോസഫേ, കടം ഒരു വഴി മാത്രം. ലോൺ: പലിശയോടെ തിരിച്ചടയ്ക്കണം.'),
 ('V', 'V', 'അപ്പോ ഇൻവെസ്റ്ററുടെ പണം?'),
 ('A', 'wide', 'ഇക്വിറ്റി: കമ്പനിയുടെ പങ്ക് കൊടുക്കുന്നു. ഗ്രാന്റ്: നിബന്ധനയും ചെലവിന്റെ കണക്കും.')],
 'കടം, പങ്ക്, ഗ്രാന്റ്:\nമൂന്നും മൂന്ന്', CTA_RAISE, theme='new',
 cap_ml='ഫണ്ട് റെയ്സിംഗ് എന്നാൽ കടം മാത്രമല്ല. ലോൺ പലിശയോടെ തിരിച്ചടയ്ക്കണം; ഇക്വിറ്റി എന്നാൽ കമ്പനിയുടെ ഒരു പങ്ക് (ഷെയർ) ഇൻവെസ്റ്റർക്ക് കൊടുക്കുന്നത്; ഗ്രാന്റ് നിബന്ധനകളോടെ കിട്ടുന്ന സഹായം, ചെലവിന്റെ കണക്കും കൊടുക്കണം. ഏത് പണം എന്ന് ആദ്യം തീരുമാനിക്കൂ. വീട്ടിൽ ആരെങ്കിലും ഇങ്ങനെ ചോദിച്ചോ?',
 cap_en="'Raising funds? How much debt?' asked his father. A loan is repaid with interest; equity means giving an investor a share of the company; a grant comes with conditions and an account of how it was spent. Know which money you're talking about first. Did someone at home ask you this?",
 cap_mg='Fund raising ennaal kadam maathramalla. Loan palishayode thiricchadaykkanam; equity ennaal company-yude oru panku (share) investor-kku kodukkunnathu; grant nibandhanakalode kittunna sahaayam, chelavinte kanakkum kodukkanam. Ethu panam ennu aadyam theerumaanikku. Veettil aarenkilum ingane chodiccho?')

duo('rzd021', 'marketplace_raise', 'B', 'canteen', 'പണം തരുന്ന 40 കസ്റ്റമർ.\nഎന്നിട്ടും "ഐഡിയ ഘട്ടം"', [
 ('A', 'A', 'അമലേ, ഇൻവെസ്റ്ററോട് ഐഡിയ ഘട്ടം എന്ന് പറഞ്ഞോ? നാല്പത് കാന്റീൻ പണം തരുന്നുണ്ടല്ലോ!'),
 ('V', 'V', 'ആതിരേ, വിനയം കാണിച്ചതാ. ഘട്ടം എങ്ങനെ അറിയും?'),
 ('A', 'A', 'നാല് ചോദ്യം: എന്ത് ഉണ്ടാക്കി, എത്ര പേർ പണം തരുന്നു, വരുമാനം വളരുന്നോ, ടീം ആര്.'),
 ('V', 'wide', 'ആപ്പ് ഉണ്ട്, വരുമാനം ഉണ്ട്. അപ്പോ ഐഡിയ അല്ല, സീഡ് ഘട്ടം.')],
 'വിനയം നല്ലത്,\nതെറ്റായ ഘട്ടം വേണ്ട', CTA_RAISE, theme='faq',
 cap_ml='കാന്റീനുകൾക്കുള്ള ഓർഡർ ആപ്പിന് പണം തരുന്ന കസ്റ്റമർമാർ ഉണ്ടായിട്ടും ഇൻവെസ്റ്ററോട് "ഐഡിയ ഘട്ടം" എന്ന് പറഞ്ഞു. ഘട്ടം അറിയാൻ നാല് ചോദ്യം: എന്ത് ഉണ്ടാക്കി, എത്ര പേർ പണം തരുന്നു, വരുമാനം വളരുന്നുണ്ടോ, ടീം ആര്. ആദ്യ ഉപയോക്താക്കളും വരുമാനവും ഉള്ളത് സീഡ് ഘട്ടമാണ്. നിങ്ങൾ ഏത് ഘട്ടത്തിൽ?',
 cap_en="Paying canteens on his ordering app, and he still told the investor he was 'at the idea stage'. Four questions tell your stage: what you've built, how many pay you, whether revenue is growing, and who's on the team. Early users and revenue mean seed stage. Which stage are you really at?",
 cap_mg='Canteen-ukalkkulla order app-inu panam tharunna customer-maar undaayittum investor-odu "idea ghattam" ennu paranju. Ghattam ariyaan naalu chodyam: enthu undaakki, ethra per panam tharunnu, varumaanam valarunnundo, team aaru. Aadya upayokthaakkalum varumaanavum ullathu seed ghattamaanu. Ningal ethu ghattathil?')

duo('rzd022', 'preseed_mvp', 'A', 'salon', 'കൂട്ടുകാരൻ റൗണ്ട് എടുത്തു.\nഞാനും എടുക്കണോ?', [
 ('V', 'V', 'സോണിയേ, എന്റെ കൂട്ടുകാരൻ റൗണ്ട് എടുത്തു. നിനക്കും ഒരു ഇൻവെസ്റ്ററെ നോക്കണ്ടേ?'),
 ('A', 'A', 'വിനീതേ, എന്റെ ബുക്കിംഗ് ആപ്പ് ആദ്യ മാസം മുതൽ പണം കൊണ്ടുവരുന്നു. എന്തിന് പങ്ക് കൊടുക്കണം?'),
 ('V', 'V', 'അതാണ് ബൂട്ട്സ്ട്രാപ്പിംഗ്: സ്വന്തം പണവും വരുമാനവും കൊണ്ട് വളരുന്നത്.'),
 ('A', 'wide', 'വലിയ ഒരു മൈൽസ്റ്റോണിന് പണം തികയാത്ത ദിവസം ഇൻവെസ്റ്ററെ നോക്കാം.')],
 'റൗണ്ട് ട്രോഫിയല്ല,\nആവശ്യമാണ്', CTA_PRESEED, theme='faq',
 cap_ml='കൂട്ടുകാർ റൗണ്ട് എടുത്തു എന്നത് റെയ്സ് ചെയ്യാനുള്ള കാരണമല്ല. ബൂട്ട്സ്ട്രാപ്പിംഗ് എന്നാൽ സ്വന്തം പണവും വരുമാനവും കൊണ്ട് വളരുന്നത്; ഒരു ഷെയറും പോകുന്നില്ല. അടുത്ത മൈൽസ്റ്റോണിന് വരുമാനം തികയാത്തപ്പോൾ, എത്ര, എന്തിന്, എന്ന് വരെ എന്ന് അറിഞ്ഞ് റെയ്സ് ചെയ്യൂ. നിങ്ങൾ ബൂട്ട്സ്ട്രാപ്പ്ഡ് ആണോ?',
 cap_en="A friend raised a round, so should she? Not for that reason. Bootstrapping means growing on your own money and revenue, giving away no shares. Raise when revenue can't fund the next milestone, and know how much, for what and by when. Are you bootstrapped?",
 cap_mg='Koottukaar round eduthu ennathu raise cheyyaanulla kaaranamalla. Bootstrapping ennaal swantham panavum varumaanavum kondu valarunnathu; oru share-um pokunnilla. Adutha milestone-inu varumaanam thikayaathappol, ethra, enthinu, ennu vare ennu arinju raise cheyyu. Ningal bootstrapped aano?')

duo('rzd023', 'angel_round', 'B', 'garage', 'കസിൻ തന്ന പണം:\nലോണോ ഷെയറോ?\nആർക്കും അറിയില്ല', [
 ('V', 'V', 'ഐശ്വര്യേ, ഇൻവെസ്റ്റർ ചോദിച്ചു: രണ്ട് വർഷം മുമ്പ് കസിൻ ഇട്ട പണം ലോണോ ഷെയറോ?'),
 ('A', 'A', 'ജിതിനേ, എഴുതി വെക്കാത്തത് ഇപ്പോൾ ചോദ്യമായി. ക്യാപ് ടേബിളിൽ അത് വ്യക്തമാകണം.'),
 ('V', 'V', 'ക്യാപ് ടേബിൾ, ആർക്ക് എത്ര ഷെയർ എന്ന പട്ടിക. ഇനി എന്ത് ചെയ്യും?'),
 ('A', 'wide', 'കസിനുമായി സംസാരിച്ച് എഴുത്തിലാക്കൂ: ലോണെങ്കിൽ തിരിച്ചടവ്, ഷെയറെങ്കിൽ ശരിയായ ഇഷ്യൂ.')],
 'ബന്ധുവിന്റെ പണവും\nഎഴുത്തിൽ', CTA_RAISE, theme='faq',
 cap_ml='രണ്ട് വർഷം മുമ്പ് ഒരു ബന്ധു ബിസിനസിൽ ഇട്ട പണം ലോണാണോ ഷെയറാണോ എന്ന് ഇൻവെസ്റ്റർ ചോദിച്ചപ്പോൾ ആർക്കും ഉത്തരമില്ല. ലോണാണെങ്കിൽ തിരിച്ചടവ് വ്യവസ്ഥ, ഷെയറാണെങ്കിൽ രേഖകളോടെയുള്ള ശരിയായ ഷെയർ ഇഷ്യൂ; ക്യാപ് ടേബിളും (ആർക്ക് എത്ര ഷെയർ എന്ന പട്ടിക) അതിനൊത്ത് വേണം. നിങ്ങളുടെ വീട്ടുകാരുടെ പണം എഴുത്തിലുണ്ടോ?',
 cap_en="Two years ago a cousin put money in; now the investor asks whether it was a loan or shares, and nobody knows. Write family money down: repayment terms if it's a loan, a proper share issue with records if it's equity, and a cap table (who owns how many shares) that matches. Is your family's money on paper?",
 cap_mg='Randu varsham mumbu oru bandhu business-il itta panam loan-aano share-aano ennu investor chodicchappol aarkkum uttharamilla. Loan-aanenkil thiricchadavu vyavastha, share-aanenkil rekhakalodeyulla shariyaaya share issue; cap table-um (aarkku ethra share enna pattika) athinothu venam. Ningalude veettukaarude panam ezhutthilundo?')

duo('rzd024', 'marketplace_raise', 'A', 'photocopy', 'ആദ്യ ഇൻവെസ്റ്റർക്ക് വലിയ പങ്ക്.\nപിന്നെ ബാക്കി എന്ത്?', [
 ('A', 'A', 'ഉണ്ണീ, ആദ്യ ഇൻവെസ്റ്റർക്ക് വലിയൊരു പങ്ക് കൊടുത്താലോ? പണം വേഗം കിട്ടും.'),
 ('V', 'V', 'അശ്വതീ, എങ്കിൽ അടുത്ത റൗണ്ടുകൾക്കും ആദ്യ എഞ്ചിനീയർക്ക് പറഞ്ഞ ഷെയറിനും എന്ത് ബാക്കി?'),
 ('A', 'A', 'ഓരോ റൗണ്ടിലും നമ്മുടെ ശതമാനം കുറയും. അതാണോ ഡൈല്യൂഷൻ?'),
 ('V', 'wide', 'അതെ. ഇസോപ്പ് പൂളിനും, ജീവനക്കാർക്ക് പിന്നീട് ഷെയർ വാങ്ങാനുള്ള ഭാഗം, ഇടം വേണം.')],
 'ആദ്യ റൗണ്ടിൽ\nഅവസാന റൗണ്ടും ഓർക്കുക', CTA_RAISE, theme='faq',
 cap_ml='ആദ്യ ഇൻവെസ്റ്റർക്ക് തന്നെ വലിയൊരു പങ്ക് കൊടുത്താൽ പിന്നീട് ബുദ്ധിമുട്ടാകും. ഡൈല്യൂഷൻ: ഓരോ പുതിയ റൗണ്ടിലും ഇപ്പോഴുള്ള ഷെയർഹോൾഡർമാരുടെ ശതമാനം കുറയും. അടുത്ത റൗണ്ടുകൾക്കും ഇസോപ്പ് പൂളിനും (ജീവനക്കാർക്ക് പിന്നീട് ഷെയർ വാങ്ങാൻ മാറ്റിവെക്കുന്ന ഭാഗം) ഇടം വെച്ച് പ്ലാൻ ചെയ്യൂ. നിങ്ങളുടെ ആദ്യ ടീം അംഗങ്ങൾക്ക് ഷെയർ വാക്ക് കൊടുത്തിട്ടുണ്ടോ?',
 cap_en="A big share to the first investor gets money fast, and leaves little for later. Dilution means every new round shrinks existing holders' percentage; keep room for future rounds and an ESOP pool (shares set aside for employees to buy later). Have you promised shares to your first team members?",
 cap_mg='Aadya investor-kku thanne valiyoru panku koduthaal pinneedu buddhimuttaakum. Dilution: oro puthiya round-ilum nilavilullavarude shathamaanam kurayum. Adutha round-ukalkkum ESOP pool-inum (jeevanakkaarkku pinneedu share vaangaan maattivekkunna bhaagam) idam vecchu plan cheyyu. Ningalude aadya team angangalkku share vaakku koduthittundo?')

duo('rzd025', 'angel_round', 'B', 'ferry', 'രണ്ട് കരാർ, ഒരേ പോലെ.\nഒന്ന് മതിയോ?', [
 ('V', 'V', 'മീരേ, ഇൻവെസ്റ്ററുടെ വക്കീൽ രണ്ട് കരാർ അയച്ചു: എസ്.എസ്.എ, എസ്.എച്ച്.എ. ഒന്ന് പോരേ?'),
 ('A', 'A', 'ടോണീ, രണ്ടും വേറെയാ. എസ്.എസ്.എ: ഇൻവെസ്റ്റർ പുതിയ ഷെയർ വാങ്ങുന്ന കരാർ.'),
 ('V', 'V', 'അപ്പോ എസ്.എച്ച്.എ?'),
 ('A', 'wide', 'ഷെയർഹോൾഡർമാർ തമ്മിലുള്ള കരാർ. ടേം ഷീറ്റ്, പിന്നെ പരിശോധന, അവസാനം ഈ രണ്ടും.')],
 'ഷെയർ വാങ്ങാൻ ഒന്ന്,\nഒന്നിച്ച് പോകാൻ മറ്റൊന്ന്', CTA_RAISE, theme='new',
 cap_ml='ഇൻവെസ്റ്റ്മെന്റിൽ പലപ്പോഴും രണ്ട് കരാറുണ്ട്: എസ്.എസ്.എ (ഷെയർ സബ്സ്ക്രിപ്ഷൻ എഗ്രിമെന്റ്, ഇൻവെസ്റ്റർ പുതിയ ഷെയർ വാങ്ങുന്ന കരാർ), എസ്.എച്ച്.എ (ഷെയർഹോൾഡേഴ്സ് എഗ്രിമെന്റ്, ഷെയർഹോൾഡർമാർ തമ്മിലുള്ള കരാർ). ക്രമം: ടേം ഷീറ്റ് (ഡീലിന്റെ ചുരുക്കം), ഡ്യൂ ഡിലിജൻസ് (ഇൻവെസ്റ്റർ രേഖകൾ പരിശോധിക്കുന്നത്), പിന്നെ ഈ രണ്ടും. ഇത് പൊതുവായ വിവരം മാത്രം; ഒപ്പിടും മുമ്പ് വക്കീലിനെ കൊണ്ട് വായിപ്പിക്കൂ. നിങ്ങൾ ഏത് ഘട്ടത്തിൽ?',
 cap_en="Two agreements that look alike, so sign one? They do different jobs: the SSA (share subscription agreement) is the investor buying new shares; the SHA (shareholders' agreement) sets the terms between shareholders. The order: term sheet (the short summary), due diligence (the investor checks your documents), then these two. General information only; have a lawyer read them before you sign. Which step are you at?",
 cap_mg='Investment-il palappozhum randu karaarundu: SSA (share subscription agreement, investor puthiya share vaangunna karaar), SHA (shareholders agreement, shareholder-maar thammilulla karaar). Kramam: term sheet (deal-inte churukkam), due diligence (investor rekhakal parishodhikkunnathu), pinne ee randum. Ithu pothuvaaya vivaram maathram; oppidum mumbu vakkeeline kondu vaayippikku. Ningal ethu ghattathil?')
