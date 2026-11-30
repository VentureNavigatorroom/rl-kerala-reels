# iec batch10.py (1 Dec, 04:17 run). "What is X?" explainers: DGFT, Foreign Trade Policy, Status Holder.
# Facts only from topics.FACTS_IEC. Never promise an incentive; never say service exporters get a cash or 7% benefit today.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_IEC, CTA_EXPORT = topics.CTA_IEC, topics.CTA_EXPORT

duo("ied102", "importer", "A", "airport", "\"ഡിജിഎഫ്ടി?\nകസ്റ്റംസ് ഓഫീസ്\nതന്നെയല്ലേ?\"", [
 ("A","wide","റഫീഖേ, ഈന്തപ്പഴം ഇറക്കാൻ ഐഇസി വേണം, ഡിജിഎഫ്ടിയിൽ എടുക്കണം എന്ന്. അത് കസ്റ്റംസ് അല്ലേ?"),
 ("V","V","ഷമീറേ, അല്ല. ഡിജിഎഫ്ടി എന്നാൽ ഡയറക്ടറേറ്റ് ജനറൽ ഓഫ് ഫോറിൻ ട്രേഡ്. വിദേശ വ്യാപാരം നോക്കുന്ന കേന്ദ്ര ഓഫീസ്."),
 ("A","A","ഐഇസി അവർ തരും, പിന്നെ കസ്റ്റംസോ?"),
 ("V","V","ചരക്ക് അതിർത്തി കടക്കുമ്പോൾ കസ്റ്റംസ്. അവരും ബാങ്കും ഐഇസി ചോദിക്കും. ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ച 10 അക്ക നമ്പർ."),
 ("A","wide","അപ്പോ നമ്പർ ഡിജിഎഫ്ടി, പരിശോധന കസ്റ്റംസ്."),
 ("V","wide","നമ്പർ ഒരിടത്ത്, ചരക്ക് മറ്റൊരിടത്ത്.")],
 "നമ്പർ ഡിജിഎഫ്ടി,\nപരിശോധന കസ്റ്റംസ്", CTA_IEC, theme="faq",
 cap_ml="ഡിജിഎഫ്ടി (ഡയറക്ടറേറ്റ് ജനറൽ ഓഫ് ഫോറിൻ ട്രേഡ്) ആണ് ഐഇസി (ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്) തരുന്നത്. ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ച 10 അക്ക നമ്പർ; കസ്റ്റംസും ബാങ്കും ചോദിക്കും. ഇറക്കുമതി ആലോചിക്കുന്നുണ്ടോ?",
 cap_en="DGFT (Directorate General of Foreign Trade) issues the IEC (Import Export Code), a 10-digit number linked to your business PAN. Customs and banks ask for it. Planning to import?",
 cap_mg="DGFT (Directorate General of Foreign Trade) aanu IEC (Import Export Code) tharunnathu. Business PAN-umaayi bandhippicha 10 akka number; customs-um bank-um chodikkum. Irakkumathi aalochikkunnundo?")

