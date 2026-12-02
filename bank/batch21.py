# Script bank, batch 21 (3 Dec). One new situation for each angle of the co map in bank/CURRICULUM.md: equity only in a Pvt Ltd,
# 2 directors with one resident, 7-15 working days, no minimum capital, name similar to an existing company, name vs trademark,
# restricted words, home office NOC, first auditor, INC-20A, zero-revenue filings, NRI director. Facts only from batch01's list.
# Invented names, sectors and towns; no fee or price of ours.
import importlib.util, os
_b1 = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b1); _b1.loader.exec_module(_m)
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = _m.CTA_START, _m.CTA_NAME, _m.CTA_AFTER, _m.CTA_DOCS

S = []
def duo(id, segment, bucket, scene, hook, lines, end, cta, names=None, sound=None, **kw):
    d = dict(id=id, kind="duo3d", scene=scene, names=names, segment=segment, bucket=bucket, hook=hook, lines=lines, end=end, cta=cta, **kw)
    if sound: d["sound"] = sound
    S.append(d)

duo("d2301", "proprietor", "A", "office", "ഡ്രോൺ സ്പ്രേയിംഗ്.\nഅമ്മാവൻ ചോദിച്ചു:\n\"എനിക്ക് 10% ഷെയർ?\"", [
 ("A","wide","രാഹുലേ, പാടത്ത് ഡ്രോൺ വെച്ച് മരുന്ന് തളിക്കുന്ന എന്റെ സർവീസിൽ അമ്മാവന് പണം ഇടണം. പത്ത് ശതമാനം ഷെയർ കൊടുക്കാം."),
 ("V","V","നേഹേ, ഇപ്പോൾ നീ പ്രൊപ്രൈറ്റർഷിപ്പ് അല്ലേ? അതിൽ ഷെയർ എന്ന ഒന്നില്ല. ബിസിനസും നീയും ഒന്നാണ്."),
 ("A","A","അപ്പോ ഷെയർ കൊടുക്കാൻ എന്ത് വേണം?"),
 ("V","V","പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി. ഇക്വിറ്റി, അതായത് ഷെയർ കൊടുത്ത് പണം എടുക്കാൻ പറ്റുന്നത് അതിന് മാത്രം. എൽഎൽപിക്കും പറ്റില്ല."),
 ("A","wide","ആദ്യം കമ്പനി, പിന്നെ അമ്മാവന്റെ ഷെയർ."),
 ("V","wide","ഷെയർ വേണേൽ കമ്പനി വേണം.")],
 "ഷെയർ വേണേൽ\nകമ്പനി വേണം", CTA_START, theme="faq",
 cap_ml="പ്രൊപ്രൈറ്റർഷിപ്പിലോ പാർട്ണർഷിപ്പിലോ എൽഎൽപിയിലോ ഇക്വിറ്റി (ഷെയർ) കൊടുത്ത് പണം എടുക്കാൻ പറ്റില്ല; അതിന് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം. ബന്ധുക്കൾ ഷെയർ ചോദിച്ചാലും ഇത് തന്നെ നിയമം. നിങ്ങളുടെ ബിസിനസ് ഏത് തരത്തിലാണ്?",
 cap_en="A proprietorship, partnership or LLP cannot take equity investment by giving shares; that needs a private limited company. The rule is the same when a relative asks for shares. What form is your business in?",
 cap_mg="Proprietorship-ilo partnership-ilo LLP-yilo equity (share) koduthu panam edukkaan pattilla; athinu private limited company venam. Bandhukkal share chodichaalum ithu thanne niyamam. Ningalude business ethu roopathilaanu?")

