# Investor batch 07 (30 Nov, 16:17 IST run). Invented names, sectors and towns. Facts only from topics.FACTS_INV.
# No amounts beyond statutory ones, no company values, no promises, no investment advice.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_INVEST, CTA_TERMSHEET, CTA_FUNDING = topics.CTA_INVEST, topics.CTA_TERMSHEET, topics.CTA_FUNDING

# Myth: a signed term sheet means the money is sure -> mostly non-binding
duo("vd047", "founder_raising", "A", "bakery", "ടേം ഷീറ്റ് ഒപ്പിട്ടു.\nലഡ്ഡു വിതരണം കഴിഞ്ഞു.\nപണം ഇതുവരെ വന്നില്ല.", [
 ("A","wide","റിനിലേ, ബേക്കറി ചെയിനിന് ഇൻവെസ്റ്റർ ടേം ഷീറ്റ് ഒപ്പിട്ടു. പണം ഉറപ്പായി, ലഡ്ഡു എടുത്തോ."),
 ("V","V","ഗ്രീഷ്മേ, ടേം ഷീറ്റ് എന്നാൽ എന്താന്ന് അറിയാമോ? ഇരുകൂട്ടരും സമ്മതിച്ച പ്രധാന വ്യവസ്ഥകളുടെ ഒരു ചുരുക്കം മാത്രം."),
 ("A","A","അപ്പോ അത് കരാർ അല്ലേ?"),
 ("V","wide","മിക്ക ഭാഗവും ബാധകമല്ല. രഹസ്യസ്വഭാവം, മറ്റ് ഇൻവെസ്റ്റർമാരെ കാണില്ല എന്ന വാക്ക്, ചെലവ് പോലുള്ളവ മാത്രം ഒപ്പിടുമ്പോൾ മുതൽ ബാധകം."),
 ("A","A","അപ്പോ ലഡ്ഡു SHA ഒപ്പിട്ട്, പണം അക്കൗണ്ടിൽ വന്നിട്ട്."),
 ("V","wide","ടേം ഷീറ്റ് വാഗ്ദാനം, അക്കൗണ്ടിലെ പണം സത്യം.")],
 "ടേം ഷീറ്റ് വാഗ്ദാനം,\nഅക്കൗണ്ടിലെ പണം സത്യം", CTA_TERMSHEET, theme="faq",
 cap_ml="ടേം ഷീറ്റ് ഒപ്പിട്ടാൽ പണം ഉറപ്പ് എന്ന് കരുതിയോ? ടേം ഷീറ്റ് പ്രധാന വ്യവസ്ഥകളുടെ ചുരുക്കമാണ്, മിക്കതും നിയമപരമായി ബാധകമല്ല; രഹസ്യസ്വഭാവം, എക്സ്ക്ലൂസിവിറ്റി, ചെലവ് പോലുള്ളവ മാത്രം ഒപ്പിടുമ്പോൾ മുതൽ ബാധകം. നിങ്ങൾ ആഘോഷിച്ചത് ഏത് ഘട്ടത്തിലാ?",
 cap_en="Think a signed term sheet means the money is certain? A term sheet is a summary of the main terms and is mostly non-binding; only parts like confidentiality, exclusivity (no-shop) and costs bind from signing. At which stage did you celebrate?",
 cap_mg="Term sheet oppittaal paisa urappu ennu karuthiyo? Term sheet pradhaana vyavasthakalude churukkam aanu, mikkathum niyamaparamaayi baadhakamalla; confidentiality, exclusivity, costs pole ullava maathram oppidumbol muthal baadhakam. Ningal aaghoshichathu ethu ghattathila?")