duo("ied103", "service_export", "B", "office", "\"ഫോറിൻ ട്രേഡ്\nപോളിസി? അത്\nവലിയ കമ്പനിക്കല്ലേ?\"", [
 ("A","wide","രാഹുലേ, വിദേശ ക്ലയന്റിന് ഡിസൈൻ ചെയ്തു കൊടുക്കുന്നു. ഫോറിൻ ട്രേഡ് പോളിസി എന്നൊക്കെ വലിയ കമ്പനിക്കല്ലേ?"),
 ("V","V","നേഹേ, ഫോറിൻ ട്രേഡ് പോളിസി എന്നാൽ കയറ്റുമതിക്കും ഇറക്കുമതിക്കും കേന്ദ്രം വെക്കുന്ന നിയമങ്ങളും ആനുകൂല്യങ്ങളും."),
 ("A","A","എനിക്ക് ഐഇസി വേണോ?"),
 ("V","V","സേവനത്തിന് പോളിസിയിലെ ആനുകൂല്യം എടുക്കുന്നുണ്ടെങ്കിൽ വേണം. സേവനം ചെയ്യുന്ന ദിവസം തന്നെ ഐഇസി കയ്യിൽ വേണം."),
 ("A","wide","അപ്പോ ക്ലെയിം ചെയ്യുമ്പോഴല്ല, ബില്ലിന് മുമ്പ്."),
 ("V","wide","ആനുകൂല്യം വേണേൽ ഐഇസി ആദ്യം.")],
 "ആനുകൂല്യം വേണേൽ\nഐഇസി ആദ്യം", CTA_EXPORT, theme="faq",
 cap_ml="ഫോറിൻ ട്രേഡ് പോളിസി എന്നാൽ കയറ്റുമതി ഇറക്കുമതിക്ക് കേന്ദ്രം വെക്കുന്ന നിയമങ്ങളും ആനുകൂല്യങ്ങളും. സേവന കയറ്റുമതിക്ക് പോളിസിയിലെ ആനുകൂല്യം വേണമെങ്കിൽ സേവനം ചെയ്യുന്ന ദിവസം ഐഇസി ഉണ്ടായിരിക്കണം. വിദേശ ക്ലയന്റുള്ള ഫ്രീലാൻസർക്ക് അയക്കൂ.",
 cap_en="The Foreign Trade Policy is the central government's rules and benefits for exports and imports. To claim its benefits for service exports, you must hold an IEC on the date the service is rendered. Send this to a freelancer with foreign clients.",
 cap_mg="Foreign Trade Policy ennaal kayattumathi irakkumathikku kendram vekkunna niyamangalum aanukoolyangalum. Seva kayattumathikku policy-yile aanukoolyam venamenkil sevanam cheyyunna divasam IEC undaayirikkanam. Videsha client ulla freelancer-kku ayakkoo.")

duo("ied104", "first_exporter", "A", "fishmarket", "\"സ്റ്റാറ്റസ്\nഹോൾഡർ? ഇൻസ്റ്റ\nസ്റ്റാറ്റസ് ആണോ?\"", [
 ("A","wide","ആന്റണീ, ചെമ്മീൻ കയറ്റുമതി കൂടിയപ്പോൾ ആരോ സ്റ്റാറ്റസ് ഹോൾഡർ എന്ന് പറഞ്ഞു. ഇൻസ്റ്റ സ്റ്റാറ്റസ് ആണോ?"),
 ("V","V","സുമേ, അല്ല. കയറ്റുമതിയിൽ നന്നായി മുന്നേറുന്നവർക്ക് ഫോറിൻ ട്രേഡ് പോളിസി നൽകുന്ന അംഗീകാരമാണ്."),
 ("A","A","അപ്പോ പണം കിട്ടുമോ?"),
 ("V","V","പണമല്ല, ചില സൗകര്യങ്ങൾ. നിബന്ധനകൾ ഡിജിഎഫ്ടി സൈറ്റിൽ നോക്കണം. ആദ്യം ഐഇസി എല്ലാ വർഷവും പുതുക്കി വെക്കണം."),
 ("A","wide","അപ്പോ അംഗീകാരം പിന്നെ, ഐഇസി അപ്ഡേറ്റ് ഇപ്പോൾ."),
 ("V","wide","വലിയ പേരിന് മുമ്പ് ചെറിയ അപ്ഡേറ്റ്.")],
 "വലിയ പേരിന് മുമ്പ്\nചെറിയ അപ്ഡേറ്റ്", CTA_EXPORT, theme="new",
 cap_ml="സ്റ്റാറ്റസ് ഹോൾഡർ എന്നാൽ കയറ്റുമതിയിൽ ഉയർന്ന പ്രകടനമുള്ളവർക്ക് ഫോറിൻ ട്രേഡ് പോളിസി നൽകുന്ന അംഗീകാരം; പണമല്ല, ചില സൗകര്യങ്ങൾ. അതിന് മുമ്പ് ഐഇസി എല്ലാ വർഷവും ഏപ്രിൽ-ജൂൺ കാലത്ത് അപ്ഡേറ്റ് ചെയ്യണം. നിങ്ങളുടേത് അപ്ഡേറ്റ് ആണോ?",
 cap_en="A Status Holder is a recognition under the Foreign Trade Policy for high export performers: privileges, not cash. Before that, the IEC must be updated online every year between April and June. Is yours updated?",
 cap_mg="Status holder ennaal kayattumathiyil uyarnna prakadanam ullavarkku Foreign Trade Policy nalkunna angeekaaram; panamalla, chila saukaryangal. Athinu mumbu IEC ella varshavum April-June kaalathu update cheyyanam. Ningaludethu update aano?")