duo("d2302", "cofounders", "B", "library", "രണ്ട് സഹോദരിമാർ.\nരണ്ടുപേരും\nകാനഡയിലേക്ക്", [
 ("V","V","ഗ്രീഷ്മേ, നിന്റെയും ചേച്ചിയുടെയും കഥകളി മേക്കപ്പ് കിറ്റ് കമ്പനിക്ക് പേപ്പർ റെഡിയായോ?"),
 ("A","A","അനൂപേ, ഒരു പ്രശ്നം. ഞങ്ങൾ രണ്ടുപേരും അടുത്ത മാസം കാനഡയിലേക്ക് പോകുന്നു. ഡയറക്ടർമാർ രണ്ടും പുറത്ത്."),
 ("V","V","പ്രവാസികൾക്ക് ഡയറക്ടറും ഷെയർഹോൾഡറും ആകാം. പക്ഷേ ഒരു ഡയറക്ടറെങ്കിലും ഇന്ത്യയിൽ താമസിക്കുന്ന ആളാകണം."),
 ("A","A","അപ്പോ നാട്ടിലുള്ള അനിയനെ മൂന്നാം ഡയറക്ടർ ആക്കാം."),
 ("V","wide","കുറഞ്ഞത് രണ്ട് ഡയറക്ടർ, അതിൽ ഒരാൾ നാട്ടിൽ."),
 ("A","wide","കിറ്റ് പറക്കും, കമ്പനി നാട്ടിൽ നിൽക്കും.")],
 "കിറ്റ് പറക്കും,\nകമ്പനി നാട്ടിൽ", CTA_START, theme="new",
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡിന് കുറഞ്ഞത് 2 ഡയറക്ടർ വേണം; പ്രവാസികൾക്കും ഡയറക്ടർ ആകാം, പക്ഷേ ഒരാളെങ്കിലും ഇന്ത്യയിൽ താമസിക്കുന്ന (റെസിഡന്റ്) ഡയറക്ടർ ആകണം. എല്ലാവരും വിദേശത്തേക്ക് പോകുന്നെങ്കിൽ ആദ്യം ഇത് തീരുമാനിക്കുക. നിങ്ങളുടെ റെസിഡന്റ് ഡയറക്ടർ ആരാണ്?",
 cap_en="A private limited company needs at least 2 directors; NRIs can be directors, but at least one director must be resident in India. If all the founders are moving abroad, settle this first. Who is your resident director?",
 cap_mg="Private limited-nu kuranjathu 2 director venam; pravaasikalkkum director aakaam, pakshe oraalenkilum Indiayil thaamasikkunna (resident) director aakanam. Ellaavarum videshathekku pokunnenkil aadyam ithu theerumaanikkuka. Ningalude resident director aaraanu?")

duo("d2303", "freelancer", "A", "classroom", "കോളേജ് ഫെസ്റ്റിന്റെ\nലൈറ്റിംഗ് ടെൻഡർ.\nഅടയ്ക്കുന്നത് 6 ദിവസത്തിൽ", [
 ("A","wide","ആദർശേ, കോളേജ് ഫെസ്റ്റിന്റെ സ്റ്റേജ് ലൈറ്റിംഗ് ടെൻഡറിന് കമ്പനി വേണം. ആറ് ദിവസമേ ഉള്ളൂ. നാളെ കമ്പനി എടുക്കാം."),
 ("V","V","നിമ്മീ, പ്രൈവറ്റ് ലിമിറ്റഡ് രജിസ്ട്രേഷന് സാധാരണ ഏഴ് മുതൽ പതിനഞ്ച് പ്രവൃത്തി ദിവസം എടുക്കും. നാളെ കിട്ടില്ല."),
 ("A","A","അപ്പോ ഈ ടെൻഡർ പോയോ?"),
 ("V","V","ഈ തവണ അവരോട് ചോദിക്ക്, ഇപ്പോഴത്തെ നിലയിൽ പറ്റുമോ എന്ന്. പക്ഷേ അടുത്ത സീസണിന് മുമ്പേ രജിസ്ട്രേഷൻ തുടങ്ങ്."),
 ("A","wide","ടെൻഡർ വരുമ്പോഴല്ല, അതിന് മുമ്പേ."),
 ("V","wide","ലൈറ്റ് ഇടും മുമ്പ് വയറിംഗ്.")],
 "ലൈറ്റ് ഇടും മുമ്പ്\nവയറിംഗ്", CTA_DOCS, theme="new",
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് രജിസ്ട്രേഷന് സാധാരണ 7 മുതൽ 15 പ്രവൃത്തി ദിവസം എടുക്കും, അതുകൊണ്ട് ടെൻഡറോ വലിയ ഓർഡറോ വരുന്നതിന് മുമ്പേ തുടങ്ങുക. ഡോക്യുമെന്റുകൾ നേരത്തെ റെഡിയാക്കി വെക്കുക. നിങ്ങളുടെ അടുത്ത സീസൺ എപ്പോഴാണ്?",
 cap_en="Private limited company registration usually takes about 7-15 working days, so start before the tender or the big order arrives. Keep your documents ready early. When is your next season?",
 cap_mg="Private limited registration-nu saadhaarana 7 muthal 15 pravruthi divasam edukkum, athukondu tender-o valiya order-o varunnathinu munpe thudanguka. Documents nerathe ready aakki vekkuka. Ningalude aduttha season eppozhaanu?")

