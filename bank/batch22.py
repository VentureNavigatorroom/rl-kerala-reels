# Script bank, batch 22 (4 Dec). SHORT format (3 Dec rule: 4 dialogue lines, hook of 7 words max). co map in bank/CURRICULUM.md:
# angle 13 solo founder OPC first, then new situations on angles 1-12 and STORY_THEMES F1, F2, F4 (initials on PAN vs Aadhaar,
# registered office vs licence for the business place, partnership firm with an investor) and CRM situations 1, 2, 4, C5, C7.
# Facts only from batch01's list plus FACTS_ROC (3-year non-filing), FACTS_KL (local-body licence) and FACTS_FUNDFIT (partnership
# firm has no shares). Invented names, sectors and towns; no fee or price of ours.
import importlib.util, os
_b1 = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b1); _b1.loader.exec_module(_m)
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = _m.CTA_START, _m.CTA_NAME, _m.CTA_AFTER, _m.CTA_DOCS

S = []
def duo(id, segment, bucket, scene, hook, lines, end, cta, names=None, sound=None, **kw):
    d = dict(id=id, kind="duo3d", scene=scene, names=names, segment=segment, bucket=bucket, hook=hook, lines=lines, end=end, cta=cta, **kw)
    if sound: d["sound"] = sound
    S.append(d)

duo("d2313", "solo", "A", "gym", "\"കമ്പനിക്ക് 2 പേർ\nവേണം. ഒപ്പിന്\nആരെ ചേർക്കും?\"", [
 ("A","wide","ദീപക്കേ, കയർ യോഗ മാറ്റ് കമ്പനി ആക്കണം. ഞാൻ ഒറ്റയ്ക്ക്. ഒപ്പിന് ആരെ ചേർക്കും?"),
 ("V","V","ശ്വേതേ, രണ്ട് പേർ പ്രൈവറ്റ് ലിമിറ്റഡിന്. ഒറ്റയ്ക്കാണേൽ ഒപിസി: വൺ പേഴ്സൺ കമ്പനി."),
 ("A","A","അപ്പോ പേരിന് മാത്രം ഒരു പാർട്ണർ വേണ്ട!"),
 ("V","wide","ഒറ്റയ്ക്കാണെങ്കിൽ ഒറ്റയ്ക്ക് തുടങ്ങാം.")],
 "ഒറ്റയ്ക്കാണെങ്കിൽ\nഒറ്റയ്ക്ക് തുടങ്ങാം", CTA_START, theme="faq", names=("ശ്വേത", "ദീപക്"),
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡിന് കുറഞ്ഞത് 2 ഡയറക്ടറും 2 ഷെയർഹോൾഡറും വേണം. പക്ഷേ ഒറ്റയ്ക്കുള്ള ഫൗണ്ടർക്ക് ഒപിസി (വൺ പേഴ്സൺ കമ്പനി: ഒരാൾക്ക് മാത്രമായി തുടങ്ങാവുന്ന കമ്പനി) തുടങ്ങാം; ഒപ്പിന് മാത്രം ആരെയും ചേർക്കേണ്ട. നിങ്ങൾ ഒറ്റയ്ക്കാണോ തുടങ്ങുന്നത്?",
 cap_en="A private limited company needs at least 2 directors and 2 shareholders. But a solo founder can form an OPC (One Person Company, a company one person can start alone), so there is no need to add someone just for a signature. Are you starting solo?",
 cap_mg="Private limited-nu kuranjathu 2 director-um 2 shareholder-um venam. Pakshe ottaykkulla founder-kku OPC (One Person Company: oraalkku maathramaayi thudangaavunna company) thudangaam; oppinu maathram aareyum cherkkenda. Ningal ottaykkaano thudangunnathu?")

