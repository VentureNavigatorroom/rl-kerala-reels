# contract batch04.py (3 Dec, 08:17 slot, session B): parties in the right name, both-side signed copy, confidentiality with a
# vendor, e-sign. Facts only from topics.FACTS_CONTRACT (e-sign from FACTS_CLAUSE). General information, not legal advice; no
# prices or fees, no stamp duty amounts, no promised dispute outcome. Invented names, sectors and towns.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CC, CV = topics.CTA_CONTRACT, topics.CTA_VENDOR

# Angle 3 (parties): contract signed in the founder's own name, not the company's
duo('kcd015', 'client_deal', 'A', 'hotellobby', 'കമ്പനിക്ക് വന്ന ഓർഡർ.\nകരാറിൽ പേര്\nഎന്റേത് മാത്രം', [
 ('A', 'wide', 'ജെയ്സൺ, ഹോട്ടലിന്റെ ലോൺഡ്രി കരാർ ഒപ്പിട്ടു. പക്ഷേ കരാറിൽ കമ്പനിയുടെ പേരില്ല, എന്റെ പേര് മാത്രം.'),
 ('V', 'V', 'നീതു, കരാറിലെ ആദ്യ കാര്യം പാർട്ടികൾ, അതായത് ആരും ആരും തമ്മിൽ. കമ്പനിയാണ് പണി ചെയ്യുന്നതെങ്കിൽ കമ്പനിയുടെ പൂർണ്ണ പേര് വേണം.'),
 ('A', 'A', 'അതിൽ എന്താ വലിയ കാര്യം?'),
 ('V', 'wide', 'നാളെ ഇൻവെസ്റ്റർ വലിയ കസ്റ്റമർ കരാറുകൾ നോക്കും. കമ്പനിയുടെ പേരിൽ ഇല്ലെങ്കിൽ അത് കമ്പനിയുടെ കരാർ ആണോ എന്ന് സംശയം.'),
 ('A', 'A', 'അപ്പോ ഒപ്പ് എന്റേത്, പേര് കമ്പനിയുടേത്.'),
 ('V', 'wide', 'ആര് ഒപ്പിടുന്നു, ആർക്ക് വേണ്ടി: രണ്ടും എഴുത്.')],
 'ആര് ഒപ്പിടുന്നു,\nആർക്ക് വേണ്ടി', CC, theme='faq',
 cap_ml='കമ്പനിയുടെ ഓർഡർ നിങ്ങളുടെ സ്വന്തം പേരിൽ ഒപ്പിട്ടോ? കരാറിലെ പാർട്ടികൾ (ആരും ആരും തമ്മിൽ) കൃത്യമാകണം: കമ്പനിയുടെ പൂർണ്ണ പേര്, ഒപ്പിടുന്നയാൾ ആർക്ക് വേണ്ടി. ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലിജൻസിൽ പ്രധാന കസ്റ്റമർ കരാറുകൾ പരിശോധിക്കും. നിങ്ങളുടെ കരാറുകൾ ഏത് പേരിലാ?',
 cap_en="Signed a company order in your own name? The parties (who the deal is between) must be right: the company's full name, and on whose behalf the signer signs. Investors check key customer contracts in due diligence. Whose name are your contracts in?",
 cap_mg="Company-ude order ningalude swantham peril oppitto? Karaarile parties (aarum aarum thammil) kruthyamaakanam: company-ude poornna peru, oppidunnayaal aarkku vendi. Investors due diligence-il pradhaana customer karaarukal parishodhikkum. Ningalude karaarukal ethu perila?")