duo("d2304", "salaried", "B", "home", "\"കമ്പനി തുടങ്ങാൻ\nബാങ്കിൽ 10 ലക്ഷം\nകാണിക്കണം\"", [
 ("V","V","സ്നേഹേ, കുട്ടികൾക്ക് കോഡിംഗ് ട്യൂഷൻ കമ്പനി ആക്കുന്നതിന് മുമ്പ് പത്ത് ലക്ഷം കാണിക്കണം എന്ന് അച്ഛൻ പറയുന്നു."),
 ("A","A","അരുണേ, പ്രൈവറ്റ് ലിമിറ്റഡിന് ഇപ്പോൾ മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ എന്ന നിബന്ധനയില്ല."),
 ("V","V","പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ എന്നാൽ?"),
 ("A","A","ഷെയർഹോൾഡർമാർ ഷെയറിനായി കമ്പനിക്ക് ശരിക്കും അടയ്ക്കുന്ന പണം. ബിസിനസിന് വേണ്ടത്ര മതി. പക്ഷേ പറഞ്ഞത് അക്കൗണ്ടിൽ വരണം."),
 ("V","wide","അച്ഛനോട് പറയാം, ലക്ഷങ്ങളല്ല, പ്ലാനാണ് വേണ്ടത്."),
 ("A","wide","ചെറുതായി തുടങ്ങാം, ശരിയായി തുടങ്ങാം.")],
 "ചെറുതായി തുടങ്ങാം,\nശരിയായി തുടങ്ങാം", CTA_START, theme="faq",
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ (ഷെയറിനായി ഉടമകൾ ശരിക്കും അടയ്ക്കുന്ന പണം) നിബന്ധനയില്ല. ബിസിനസിന് വേണ്ട തുക മതി, പക്ഷേ പറഞ്ഞ തുക കമ്പനി അക്കൗണ്ടിൽ വരണം. ഈ തെറ്റിദ്ധാരണ നിങ്ങൾ കേട്ടിട്ടുണ്ടോ?",
 cap_en="A private limited company has no minimum paid-up capital (the money owners actually pay in for their shares). What the business needs is enough, but the amount promised must reach the company's account. Have you heard this myth?",
 cap_mg="Private limited company-kku minimum paid-up capital (share-inaayi udamakal sharikkum adaykkunna panam) nibandhanayilla. Business-nu venda thuka mathi, pakshe paranja thuka company account-il varanam. Ee thettiddhaarana ningal kettittundo?")