duo("d2314", "cofounders", "B", "beach", "ഇൻവെസ്റ്ററുടെ\nആദ്യ ചോദ്യം:\n\"ഷെയർ ഏത് കമ്പനിയിൽ?\"", [
 ("A","wide","ഹരീ, സോളാർ ബോട്ട് ഐഡിയ ഇൻവെസ്റ്റർക്ക് ഇഷ്ടമായി. പക്ഷേ ചോദ്യം: ഷെയർ ഏത് കമ്പനിയിൽ?"),
 ("V","V","അനഘേ, രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ ഷെയറില്ല. ഇക്വിറ്റിക്ക് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം."),
 ("A","A","അതിന് സാധാരണ ഏഴ് മുതൽ പതിനഞ്ച് പ്രവൃത്തി ദിവസം. അടുത്ത മീറ്റിംഗിന് മുമ്പേ തുടങ്ങാം."),
 ("V","wide","ആദ്യം കമ്പനി, പിന്നെ പിച്ച്.")],
 "ആദ്യം കമ്പനി,\nപിന്നെ പിച്ച്", CTA_START, theme="crm", names=("അനഘ", "ഹരി"),
 cap_ml="ഇൻവെസ്റ്റർക്ക് ഇക്വിറ്റി (ഷെയർ) കൊടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം; രജിസ്റ്റർ ചെയ്യാത്ത ബിസിനസിൽ ഷെയർ ഇല്ല. രജിസ്ട്രേഷന് സാധാരണ 7 മുതൽ 15 പ്രവൃത്തി ദിവസം എടുക്കും, അതുകൊണ്ട് ഇൻവെസ്റ്റർ മീറ്റിംഗിന് മുമ്പേ തുടങ്ങുക. നിങ്ങളുടെ ബിസിനസ് രജിസ്റ്റർ ചെയ്തോ?",
 cap_en="To give an investor equity (shares) you need a private limited company; an unregistered business has no shares. Registration usually takes about 7-15 working days, so start before the investor meeting. Is your business registered?",
 cap_mg="Investor-kku equity (share) kodukkaan private limited company venam; register cheyyaattha business-il share illa. Registration-nu saadhaarana 7 muthal 15 pravruthi divasam edukkum, athukondu investor meeting-inu munpe thudanguka. Ningalude business register cheytho?")

duo("d2315", "proprietor", "A", "library", "കളരി ട്രസ്റ്റ്.\nഇൻവെസ്റ്റർ ചോദിച്ചു:\n15% ഷെയർ", [
 ("A","wide","ലിജോ, ട്രസ്റ്റായി നടത്തുന്ന കളരി ഓൺലൈൻ ആക്കാൻ ഒരാൾ പണം ഇടും. പകരം 15% ഷെയർ."),
 ("V","V","ഡെൽനേ, ട്രസ്റ്റിൽ ഷെയർ എന്ന ഒന്നില്ല. ഇക്വിറ്റി കൊടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് വേണം."),
 ("A","A","അപ്പോ ഷെയർ കൊടുക്കണമെങ്കിൽ ആദ്യം ഒരു പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി."),
 ("V","wide","ട്രസ്റ്റിൽ വിശ്വാസമുണ്ട്, ഷെയറില്ല.")],
 "ട്രസ്റ്റിൽ വിശ്വാസം,\nഷെയറില്ല", CTA_START, theme="crm", names=("ഡെൽന", "ലിജോ"),
 cap_ml="ട്രസ്റ്റിലോ പ്രൊപ്രൈറ്റർഷിപ്പിലോ പാർട്ണർഷിപ്പിലോ ഷെയർ ഇല്ല. ഇൻവെസ്റ്റർക്ക് ഇക്വിറ്റി (ഷെയർ) കൊടുത്ത് പണം എടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം. നിങ്ങളുടെ ബിസിനസ് ഏത് തരത്തിലാണ്?",
 cap_en="A trust, proprietorship or partnership has no shares. To take investment by giving equity (shares), you need a private limited company. What form is your business in?",
 cap_mg="Trust-ilo proprietorship-ilo partnership-ilo share illa. Investor-kku equity (share) koduthu panam edukkaan private limited company venam. Ningalude business ethu roopathilaanu?")

