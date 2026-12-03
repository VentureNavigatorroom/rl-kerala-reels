# lean tips 03 (3 Dec, 16:17 refill), theme="tip". CURRICULUM lean angles 1 (write the assumption) and 6 (smallest test: a time and money limit). Facts only from topics.FACTS_LEAN.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("lnt009", "mvp_builder", "A", "library", "ടെസ്റ്റ് ഒരു\nവാക്യത്തിൽ എഴുതാമോ?", [
 ("A", "wide", "അനൂപേ, എന്റെ ടെസ്റ്റ് എന്താണെന്ന് പറയാൻ തന്നെ ബുദ്ധിമുട്ട്."),
 ("V", "V", "ഗ്രീഷ്മേ, ഈ വാക്യം പൂരിപ്പിക്ക്: ഈ ആളുകൾ, ഈ കാര്യം ചെയ്യും, കാരണം ഇത്."),
 ("A", "A", "എങ്ങനെ അറിയും എന്നോ?"),
 ("V", "V", "ഒരു വരി കൂടി: ഇത്ര ദിവസത്തിൽ ഇത്ര പേർ ചെയ്താൽ ശരി. അതാണ് പാസ് മാർക്ക്.")],
 "ഒരു വാക്യം,\nഒരു പാസ് മാർക്ക്", topics.CTA_LEAN, theme="tip",
 cap_ml="ടിപ്പ്: ഓരോ ടെസ്റ്റും രണ്ട് വരിയിൽ എഴുതൂ. ഒന്ന്: ഈ ആളുകൾ ഈ കാര്യം ചെയ്യും, കാരണം ഇത്. രണ്ട്: ഇത്ര ദിവസത്തിൽ ഇത്ര പേർ ചെയ്താൽ ശരി. എഴുതാൻ പറ്റുന്നില്ലെങ്കിൽ ടെസ്റ്റ് ഇനിയും വ്യക്തമല്ല. നിങ്ങളുടെ രണ്ട് വരി എന്താണ്?",
 cap_en="Tip: write every test in two lines. One: these people will do this, because of this. Two: if this many do it within this many days, it's true. If you can't write it, the test isn't clear yet. What are your two lines?",
 cap_mg="Tip: oro test-um randu variyil ezhuthu. Onnu: ee aalukal ee kaaryam cheyyum, kaaranam ithu. Randu: ithra divasathil ithra per cheythaal shari. Ezhuthaan pattunnillenkil test iniyum vyakthamalla. Ningalude randu vari enthaanu?")

duo("lnt010", "app_first_trap", "B", "classroom", "ടെസ്റ്റിന് ഒരു\nഅതിര് വെക്കൂ", [
 ("A", "wide", "ആദർശേ, ചെറിയ ടെസ്റ്റ് എന്ന് തുടങ്ങി. ഇപ്പോൾ രണ്ട് മാസവും നല്ലൊരു തുകയും പോയി."),
 ("V", "V", "നിമ്മീ, തുടങ്ങും മുമ്പ് രണ്ട് അതിര് എഴുതിയിരുന്നോ? എത്ര ദിവസം, എത്ര പണം."),
 ("A", "A", "ഇല്ല. പോകുന്ന പോലെ പോയി."),
 ("V", "V", "അടുത്ത ടെസ്റ്റിന് മുമ്പ് എഴുത്. അതിര് എത്തിയാൽ നിർത്തി ഫലം നോക്ക്. പിന്നെ തീരുമാനിക്ക്.")],
 "സമയത്തിനും പണത്തിനും\nഅതിര്", topics.CTA_LEAN, theme="tip",
 cap_ml="ടിപ്പ്: ചെറിയ ടെസ്റ്റ് പതുക്കെ വലിയ ചെലവാകാതിരിക്കാൻ തുടങ്ങും മുമ്പ് രണ്ട് അതിര് എഴുതൂ: എത്ര ദിവസം, എത്ര പണം. അതിര് എത്തിയാൽ നിർത്തി ഫലം നോക്കൂ: തുടരണോ, ഒന്ന് മാറ്റണോ, പിവറ്റ് ചെയ്യണോ. നിങ്ങളുടെ ടെസ്റ്റിന് അതിരുണ്ടോ?",
 cap_en="Tip: so a small test doesn't quietly become a big expense, write two limits before you start: how many days and how much money. When you hit a limit, stop and look at the result: continue, change one thing, or pivot. Does your test have limits?",
 cap_mg="Tip: cheriya test pathukke valiya chelavaakaathirikkaan thudangum mumbu randu athiru ezhuthu: ethra divasam, ethra panam. Athiru etthiyaal nirtthi phalam nokku: thudaranno, onnu maattano, pivot cheyyano. Ningalude test-inu athirundo?")