duo("d2305", "solo", "A", "beach", "\"കടൽക്കാറ്റ് ഫ്രൈഡ്\nചിക്കൻ\" പേര് റെഡി.\nപിന്നെ ഒരു തിരച്ചിൽ", [
 ("A","wide","നിഖിലേ, എന്റെ ബീച്ച് ഫ്രൈഡ് ചിക്കൻ സ്റ്റാളിന് പേര് റെഡി. ബോർഡ് അടിക്കാൻ കൊടുക്കട്ടെ?"),
 ("V","V","ദിവ്യേ, നിൽക്ക്. എംസിഎ, അതായത് കമ്പനികളുടെ കാര്യം നോക്കുന്ന മന്ത്രാലയത്തിന്റെ സൈറ്റിൽ ആദ്യം തിരയ്."),
 ("A","A","തിരഞ്ഞു. ഒരു അക്ഷരം മാത്രം വ്യത്യാസമുള്ള ഒരു കമ്പനി ഉണ്ട്!"),
 ("V","V","എന്നാൽ ആ പേര് റിജക്ട് ആകാം. നിലവിലുള്ള കമ്പനിയുടെയോ എൽഎൽപിയുടെയോ പേരിനോട് സാമ്യം വന്നാൽ കിട്ടില്ല."),
 ("A","wide","ബോർഡിന് മുമ്പ് തിരച്ചിൽ."),
 ("V","wide","ഒരക്ഷരം മതി, പേര് പോകാൻ.")],
 "ഒരക്ഷരം മതി,\nപേര് പോകാൻ", CTA_NAME, theme="faq",
 cap_ml="നിലവിലുള്ള ഒരു കമ്പനിയുടെയോ എൽഎൽപിയുടെയോ പേരിനോട് സാമ്യമുള്ള പേര് റിജക്ട് ആകാം, ഒരക്ഷരം മാറ്റിയാലും. ബോർഡും കാർഡും അടിക്കും മുമ്പ് എംസിഎ (കോർപ്പറേറ്റ് കാര്യ മന്ത്രാലയം) സൈറ്റിൽ തിരയുക. നിങ്ങൾ പേര് തിരഞ്ഞോ?",
 cap_en="A name similar to an existing company or LLP can be rejected, even if you change one letter. Search the MCA (Ministry of Corporate Affairs) site before you print boards and cards. Did you search your name?",
 cap_mg="Nilavilulla oru company-yudeyo LLP-yudeyo perinodu saamyamulla peru reject aakaam, oraksharam maattiyaalum. Board-um card-um adikkum munpu MCA (Corporate Affairs Ministry) site-il thirayuka. Ningal peru thiranjo?")

duo("d2306", "freelancer", "B", "metro", "പേരിന് എംസിഎയിൽ\nഓക്കെ. പക്ഷേ ആ\nപേര് വേറൊരു ബ്രാൻഡ്", [
 ("V","V","അഞ്ജലീ, എന്റെ യോഗ ആപ്പ് കമ്പനിയുടെ പേര് ഒരു കമ്പനിക്കും ഇല്ല. അപ്പോ സേഫ് അല്ലേ?"),
 ("A","A","കിരണേ, അത് മാത്രം പോരാ. ആ പേര് ആരെങ്കിലും ട്രേഡ്മാർക്ക് ആയി എടുത്തിട്ടുണ്ടോ എന്നും നോക്കണം."),
 ("V","V","ട്രേഡ്മാർക്ക് എന്നാൽ ബ്രാൻഡ് പേരിന്റെ സംരക്ഷണം, അല്ലേ?"),
 ("A","A","അതെ. ഒരു ട്രേഡ്മാർക്കുമായി ഇടിക്കുന്ന പേരും റിജക്ട് ആകാം. പിന്നീട് പ്രശ്നവും വരാം."),
 ("V","wide","രണ്ട് ഇടത്തും തിരയണം."),
 ("A","wide","കമ്പനി ലിസ്റ്റും ബ്രാൻഡ് ലിസ്റ്റും.")],
 "കമ്പനി ലിസ്റ്റും\nബ്രാൻഡ് ലിസ്റ്റും", CTA_NAME, theme="faq",
 cap_ml="കമ്പനി പേര് മറ്റൊരു കമ്പനിക്ക് ഇല്ലെന്ന് നോക്കിയാൽ മാത്രം പോരാ; നിലവിലുള്ള ട്രേഡ്മാർക്കുമായി (ബ്രാൻഡ് പേരിന്റെ നിയമ സംരക്ഷണം) ഇടിക്കുന്ന പേരും റിജക്ട് ആകാം. കമ്പനി ലിസ്റ്റും ട്രേഡ്മാർക്ക് ലിസ്റ്റും തിരയുക. നിങ്ങൾ രണ്ടും നോക്കിയോ?",
 cap_en="Checking that no other company has the name is not enough; a name that clashes with an existing trademark (legal protection for a brand name) can also be rejected. Search both the company list and the trademark list. Did you check both?",
 cap_mg="Company peru mattoru company-kku illennu nokkiyaal maathram poraa; nilavilulla trademark-umaayi idikkunna perum reject aakaam. Company list-um trademark list-um thirayuka. Ningal randum nokkiyo?")