duo("d2316", "cofounders", "B", "classroom", "\"വരുമാനമില്ലാത്ത ആപ്പ്.\nഫയലിംഗ് വേണ്ട\"\n2 വർഷം അങ്ങനെ", [
 ("A","wide","സുജിത്തേ, ഫൈനൽ ഇയർ പ്രോജക്റ്റിന് തുടങ്ങിയ ആപ്പ് കമ്പനി. രണ്ട് വർഷമായി ആരും തൊട്ടില്ല."),
 ("V","V","ആരതീ, വരുമാനം ഇല്ലെങ്കിലും ആനുവൽ ഫയലിംഗ് വേണം. വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ."),
 ("A","A","മൂന്ന് വർഷം ഫയൽ ചെയ്യാതിരുന്നാൽ ഡയറക്ടർമാർക്ക് അഞ്ച് വർഷം അയോഗ്യത വരാം, അല്ലേ?"),
 ("V","wide","പ്രോജക്റ്റ് തീർന്നു, കമ്പനി തീർന്നില്ല.")],
 "പ്രോജക്റ്റ് തീർന്നു,\nകമ്പനി തീർന്നില്ല", CTA_AFTER, theme="crm", names=("ആരതി", "സുജിത്"),
 cap_ml="വരുമാനം ഇല്ലാത്ത കമ്പനിക്കും ഓരോ വർഷവും ആനുവൽ ഫയലിംഗ് വേണം; വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ. 3 വർഷം ഫയൽ ചെയ്യാതിരുന്നാൽ ഡയറക്ടർമാർക്ക് 5 വർഷത്തേക്ക് അയോഗ്യത വരാം, കമ്പനി റദ്ദാകാനും സാധ്യതയുണ്ട്. നിങ്ങളുടെ പഴയ കമ്പനി ഓർമ്മയുണ്ടോ?",
 cap_en="A company with no revenue still has annual filings every year; if late, Rs 100 per day per form adds up. Three years of non-filing can disqualify the directors for 5 years, and the company can be struck off. Do you remember your old company?",
 cap_mg="Varumaanam illaattha company-kkum oro varshavum annual filing venam; vaikiyaal oro form-inum divasam 100 roopa. 3 varsham file cheyyaathirunnaal director-maarkku 5 varshathekku ayogyatha varaam, company raddaakaanum saadhyathayundu. Ningalude pazhaya company ormmayundo?")

duo("d2317", "proprietor", "A", "home", "2 കട, 2 ഉടമ.\nഇൻവെസ്റ്റർക്ക്\nഒറ്റ കമ്പനി", [
 ("A","wide","വിപിനേ, ഫർണിച്ചർ കട അച്ഛന്റെ പേരിൽ, കിച്ചൺ യൂണിറ്റ് എന്റേത്. ഇൻവെസ്റ്റർക്ക് ഒറ്റ കമ്പനി."),
 ("V","V","ഷൈനീ, രണ്ടും പ്രൊപ്രൈറ്റർഷിപ്പ്, അതിൽ ഷെയറില്ല. ഇക്വിറ്റിക്ക് പ്രൈവറ്റ് ലിമിറ്റഡ് വേണം."),
 ("A","A","അച്ഛനും ഞാനും ഡയറക്ടറും ഷെയർഹോൾഡറും. രണ്ടുപേരും നാട്ടിൽ. അത് മതിയല്ലോ?"),
 ("V","wide","മതി. രണ്ട് കട, ഒരു കമ്പനി.")],
 "രണ്ട് കട,\nഒരു കമ്പനി", CTA_START, theme="crm", names=("ഷൈനി", "വിപിൻ"),
 cap_ml="പ്രൊപ്രൈറ്റർഷിപ്പിൽ ഷെയർ ഇല്ല; ഇൻവെസ്റ്റർക്ക് ഇക്വിറ്റി കൊടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം. അതിന് കുറഞ്ഞത് 2 ഡയറക്ടറും 2 ഷെയർഹോൾഡറും, ഒരാളെങ്കിലും ഇന്ത്യയിൽ താമസിക്കുന്ന ഡയറക്ടർ. നിങ്ങളുടെ കുടുംബ ബിസിനസ് ആരുടെ പേരിലാണ്?",
 cap_en="A proprietorship has no shares; to give an investor equity you need a private limited company. It needs at least 2 directors and 2 shareholders, with at least one director resident in India. Whose name is your family business in?",
 cap_mg="Proprietorship-il share illa; investor-kku equity kodukkaan private limited company venam. Athinu kuranjathu 2 director-um 2 shareholder-um, oraalenkilum Indiayil thaamasikkunna director. Ningalude kudumba business aarude perilaanu?")