# Mistake: using share money for rent before PAS-3 -> money cannot be used until PAS-3 is filed
duo("vd048", "founder_raising", "B", "office", "\"പണം വന്നല്ലോ,\nവാടക ഇന്ന് തന്നെ\nകൊടുക്കാം\"", [
 ("A","wide","അൻസാറേ, ഇൻവെസ്റ്ററുടെ പണം കമ്പനി അക്കൗണ്ടിൽ എത്തി. ഓഫീസ് വാടക ഇന്ന് തന്നെ കൊടുക്കാം."),
 ("V","V","നീനേ, ഷെയർ അലോട്ട് ചെയ്തോ? PAS-3 ഫയൽ ചെയ്തോ?"),
 ("A","A","PAS-3 എന്താ, പുതിയ ഫോണിന്റെ മോഡലാണോ?"),
 ("V","wide","അലോട്ട്മെന്റ് രജിസ്ട്രാറെ അറിയിക്കുന്ന ഫോം, 15 ദിവസത്തിനുള്ളിൽ. അത് ഫയൽ ചെയ്യും വരെ ആ പണം തൊടരുത്."),
 ("A","A","അപ്പോ വീട്ടുടമയോട് രണ്ടാഴ്ച ക്ഷമിക്കാൻ പറയാം."),
 ("V","wide","ഫോം ആദ്യം, ചെലവ് പിന്നെ.")],
 "ഫോം ആദ്യം,\nചെലവ് പിന്നെ", CTA_FUNDING, theme="faq",
 cap_ml="ഇൻവെസ്റ്ററുടെ പണം വന്ന ഉടനെ വാടക കൊടുക്കാൻ നോക്കിയോ? ഷെയർ അലോട്ട് ചെയ്ത് 15 ദിവസത്തിനുള്ളിൽ PAS-3 (അലോട്ട്മെന്റ് വിവരം രജിസ്ട്രാറെ അറിയിക്കുന്ന ഫോം) ഫയൽ ചെയ്യണം; അതുവരെ ആ പണം ഉപയോഗിക്കാൻ പാടില്ല. നിങ്ങളുടെ PAS-3 ഫയൽ ചെയ്തോ?",
 cap_en="Tried to pay the rent the day investor money arrived? File PAS-3 (the form telling the Registrar about the share allotment) within 15 days of allotment; until it is filed, the money cannot be used. Is your PAS-3 filed?",
 cap_mg="Investor-ude paisa vanna udane vaadaka kodukkaan nokkiyo? Share allot cheythu 15 divasathinullil PAS-3 (allotment vivaram Registrar-e ariyikkunna form) file cheyyanam; athuvare aa paisa upayogikkaan paadilla. Ningalude PAS-3 file cheytho?")

# FAQ: NRI wants dividends back abroad -> repatriation basis needs fair-value price, valuation report, FC-GPR in 30 days
duo("vd049", "nri_investor", "A", "gulfroom", "\"ലാഭം ദുബായിലേക്ക്\nതിരിച്ചു കൊണ്ടുപോകണം\"\nഅപ്പോ കളി മാറും", [
 ("A","wide","സനലേ, നാട്ടിലെ കയർ ഉൽപ്പന്ന കമ്പനിയിൽ ഇടുന്നുണ്ട്. ലാഭം പിന്നീട് ദുബായിലേക്ക് കൊണ്ടുപോകാൻ പറ്റണം."),
 ("V","V","ബിന്ദുവേ, അപ്പോ അത് റിപാട്രിയേഷൻ അടിസ്ഥാനത്തിലുള്ള നിക്ഷേപം. പണം വിദേശത്തേക്ക് തിരിച്ചുകൊണ്ടുപോകാൻ പറ്റുന്ന രീതി."),
 ("A","A","അതിന് എന്തെങ്കിലും പ്രത്യേകം വേണോ?"),
 ("V","wide","ഷെയർ നിരക്ക് ന്യായമൂല്യത്തിൽ താഴെ പാടില്ല, വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം. 30 ദിവസത്തിനുള്ളിൽ RBI-ക്ക് FC-GPR."),
 ("A","A","തിരിച്ചു കൊണ്ടുപോകാൻ ആണെങ്കിൽ, വരുമ്പോൾ തന്നെ കടലാസ് ശരിയാക്കണം."),
 ("V","wide","തിരിച്ചുപോകുന്ന പണത്തിന്, വരുമ്പോൾ തന്നെ രേഖ.")],
 "തിരിച്ചുപോകുന്ന പണത്തിന്,\nവരുമ്പോൾ തന്നെ രേഖ", CTA_INVEST, theme="faq",
 cap_ml="പ്രവാസി നിക്ഷേപകൻ ലാഭം വിദേശത്തേക്ക് കൊണ്ടുപോകാൻ ആഗ്രഹിക്കുന്നുണ്ടോ? റിപാട്രിയേഷൻ അടിസ്ഥാനത്തിൽ ഷെയർ നിരക്ക് ന്യായമൂല്യത്തിൽ താഴെ പാടില്ല (വാല്യുവേഷൻ റിപ്പോർട്ട്), അലോട്ട്മെന്റ് കഴിഞ്ഞ് 30 ദിവസത്തിനുള്ളിൽ RBI-ക്ക് FC-GPR. നിങ്ങളുടെ നിക്ഷേപകർ ഏത് രീതിയിലാ?",
 cap_en="Does your NRI investor want to take returns back abroad? On a repatriation basis, the share rate cannot be below fair value (valuation report), and FC-GPR goes to RBI within 30 days of allotment. Which basis are your investors on?",
 cap_mg="Pravaasi investor laabham videshathekku kondupokaan aagrahikkunnundo? Repatriation basis-il share nirakku nyaayamoolyathil thaazhe paadilla (valuation report), allotment kazhinju 30 divasathinullil RBI-kku FC-GPR. Ningalude investors ethu reethiyila?")