duo("d2307", "proprietor", "A", "gym", "ക്ലെയിം പേപ്പർ\nസഹായം. പേരിൽ\n\"ഇൻഷുറൻസ്\" വേണം", [
 ("A","wide","ജസ്റ്റിനേ, വണ്ടി ആക്സിഡന്റ് ക്ലെയിമിന്റെ പേപ്പർ ശരിയാക്കാൻ ഞാൻ സഹായിക്കുന്നു. കമ്പനി പേരിൽ ഇൻഷുറൻസ് എന്ന് ഇടാം."),
 ("V","V","റിയേ, ഇൻഷുറൻസ്, ബാങ്ക് പോലുള്ളവ നിയന്ത്രിത വാക്കുകളാണ്. ആ ബിസിനസിനുള്ള അനുമതി ഇല്ലാതെ ഇട്ടാൽ പേര് റിജക്ട് ആകാം."),
 ("A","A","പക്ഷേ ആളുകൾക്ക് മനസ്സിലാകണ്ടേ?"),
 ("V","V","നീ ചെയ്യുന്ന ജോലി പറയുന്ന പേര് നോക്ക്. ക്ലെയിം, പേപ്പർ, സഹായം. അതാണ് സത്യവും."),
 ("A","wide","വലിയ വാക്കല്ല, ശരിയായ വാക്ക്."),
 ("V","wide","പേര് പറയട്ടെ, നീ ചെയ്യുന്നത്.")],
 "വലിയ വാക്കല്ല,\nശരിയായ വാക്ക്", CTA_NAME, theme="new",
 cap_ml="ഇൻഷുറൻസ്, ബാങ്ക് പോലുള്ള നിയന്ത്രിത വാക്കുകൾ ആ ബിസിനസിനുള്ള അനുമതി ഇല്ലാതെ കമ്പനി പേരിൽ ഇട്ടാൽ പേര് റിജക്ട് ആകാം. നിങ്ങൾ ചെയ്യുന്ന ജോലി ശരിയായി പറയുന്ന പേര് തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ പേരിൽ ഇത്തരം വാക്ക് ഉണ്ടോ?",
 cap_en="Restricted words such as Insurance or Bank in a company name can get it rejected if you don't have approval for that business. Pick a name that honestly says what you do. Does your name have such a word?",
 cap_mg="Insurance, bank polulla niyanthritha vaakkukal aa business-inulla anumathi illaathe company peril ittaal peru reject aakaam. Ningal cheyyunna joli shariyaayi parayunna peru theranjedukkuka. Ningalude peril itharam vaakku undo?")