# Angle 13 (due diligence): only our signature on the copy we kept
duo('kcd016', 'vendor_deal', 'B', 'courier', 'ഫയലിലെ കരാർ.\nനമ്മുടെ ഒപ്പുണ്ട്.\nഅവരുടേത്?', [
 ('A', 'wide', 'അരവിന്ദ്, വെയർഹൗസ് കരാർ ഫയലിൽ ഉണ്ട്. നോക്കിയപ്പോൾ നമ്മുടെ ഒപ്പ് മാത്രം. അവർ ഒപ്പിട്ട കോപ്പി എവിടെ?'),
 ('V', 'V', 'ജയ, ഞാൻ ഒപ്പിട്ട് അയച്ചു. അവർ ഒപ്പിട്ടു എന്ന് ഫോണിൽ പറഞ്ഞു, കോപ്പി തിരിച്ചു വാങ്ങിയില്ല.'),
 ('A', 'A', 'അപ്പോ നമ്മുടെ കയ്യിൽ പകുതി കരാർ.'),
 ('V', 'wide', 'ഇരുവരും ഒപ്പിട്ട, ശരിയായി സ്റ്റാമ്പ് ചെയ്ത കോപ്പി വാങ്ങി ഒരു കരാർ രജിസ്റ്ററിൽ സൂക്ഷിക്കണം. ഇന്ന് തന്നെ ചോദിക്കാം.'),
 ('A', 'A', 'ഫോണിലെ "ഒപ്പിട്ടു" ഫയലിൽ ഇല്ലല്ലോ.'),
 ('V', 'wide', 'രണ്ട് ഒപ്പ്, ഒരു ഫയൽ.')],
 'രണ്ട് ഒപ്പ്,\nഒരു ഫയൽ', CV, theme='faq',
 cap_ml='ഫയലിലെ കരാറിൽ നിങ്ങളുടെ ഒപ്പ് മാത്രമാണോ? ഇരുവരും ഒപ്പിട്ട, ശരിയായി സ്റ്റാമ്പ് ചെയ്ത കോപ്പി വാങ്ങി കരാർ രജിസ്റ്ററിൽ സൂക്ഷിക്കൂ. മെസേജുകൾ തെളിവിന് സഹായിക്കും, പക്ഷേ ഒപ്പിട്ട എഴുതിയ കരാർ കൂടുതൽ ശക്തം. നിങ്ങളുടെ ഫയൽ ഒന്ന് നോക്കിയോ?',
 cap_en="Does your file copy carry only your signature? Get a copy signed by both sides and properly stamped, and keep it in a contracts register. Messages help prove a deal, but a signed written contract is far stronger. Checked your file?",
 cap_mg='File-ile karaaril ningalude oppu maathramaano? Iruvarum oppitta, shariyaayi stamp cheytha copy vaangi karaar register-il sookshikku. Messages thelivinu sahaayikkum, pakshe oppitta ezhuthiya karaar kooduthal shaktham. Ningalude file onnu nokkiyo?')

# Angle 11 (confidentiality with a vendor): new pack design shared with the printer
duo('kcd017', 'vendor_deal', 'A', 'bakery', 'പുതിയ പാക്കറ്റ് ഡിസൈൻ\nപ്രിന്ററിന് അയച്ചു.\nഅയൽക്കടയിൽ അതേ ഡിസൈൻ', [
 ('A', 'wide', 'സാബു, നമ്മുടെ പുതിയ കുക്കീസ് പാക്കറ്റ് ഡിസൈൻ അപ്പുറത്തെ കടയിൽ കണ്ടു. പ്രിന്ററിന് മാത്രമേ അയച്ചുള്ളൂ.'),
 ('V', 'V', 'ജിഷ, പ്രിന്ററുമായുള്ള സപ്ലയർ കരാറിൽ രഹസ്യസ്വഭാവം ഉണ്ടായിരുന്നോ? നമ്മുടെ ഡിസൈൻ മറ്റാർക്കും ഉപയോഗിക്കരുത് എന്ന വരി.'),
 ('A', 'A', 'കരാറേ ഉണ്ടായിരുന്നില്ല, വാട്സ്ആപ്പ് ഓർഡർ മാത്രം.'),
 ('V', 'wide', 'ഇനി മുതൽ ഫയൽ അയക്കും മുമ്പ് ഒപ്പിട്ട കരാർ: രഹസ്യസ്വഭാവം, ഡിസൈൻ ആരുടേത്, ഫയലുകൾ തിരിച്ചു നൽകൽ.'),
 ('A', 'A', 'അപ്പോ ഫയൽ അയക്കും മുമ്പ് കടലാസ്.'),
 ('V', 'wide', 'ഡിസൈൻ പോകും മുമ്പ്, വരി പോകണം.')],
 'ഡിസൈൻ പോകും മുമ്പ്,\nവരി പോകണം', CV, theme='faq',
 cap_ml='പ്രിന്ററിനോ സപ്ലയറിനോ നിങ്ങളുടെ ഡിസൈൻ അയക്കുന്നുണ്ടോ? ഫയൽ അയക്കും മുമ്പ് രഹസ്യസ്വഭാവം, ഡിസൈൻ ആരുടേത് (IP), ഫയലുകൾ തിരിച്ചു നൽകൽ എന്നിവ എഴുതിയ ഒപ്പിട്ട സപ്ലയർ കരാർ വേണം. നിങ്ങളുടെ ഡിസൈനുകൾ ആരുടെ കയ്യിലൊക്കെയുണ്ട്?',
 cap_en='Sending your designs to a printer or supplier? Before the files go, sign a supplier agreement covering confidentiality, who owns the design (IP) and return of files. Who holds copies of your designs?',
 cap_mg='Printer-ino supplier-ino ningalude design ayakkunnundo? File ayakkum mumbu rahasyaswabhaavam, design aarudethu (IP), files thirichu nalkal ennivaye ezhuthiya oppitta supplier karaar venam. Ningalude design-ukal aarude kayyilokkeyund?')