duo("d2318", "nri", "B", "rooftop", "സലാലയിൽ ഞാൻ.\nകമ്പനിക്ക് നാട്ടിൽ\nഒരു ഡയറക്ടർ വേണം", [
 ("A","wide","ഷഹീനേ, അടുത്ത ആഴ്ച സലാലയിലേക്ക് തിരികെ. ഡ്രൈവിംഗ് സിമുലേറ്റർ സെന്റർ കമ്പനി ഇവിടെ വേണം."),
 ("V","V","ഫാത്തിമാ, പ്രവാസിക്കും ഡയറക്ടർ ആകാം. പക്ഷേ ഒരു ഡയറക്ടറെങ്കിലും ഇന്ത്യയിൽ താമസിക്കണം."),
 ("A","A","സെന്റർ നടത്തുന്നത് നീയാണ്. അപ്പോ നാട്ടിലെ ഡയറക്ടർ നീ, ഞാൻ സലാലയിൽ നിന്ന്."),
 ("V","wide","ദൂരം പ്രശ്നമല്ല, നാട്ടിൽ ഒരാൾ മതി.")],
 "ദൂരം പ്രശ്നമല്ല,\nനാട്ടിൽ ഒരാൾ മതി", CTA_START, theme="crm", names=("ഫാത്തിമ", "ഷഹീൻ"),
 cap_ml="പ്രവാസികൾക്ക് (എൻആർഐ) ഇന്ത്യൻ പ്രൈവറ്റ് ലിമിറ്റഡിൽ ഡയറക്ടറും ഷെയർഹോൾഡറും ആകാം. കുറഞ്ഞത് 2 ഡയറക്ടർ വേണം, അതിൽ ഒരാളെങ്കിലും ഇന്ത്യയിൽ താമസിക്കുന്ന ആൾ. നാട്ടിൽ നിങ്ങളുടെ ബിസിനസ് നോക്കുന്നത് ആരാണ്?",
 cap_en="NRIs can be directors and shareholders of an Indian private limited company. It needs at least 2 directors, and at least one of them must be resident in India. Who runs your business back home?",
 cap_mg="Pravaasikalkku (NRI) Indian private limited-il director-um shareholder-um aakaam. Kuranjathu 2 director venam, athil oraalenkilum Indiayil thaamasikkunna aal. Naattil ningalude business nokkunnathu aaraanu?")

duo("d2319", "freelancer", "A", "office", "2 രേഖ, 2 പേര്.\nകമ്പനി അപേക്ഷ\nകുടുങ്ങി", [
 ("A","wide","ശ്രീനാഥേ, ടെറാക്കോട്ട ആഭരണ കമ്പനി അപേക്ഷ. പാൻ കാർഡിൽ ഇനിഷ്യൽ, ആധാറിൽ വീട്ടുപേര് മുഴുവൻ."),
 ("V","V","ദീപ്തീ, രേഖകളിൽ പേര് ഒരുപോലെ അല്ലെങ്കിൽ അപേക്ഷ കുടുങ്ങാം. അപേക്ഷിക്കും മുമ്പ് തിരുത്ത്."),
 ("A","A","ഇനിഷ്യൽ നമ്മുടെ ശീലം. പക്ഷേ ഫോമിന് അത് അറിയില്ലല്ലോ!"),
 ("V","wide","ആദ്യം പേര് ഒന്നാക്ക്, പിന്നെ കമ്പനി.")],
 "ആദ്യം പേര് ഒന്നാക്ക്,\nപിന്നെ കമ്പനി", CTA_DOCS, theme="faq", names=("ദീപ്തി", "ശ്രീനാഥ്"),
 cap_ml="കേരളത്തിൽ സാധാരണമായ ഇനിഷ്യൽ കാരണം പാൻ കാർഡിലും ആധാറിലും പേര് വ്യത്യാസപ്പെടാം; അങ്ങനെയെങ്കിൽ കമ്പനി അപേക്ഷ കുടുങ്ങാം. അപേക്ഷിക്കും മുമ്പ് എല്ലാ രേഖയിലും പേര് ഒരുപോലെ ആക്കുക. നിങ്ങളുടെ പാനും ആധാറും ഒത്തുനോക്കിയോ?",
 cap_en="Kerala-style initials often make the name on the PAN card differ from the Aadhaar; then the company application can get stuck. Make the name the same on every document before you apply. Have you matched your PAN and Aadhaar?",
 cap_mg="Keralathil saadhaaranamaaya initial kaaranam PAN card-ilum Aadhaar-ilum peru vyathyaasappedaam; anganeyenkil company apeksha kudungaam. Apekshikkum munpu ella rekhayilum peru orupole aakkuka. Ningalude PAN-um Aadhaar-um othunokkiyo?")