duo("d2308", "solo", "B", "rooftop", "വീട് അമ്മൂമ്മയുടെ\nപേരിൽ. ഓഫീസ്\nഅഡ്രസ് ഇവിടെ?", [
 ("V","V","ആര്യേ, എന്റെ വോയ്സ്-ഓവർ സ്റ്റുഡിയോ കമ്പനിക്ക് വീട്ടിലെ ടെറസ് റൂം ഓഫീസ് ആക്കാം. പക്ഷേ വീട് അമ്മൂമ്മയുടെ പേരിലാണ്."),
 ("A","A","ശ്യാമേ, വീട്ടിലെ അഡ്രസ് രജിസ്റ്റേർഡ് ഓഫീസ് ആക്കാം. ഉടമയായ അമ്മൂമ്മയുടെ എൻഒസി, അതായത് എതിർപ്പില്ല എന്ന കത്ത് വേണം."),
 ("V","V","വേറെ എന്തെങ്കിലും?"),
 ("A","A","അടുത്തിടെയുള്ള ഒരു കറന്റ് ബില്ലോ വെള്ളത്തിന്റെ ബില്ലോ. അമ്മൂമ്മയുടെ ഒപ്പ് ഇന്ന് തന്നെ വാങ്ങിക്കോ."),
 ("V","wide","അമ്മൂമ്മയ്ക്ക് ഒരു ലഡ്ഡു, എനിക്ക് ഒരു ഓഫീസ്."),
 ("A","wide","ഒരു ഒപ്പ്, ഒരു ബിൽ, ഒരു ഓഫീസ്.")],
 "ഒരു ഒപ്പ്, ഒരു ബിൽ,\nഒരു ഓഫീസ്", CTA_DOCS, theme="faq",
 cap_ml="വീട്ടിലെ അഡ്രസ് കമ്പനിയുടെ രജിസ്റ്റേർഡ് ഓഫീസ് ആക്കാം: വീടിന്റെ ഉടമയുടെ എൻഒസി (എതിർപ്പില്ലെന്ന കത്ത്), അടുത്തിടെയുള്ള ഒരു യൂട്ടിലിറ്റി ബിൽ (കറന്റ്, വെള്ളം) വേണം. വീട് മറ്റൊരാളുടെ പേരിലാണെങ്കിൽ അവരുടെ ഒപ്പ് നേരത്തെ വാങ്ങുക. നിങ്ങളുടെ ഓഫീസ് എവിടെയാണ്?",
 cap_en="Your home address can be the company's registered office with the owner's NOC (a no-objection letter) and a recent utility bill such as electricity or water. If the house is in someone else's name, get their signature early. Where is your office?",
 cap_mg="Veettile address company-yude registered office aakkaam: veedinte udamayude NOC (ethirppillenna kathu), adutthideyulla oru utility bill (current, vellam) venam. Veedu mattoraalude perilaanenkil avarude oppu nerathe vaanguka. Ningalude office evideyaanu?")

duo("d2309", "cofounders", "A", "hospital", "കമ്പനി കിട്ടിയിട്ട്\n25 ദിവസം.\nഓഡിറ്റർ ആര്?", [
 ("A","wide","ജോസഫേ, ഞങ്ങളുടെ ഫിസിയോ ഹോം വിസിറ്റ് കമ്പനി കിട്ടിയിട്ട് 25 ദിവസം. ഓഡിറ്ററെ വർഷാവസാനം നോക്കാം എന്ന് വിചാരിച്ചു."),
 ("V","V","ലക്ഷ്മീ, പറ്റില്ല. കമ്പനി തുടങ്ങി 30 ദിവസത്തിനുള്ളിൽ ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം. ഇനി അഞ്ച് ദിവസമേ ഉള്ളൂ."),
 ("A","A","ഓഡിറ്റർ എന്നാൽ ആരാ?"),
 ("V","V","കമ്പനിയുടെ കണക്ക് പുറത്ത് നിന്ന് പരിശോധിക്കുന്ന ചാർട്ടേഡ് അക്കൗണ്ടന്റ്. ഈ ആഴ്ച തന്നെ ഒരാളെ കണ്ട് ഉറപ്പിക്ക്."),
 ("A","wide","രോഗിക്ക് മാത്രമല്ല, കമ്പനിക്കും ചെക്കപ്പ്."),
 ("V","wide","30 ദിവസം, ഒരു ഓഡിറ്റർ.")],
 "30 ദിവസം,\nഒരു ഓഡിറ്റർ", CTA_AFTER, theme="new",
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങി 30 ദിവസത്തിനുള്ളിൽ ആദ്യ ഓഡിറ്ററെ (കണക്ക് പുറത്ത് നിന്ന് പരിശോധിക്കുന്ന ചാർട്ടേഡ് അക്കൗണ്ടന്റ്) നിയമിക്കണം. വർഷാവസാനം വരെ കാത്തിരിക്കരുത്. നിങ്ങളുടെ കമ്പനി കിട്ടിയിട്ട് എത്ര ദിവസമായി?",
 cap_en="A private limited company must appoint its first auditor (an outside chartered accountant who checks the accounts) within 30 days of incorporation. Don't wait until the year ends. How many days old is your company?",
 cap_mg="Private limited company roopeekarichu 30 divasathinullil aadya auditor-e (kanakku purathu ninnu parishodhikkunna chartered accountant) niyamikkanam. Varshaavasaanam vare kaathirikkaruth. Ningalude company kittiyittu ethra divasamaayi?")