# Mistake: board seat promised in WhatsApp + SHA, but AoA not amended -> SHA rights bind the company only via the AoA
duo("vd050", "founder_raising", "C", "library", "SHA-യിൽ ബോർഡ് സീറ്റ് എഴുതി.\nആർട്ടിക്കിൾസിൽ\nഒരു വരിയുമില്ല.", [
 ("A","wide","ദീപക്കേ, ഇൻവെസ്റ്റർക്ക് ബോർഡ് സീറ്റ് SHA-യിൽ എഴുതിക്കൊടുത്തു. ഇനി പണി തീർന്നല്ലോ?"),
 ("V","V","ലക്ഷ്മീ, ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷൻ മാറ്റിയോ? കമ്പനിയുടെ സ്വന്തം നിയമപുസ്തകം."),
 ("A","A","SHA പോരേ? എല്ലാരും ഒപ്പിട്ടല്ലോ."),
 ("V","wide","SHA-യിലെ അവകാശങ്ങൾ കമ്പനിയെ കെട്ടണമെങ്കിൽ ആർട്ടിക്കിൾസിലും എഴുതണം. അല്ലെങ്കിൽ പിന്നീട് തർക്കം വരുമ്പോൾ പ്രശ്നം."),
 ("A","A","അപ്പോ ഒപ്പ് ഒരു പുസ്തകത്തിൽ, നിയമം വേറൊരു പുസ്തകത്തിൽ."),
 ("V","wide","SHA വാക്ക് കൊടുക്കും, ആർട്ടിക്കിൾസ് അത് പാലിപ്പിക്കും.")],
 "SHA വാക്ക് കൊടുക്കും,\nആർട്ടിക്കിൾസ്\nഅത് പാലിപ്പിക്കും", CTA_INVEST, theme="faq",
 cap_ml="ഇൻവെസ്റ്റർക്ക് ബോർഡ് സീറ്റ് SHA-യിൽ മാത്രം എഴുതിയോ? SHA (ഷെയർഹോൾഡർമാർ തമ്മിലുള്ള കരാർ) അവകാശങ്ങൾ കമ്പനിയെ കെട്ടണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിലും മാറ്റം വരുത്തണം. നിങ്ങളുടെ ആർട്ടിക്കിൾസ് അവസാനം എപ്പോൾ മാറ്റി?",
 cap_en="Wrote the investor's board seat only into the SHA? Rights in an SHA (the agreement between shareholders) bind the company only once the Articles of Association are amended to include them. When were your Articles last amended?",
 cap_mg="Investor-kku board seat SHA-yil maathram ezhuthiyo? SHA (shareholders thammilulla karaar) avakaashangal company-ye kettanamenkil Articles of Association-ilum maattam varuthanam. Ningalude Articles avasaanam eppol maatti?")