# E-sign explainer (FACTS_CLAUSE): electronic contracts and Aadhaar eSign are valid, with exceptions
duo('kcd018', 'freelance_service', 'B', 'metro', '"പ്രിന്റ് എടുത്ത്\nഒപ്പിട്ട് സ്കാൻ ചെയ്ത്\nകൊറിയർ ചെയ്യണോ?"', [
 ('A', 'wide', 'കിരൺ, ദുബായിലെ ക്ലയന്റിന് ഡിസൈൻ കരാർ ഒപ്പിടണം. പ്രിന്റ്, ഒപ്പ്, സ്കാൻ, കൊറിയർ, ഒരാഴ്ച പോകും.'),
 ('V', 'V', 'അഞ്ജലി, ഇലക്ട്രോണിക് കരാറും ആധാർ ഇ-സൈനും IT ആക്ട് പ്രകാരം സാധുവാണ്. ഇ-സൈൻ എന്നാൽ ഓൺലൈനായി ഇടുന്ന നിയമപരമായ ഒപ്പ്.'),
 ('A', 'A', 'എല്ലാ കടലാസിനും പറ്റുമോ?'),
 ('V', 'wide', 'ഇല്ല. വിൽപത്രം, സ്ഥലം വിൽപന പോലുള്ളവയ്ക്ക് പറ്റില്ല. സ്റ്റാമ്പ് വേണ്ട കരാറിന് ഇ-സ്റ്റാമ്പിംഗും നോക്കണം.'),
 ('A', 'A', 'അപ്പോ കൊറിയർ ചേട്ടന് ഈ ആഴ്ച ലീവ്.'),
 ('V', 'wide', 'ഒപ്പ് ഓൺലൈനാകാം, ശ്രദ്ധ ഓഫ്ലൈൻ പാടില്ല.')],
 'ഒപ്പ് ഓൺലൈനാകാം,\nശ്രദ്ധ കുറയരുത്', CC, theme='faq',
 cap_ml='ഓരോ കരാറിനും പ്രിന്റ്, ഒപ്പ്, കൊറിയർ വേണോ? ഇലക്ട്രോണിക് കരാറുകളും ആധാർ ഇ-സൈനും (ഓൺലൈൻ നിയമപരമായ ഒപ്പ്) IT ആക്ട് പ്രകാരം സാധുവാണ്; വിൽപത്രം, സ്ഥലം വിൽപന പോലുള്ളവ ഒഴികെ. സ്റ്റാമ്പ് വേണ്ടവയ്ക്ക് കേരളത്തിൽ ഇ-സ്റ്റാമ്പിംഗ് ഉണ്ട്. നിങ്ങൾ ഇ-സൈൻ ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Printing, signing and couriering every contract? Electronic contracts and Aadhaar eSign (a legal online signature) are valid under the IT Act, except for documents like wills and property sales. Kerala offers e-stamping where stamp duty applies. Do you use eSign?',
 cap_mg='Oro karaarinum print, oppu, courier veno? Electronic karaarukalum Aadhaar e-sign-um (online niyamaparamaaya oppu) IT Act prakaaram saadhuvaanu; wills, sthalam vilpana pole ullava ozhike. Stamp vendavaykku Keralathil e-stamping und. Ningal e-sign upayogikkaarundo?')