duo("d2310", "salaried", "B", "office", "ജോലിക്കൊപ്പം\nഹെർബൽ സോപ്പ് കമ്പനി.\nദിവസം 160", [
 ("V","V","നേഹേ, ജോലിക്കൊപ്പം ഭാര്യയുമായി ചേർന്ന് ഹെർബൽ സോപ്പ് കമ്പനി തുടങ്ങി. 160 ദിവസമായി. ഇനി എന്തെങ്കിലും ബാക്കിയുണ്ടോ?"),
 ("A","A","രാഹുലേ, ഐഎൻസി-20എ ചെയ്തോ? ഷെയർ പണം കമ്പനി അക്കൗണ്ടിൽ വന്നെന്ന് കാണിച്ച് ബിസിനസ് തുടങ്ങാനുള്ള പ്രഖ്യാപനം. 180 ദിവസത്തിനകം വേണം."),
 ("V","V","വിട്ടുപോയാൽ?"),
 ("A","A","കമ്പനിക്ക് 50,000 രൂപ പിഴ. ഓരോ ഓഫീസർക്കും ദിവസം 1,000 രൂപ, പരമാവധി 1 ലക്ഷം രൂപ വരെ."),
 ("V","wide","ഇരുപത് ദിവസം ബാക്കി. ഈ ആഴ്ച തന്നെ."),
 ("A","wide","സോപ്പ് പതയട്ടെ, പിഴ പതയണ്ട.")],
 "സോപ്പ് പതയട്ടെ,\nപിഴ പതയണ്ട", CTA_AFTER, theme="new",
 cap_ml="ഐഎൻസി-20എ (ബിസിനസ് തുടങ്ങാനുള്ള പ്രഖ്യാപനം) കമ്പനി തുടങ്ങി 180 ദിവസത്തിനകം ഫയൽ ചെയ്യണം. വിട്ടുപോയാൽ കമ്പനിക്ക് 50,000 രൂപ പിഴ, ഓരോ ഓഫീസർക്കും ദിവസം 1,000 രൂപ (പരമാവധി 1 ലക്ഷം രൂപ). നിങ്ങളുടെ കമ്പനിക്ക് എത്ര ദിവസമായി?",
 cap_en="INC-20A (the declaration for commencement of business) must be filed within 180 days of incorporation. If it is missed, the company faces a Rs 50,000 penalty and each officer in default Rs 1,000 a day, up to Rs 1 lakh. How old is your company?",
 cap_mg="INC-20A (business thudangaanulla prakhyaapanam) company roopeekarichu 180 divasathinakam file cheyyanam. Vittupoyaal company-kku 50,000 roopa pizha, oro officer-kkum divasam 1,000 roopa (paramaavadhi 1 laksham roopa). Ningalude company-kku ethra divasamaayi?")