duo("d2320", "solo", "B", "metro", "\"ഓഫീസ് അഡ്രസ് ആയി.\nഇനി വേറൊന്നും\nവേണ്ട\"", [
 ("A","wide","ഗോകുലേ, വീട്ടിൽ പെറ്റ് ഗ്രൂമിംഗ്. അമ്മയുടെ സമ്മതക്കത്തും കറന്റ് ബില്ലും വെച്ച് ഓഫീസാക്കി."),
 ("V","V","നിളേ, കമ്പനി ഓഫീസിന് അത് മതി. പക്ഷേ ബിസിനസ് നടക്കുന്ന സ്ഥലത്തിന് പഞ്ചായത്ത് ലൈസൻസ് വേറെ."),
 ("A","A","അപ്പോ കമ്പനി അഡ്രസ് ഒരു കാര്യം, ബിസിനസ് നടത്താനുള്ള ലൈസൻസ് വേറൊരു കാര്യം."),
 ("V","wide","അഡ്രസ് കമ്പനിക്ക്, ലൈസൻസ് സ്ഥലത്തിന്.")],
 "അഡ്രസ് കമ്പനിക്ക്,\nലൈസൻസ് സ്ഥലത്തിന്", CTA_DOCS, theme="faq", names=("നിള", "ഗോകുൽ"),
 cap_ml="വീടിന്റെ ഉടമയുടെ എൻഒസി (എതിർപ്പില്ലെന്ന കത്ത്), അടുത്തിടെയുള്ള ഒരു യൂട്ടിലിറ്റി ബിൽ എന്നിവയോടെ വീട് കമ്പനിയുടെ രജിസ്റ്റേർഡ് ഓഫീസ് ആക്കാം. പക്ഷേ ബിസിനസ് നടക്കുന്ന സ്ഥലത്തിന് പഞ്ചായത്ത്, നഗരസഭ അല്ലെങ്കിൽ കോർപ്പറേഷൻ ലൈസൻസ് വേറെ വേണം. നിങ്ങളുടെ ബിസിനസ് സ്ഥലത്തിന് ലൈസൻസ് ഉണ്ടോ?",
 cap_en="Your home can be the company's registered office with the owner's NOC (a no-objection letter) and a recent utility bill. But the place where the business runs needs its own licence from the panchayat, municipality or corporation. Does your business place have one?",
 cap_mg="Veedinte udamayude NOC (ethirppillenna kathu), adutthideyulla oru utility bill ennivayode veedu company-yude registered office aakkaam. Pakshe business nadakkunna sthalathinu panchayat, nagarasabha allenkil corporation licence vere venam. Ningalude business sthalathinu licence undo?")

duo("d2321", "cofounders", "A", "hospital", "ടർഫിൽ 10% ചോദിച്ച്\nഇൻവെസ്റ്റർ. ഞങ്ങൾ\nപാർട്ണർഷിപ്പ്", [
 ("A","wide","ജിഷ്ണൂ, ഞങ്ങളുടെ ഫുട്ബോൾ ടർഫ് പാർട്ണർഷിപ്പ് ഫേമാണ്. ഒരു ഇൻവെസ്റ്റർ 10% ഷെയർ ചോദിക്കുന്നു."),
 ("V","V","ആൻസീ, പാർട്ണർഷിപ്പിൽ ഷെയർ ഇല്ല. അയാൾ പാർട്ണർ ആകണം, അപ്പോൾ ബാധ്യതയും പങ്കിടണം."),
 ("A","A","അയാൾക്ക് ഷെയർ മതി, ബാധ്യത വേണ്ട. അപ്പോ പ്രൈവറ്റ് ലിമിറ്റഡ് ആകണം, അല്ലേ?"),
 ("V","wide","ഷെയർ ചോദിച്ചാൽ, ഷെയറുള്ള ഘടന വേണം.")],
 "ഷെയർ ചോദിച്ചാൽ,\nഷെയറുള്ള ഘടന", CTA_START, theme="faq", names=("ആൻസി", "ജിഷ്ണു"),
 cap_ml="പാർട്ണർഷിപ്പ് ഫേമിൽ ഷെയർ ഇല്ല: ഇൻവെസ്റ്റർ പാർട്ണറായി ചേരണം (ബാധ്യതയും പങ്കിട്ട്), അല്ലെങ്കിൽ ബിസിനസ് ആദ്യം കമ്പനി ആകണം. ഇക്വിറ്റി (ഷെയർ) കൊടുക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് വേണം; എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം പ്രധാനം. നിങ്ങളുടെ ബിസിനസ് പാർട്ണർഷിപ്പാണോ?",
 cap_en="A partnership firm has no shares: the investor would have to join as a partner (sharing the liability), or the business must first become a company. Giving equity (shares) needs a private limited company, and every partner's consent matters. Is your business a partnership?",
 cap_mg="Partnership firm-il share illa: investor partner aayi cheranam (baadhyathayum pankittu), allenkil business aadyam company aakanam. Equity (share) kodukkaan private limited venam; ella partner-maarudeyum sammatham pradhaanam. Ningalude business partnership aano?")

duo("d2322", "salaried", "B", "classroom", "\"കടം വാങ്ങി\n3 ലക്ഷം അക്കൗണ്ടിൽ\nകാണിക്കണം\"", [
 ("A","wide","വരുണേ, ചെസ് ക്ലാസ് കമ്പനി ആക്കാൻ മൂന്ന് ലക്ഷം കടം വാങ്ങി അക്കൗണ്ടിൽ കാണിക്കണമത്രേ."),
 ("V","V","ശരണ്യേ, വേണ്ട. പ്രൈവറ്റ് ലിമിറ്റഡിന് മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ എന്ന നിബന്ധനയില്ല."),
 ("A","A","അതായത് ഷെയറിനായി ഞങ്ങൾ ശരിക്കും അടയ്ക്കുന്ന തുക. ബിസിനസിന് വേണ്ടത്ര മതി."),
 ("V","wide","കാണിക്കാൻ കടം വേണ്ട, നടത്താൻ പ്ലാൻ മതി.")],
 "കാണിക്കാൻ കടം വേണ്ട,\nനടത്താൻ പ്ലാൻ മതി", CTA_START, theme="faq", names=("ശരണ്യ", "വരുൺ"),
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ (ഷെയറിനായി ഉടമകൾ ശരിക്കും അടയ്ക്കുന്ന പണം) നിബന്ധനയില്ല. അക്കൗണ്ടിൽ കാണിക്കാൻ കടം വാങ്ങേണ്ട; ബിസിനസിന് വേണ്ട തുക മതി. ഈ ഉപദേശം നിങ്ങൾ കേട്ടിട്ടുണ്ടോ?",
 cap_en="A private limited company has no minimum paid-up capital (the money owners actually pay in for their shares). Don't borrow just to show a balance; put in what the business needs. Have you heard this advice?",
 cap_mg="Private limited company-kku minimum paid-up capital (share-inaayi udamakal sharikkum adaykkunna panam) nibandhanayilla. Account-il kaanikkaan kadam vaangenda; business-nu venda thuka mathi. Ee upadesham ningal kettittundo?")