duo("d2311", "solo", "A", "classroom", "\"ഒരു വർഷം ഒരു\nഓർഡറും ഇല്ല.\nഫയലിംഗ് എന്തിന്?\"", [
 ("A","wide","ആദർശേ, എന്റെ ഫോസിൽ ആഭരണ കമ്പനിക്ക് ഈ വർഷം ഒരു ഓർഡറും വന്നില്ല. അപ്പോ ആനുവൽ ഫയലിംഗ് വേണ്ടല്ലോ."),
 ("V","V","നിമ്മീ, വേണം. വരുമാനം പൂജ്യമായാലും കമ്പനി ഉള്ളിടത്തോളം വർഷാവർഷം ഫയലിംഗ് ഉണ്ട്."),
 ("A","A","ചെയ്തില്ലെങ്കിൽ?"),
 ("V","V","ഓരോ ഫോമിനും ദിവസം 100 രൂപ വൈകൽ തുക. വർഷം കഴിയുമ്പോൾ അത് ഓർഡറിനേക്കാൾ വലുതാകും."),
 ("A","wide","വരുമാനം ഉറങ്ങിയാലും ഫയലിംഗ് ഉണരണം."),
 ("V","wide","കമ്പനി ഉണ്ടെങ്കിൽ ഫയലിംഗ് ഉണ്ട്.")],
 "കമ്പനി ഉണ്ടെങ്കിൽ\nഫയലിംഗ് ഉണ്ട്", CTA_AFTER, theme="faq",
 cap_ml="വരുമാനം പൂജ്യമായാലും പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ഓരോ വർഷവും ആനുവൽ ഫയലിംഗ് ചെയ്യണം. വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ വീതം കൂടും. നിങ്ങളുടെ കമ്പനിയുടെ ഫയലിംഗ് കഴിഞ്ഞോ?",
 cap_en="A private limited company must do its annual filings every year, even with zero revenue. If late, Rs 100 per day per form keeps adding up. Are your company's filings done?",
 cap_mg="Varumaanam poojyamaayaalum private limited company oro varshavum annual filing cheyyanam. Vaikiyaal oro form-inum divasam 100 roopa veetham koodum. Ningalude company-yude filing kazhinjo?")

duo("d2312", "nri", "B", "home", "കപ്പലിൽ 9 മാസം.\nനാട്ടിൽ കമ്പനിക്ക്\nഡയറക്ടർ ആകാമോ?", [
 ("V","V","സ്നേഹേ, ഞാൻ വർഷത്തിൽ ഒമ്പത് മാസം കപ്പലിലാണ്. നിന്റെ മ്യൂറൽ പെയിന്റിംഗ് ക്ലാസ് കമ്പനിയിൽ എനിക്കും ഡയറക്ടർ ആകാമോ?"),
 ("A","A","അരുണേ, ആകാം. പ്രവാസിക്കും ഇന്ത്യൻ പ്രൈവറ്റ് ലിമിറ്റഡിൽ ഡയറക്ടറും ഷെയർഹോൾഡറും ആകാം."),
 ("V","V","അപ്പോ രണ്ടുപേരും ഡയറക്ടർ. പ്രശ്നം തീർന്നു."),
 ("A","A","ഒരു കാര്യം: ഒരു ഡയറക്ടറെങ്കിലും ഇന്ത്യയിൽ താമസിക്കുന്ന ആളാകണം. ഞാൻ നാട്ടിലുണ്ട്, അത് ഞാനാകാം."),
 ("V","wide","ഞാൻ കടലിൽ, നീ കരയിൽ."),
 ("A","wide","കമ്പനി രണ്ടിടത്തും ഓടും.")],
 "ഞാൻ കടലിൽ,\nനീ കരയിൽ", CTA_START, theme="new",
 cap_ml="പ്രവാസികൾക്ക് (എൻആർഐ) ഇന്ത്യൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയിൽ ഡയറക്ടറും ഷെയർഹോൾഡറും ആകാം. പക്ഷേ ഒരു ഡയറക്ടറെങ്കിലും ഇന്ത്യയിൽ താമസിക്കുന്ന ആളാകണം. നിങ്ങളുടെ കുടുംബത്തിൽ ആരാണ് വിദേശത്ത്?",
 cap_en="NRIs can be directors and shareholders of an Indian private limited company. But at least one director must be resident in India. Who in your family is abroad?",
 cap_mg="Pravaasikalkku (NRI) Indian private limited company-yil director-um shareholder-um aakaam. Pakshe oru director-enkilum Indiayil thaamasikkunna aalaakanam. Ningalude kudumbathil aaraanu videshathu?")