duo("d2323", "freelancer", "A", "beach", "ജനുവരി 1-ന് ലോഞ്ച്.\nഇന്ന് ഡിസംബർ 22.\nകമ്പനി?", [
 ("A","wide","ഇർഫാനേ, ജനുവരി ഒന്നിന് സ്കേറ്റിംഗ് ക്ലാസ് ലോഞ്ച്. പോസ്റ്ററിൽ കമ്പനി പേര് വേണം."),
 ("V","V","രേഷ്മേ, രജിസ്ട്രേഷന് സാധാരണ ഏഴ് മുതൽ പതിനഞ്ച് പ്രവൃത്തി ദിവസം. ക്രിസ്മസ് അവധി എണ്ണില്ല."),
 ("A","A","അപ്പോ ക്ലാസ് തുടങ്ങട്ടെ. പോസ്റ്ററിൽ കമ്പനി പേര് സർട്ടിഫിക്കറ്റ് വന്നിട്ട്."),
 ("V","wide","കലണ്ടർ ദിവസമല്ല, പ്രവൃത്തി ദിവസം എണ്ണ്.")],
 "കലണ്ടർ ദിവസമല്ല,\nപ്രവൃത്തി ദിവസം", CTA_DOCS, theme="new", names=("രേഷ്മ", "ഇർഫാൻ"),
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് രജിസ്ട്രേഷന് സാധാരണ 7 മുതൽ 15 പ്രവൃത്തി ദിവസം എടുക്കും; അവധി ദിവസങ്ങൾ പ്രവൃത്തി ദിവസമല്ല. സർട്ടിഫിക്കറ്റ് കിട്ടിയ ശേഷം മാത്രം പോസ്റ്ററിലും ബില്ലിലും കമ്പനി പേര് ഇടുക. നിങ്ങളുടെ ലോഞ്ച് എന്നാണ്?",
 cap_en="Private limited registration usually takes about 7-15 working days, and holidays are not working days. Put the company name on posters and bills only after the certificate arrives. When is your launch?",
 cap_mg="Private limited registration-nu saadhaarana 7 muthal 15 pravruthi divasam edukkum; avadhi divasangal pravruthi divasamalla. Certificate kittiya shesham maathram poster-ilum bill-ilum company peru iduka. Ningalude launch ennaanu?")

duo("d2324", "cofounders", "B", "office", "ക്യാപിറ്റൽ പേപ്പറിൽ\nമാത്രം. കമ്പനിക്ക്\n150 ദിവസം", [
 ("A","wide","സനലേ, ബോൺസായ് കമ്പനിക്ക് 150 ദിവസം. ഷെയർ പണം പേപ്പറിൽ മാത്രം, ആരും അക്കൗണ്ടിൽ ഇട്ടില്ല."),
 ("V","V","ഹന്നാ, ബിസിനസ് തുടങ്ങൽ പ്രഖ്യാപനം, ഐഎൻസി-20എ, 180 ദിവസത്തിനകം. അതിന് പണം അക്കൗണ്ടിൽ വേണം."),
 ("A","A","വിട്ടുപോയാൽ കമ്പനിക്ക് 50,000 രൂപ പിഴ, അല്ലേ? ഈ ആഴ്ച തന്നെ പണം ഇടാം."),
 ("V","wide","പേപ്പറിലെ പണം പോരാ, അക്കൗണ്ടിൽ വേണം.")],
 "പേപ്പറിലെ പണം പോരാ,\nഅക്കൗണ്ടിൽ വേണം", CTA_AFTER, theme="new", names=("ഹന്ന", "സനൽ"),
 cap_ml="ഐഎൻസി-20എ (ബിസിനസ് തുടങ്ങാനുള്ള പ്രഖ്യാപനം) കമ്പനി തുടങ്ങി 180 ദിവസത്തിനകം ഫയൽ ചെയ്യണം; ഷെയർ പണം കമ്പനി അക്കൗണ്ടിൽ വന്നിരിക്കണം. വിട്ടുപോയാൽ കമ്പനിക്ക് 50,000 രൂപ പിഴ, ഓരോ ഓഫീസർക്കും ദിവസം 1,000 രൂപ (പരമാവധി 1 ലക്ഷം രൂപ). നിങ്ങളുടെ ഷെയർ പണം അക്കൗണ്ടിൽ എത്തിയോ?",
 cap_en="INC-20A (the declaration for commencement of business) must be filed within 180 days of incorporation, after the share money has reached the company's account. If missed, the company faces a Rs 50,000 penalty and each officer in default Rs 1,000 a day, up to Rs 1 lakh. Has your share money reached the account?",
 cap_mg="INC-20A (business thudangaanulla prakhyaapanam) company thudangi 180 divasathinakam file cheyyanam; share panam company account-il vannirikkanam. Vittupoyaal company-kku 50,000 roopa pizha, oro officer-kkum divasam 1,000 roopa (paramaavadhi 1 laksham roopa). Ningalude share panam account-il ethiyo?")
