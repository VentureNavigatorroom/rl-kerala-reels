# inc tips 03 (2 Dec, 00:17 slot), theme="tip". CURRICULUM inc angles 2, 6, 8, 9. Facts only from topics.FACTS_INC. No amounts, never promise selection or a grant, never say a scheme is open.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CI, CS = topics.CTA_INCUBATION, topics.CTA_SCHEME

duo('ibt006', 'campus_founder', 'A', 'office', 'ഇൻകുബേറ്ററിൽ\nഅപേക്ഷിക്കും മുമ്പ്\n4 ഫയൽ', [
 ('V', 'V', 'അൽഫിയേ, അടുത്ത ആഴ്ച ഇൻകുബേറ്റർ അപേക്ഷ. എന്താ റെഡിയാക്കേണ്ടത്?'),
 ('A', 'A', 'ജിതിനേ, ഒന്ന്: കമ്പനി രേഖകൾ. രണ്ട്: ഡി.പി.ഐ.ഐ.ടി അംഗീകാരം ഉണ്ടെങ്കിൽ അത്.'),
 ('V', 'V', 'പിന്നെ?'),
 ('A', 'A', 'മൂന്ന്: ചെറിയ പിച്ച് ഡെക്ക്. നാല്: ലളിതമായ കണക്ക് പ്രൊജക്ഷൻ. പിന്നെ സെലക്ഷൻ അവരുടെ തീരുമാനം.'),
 ('V', 'wide', 'നാല് ഫയൽ, ഒരു ഫോൾഡർ.'),
 ('A', 'wide', 'എല്ലാ അപേക്ഷയ്ക്കും വീണ്ടും ഉപയോഗിക്കാം.')],
 'നാല് ഫയൽ,\nഒരു ഫോൾഡർ', CI, theme='tip',
 cap_ml='ഇൻകുബേറ്റർ അപേക്ഷയ്ക്ക് മുമ്പ് ഒരു ഫോൾഡർ: കമ്പനി രേഖകൾ, ഡി.പി.ഐ.ഐ.ടി (സ്റ്റാർട്ടപ്പ് അംഗീകാരം നൽകുന്ന വകുപ്പ്) അംഗീകാരം ഉണ്ടെങ്കിൽ, ചെറിയ പിച്ച് ഡെക്ക്, ലളിതമായ പ്രൊജക്ഷൻ. സെലക്ഷൻ ഇൻകുബേറ്ററിന്റെ തീരുമാനമാണ്. നിങ്ങളുടെ ഫോൾഡർ റെഡിയാണോ?',
 cap_en="One folder before applying to an incubator: company documents, DPIIT recognition if you have it, a short pitch deck and simple projections. Selection is the incubator's decision. Is your folder ready?",
 cap_mg='Incubator apekshaykku mumbu oru folder: company rekhakal, DPIIT (startup amgeekaaram nalkunna vakuppu) amgeekaaram undenkil, cheriya pitch deck, lalithamaaya projection. Selection incubator-inte theerumaanamaanu. Ningalude folder ready aano?')

duo('ibt007', 'incubator_offer', 'B', 'library', 'പണമില്ലാത്ത\nഇൻകുബേഷൻ:\nശരിക്കും എന്ത് കിട്ടും?', [
 ('A', 'wide', 'സിറാജേ, ഇൻകുബേറ്റർ പണം തരില്ല എന്ന് പറഞ്ഞു. പിന്നെ എന്തിന് ചേരണം?'),
 ('V', 'V', 'ദിയേ, ലിസ്റ്റ് നോക്ക്: സ്ഥലം, മെന്റർമാർ, ലാബ് അല്ലെങ്കിൽ ഫാബ് ലാബ്, ക്ലൗഡ് ക്രെഡിറ്റ്, നിയമ സഹായം.'),
 ('A', 'A', 'ഇനിയും?'),
 ('V', 'V', 'ഇൻവെസ്റ്റർ ബന്ധം, മാർക്കറ്റ് ബന്ധം, ഡി.പി.ഐ.ഐ.ടി അപേക്ഷയ്ക്ക് സപ്പോർട്ട് ലെറ്റർ. നിനക്ക് വേണ്ടത് ഏതാണെന്ന് നോക്കി ചേര്.'),
 ('A', 'wide', 'പണമല്ല, വഴിയാണ് കിട്ടുന്നത്.'),
 ('V', 'wide', 'അത് ചെറുതല്ല.')],
 'പണമല്ല,\nവഴിയാണ് കിട്ടുന്നത്', CI, theme='tip',
 cap_ml='പണം തരാത്ത ഇൻകുബേറ്ററും ഇവ തരാം: സ്ഥലം, മെന്റർമാർ, ലാബ് അല്ലെങ്കിൽ ഫാബ് ലാബ്, ക്ലൗഡ് ക്രെഡിറ്റ്, നിയമ സഹായം, ഇൻവെസ്റ്റർ, മാർക്കറ്റ് ബന്ധങ്ങൾ, സപ്പോർട്ട് ലെറ്റർ. നിങ്ങൾക്ക് ഇതിൽ ഏതാണ് ഏറ്റവും വേണ്ടത്?',
 cap_en="An incubator that gives no cash can still give space, mentors, lab or Fab Lab access, cloud credits, legal help, investor and market connects, and support letters. Which one do you need most?",
 cap_mg='Panam tharaattha incubator-um iva tharaam: sthalam, mentor-maar, lab allenkil Fab Lab, cloud credit, niyama sahaayam, investor, market bandhangal, support letter. Ningalkku ithil ethaanu ettavum vendath?')

duo('ibt008', 'grant_received', 'A', 'home', 'ഗ്രാന്റ് പണം:\nഇതിന് പറ്റില്ല\nഎന്ന ലിസ്റ്റ്', [
 ('V', 'V', 'നീതൂ, ഗ്രാന്റ് പണം കൊണ്ട് ഓഫീസ് വാടക അടയ്ക്കാമോ?'),
 ('A', 'A', 'ബേസിലേ, സാധാരണ പറ്റില്ല. ഫൗണ്ടർ ശമ്പളവും വാടകയും പല ഗ്രാന്റുകളിലും അനുവദിക്കില്ല.'),
 ('V', 'V', 'അപ്പോൾ എന്തിന് ഉപയോഗിക്കാം?'),
 ('A', 'A', 'അനുമതി രേഖയിൽ പറഞ്ഞ കാര്യങ്ങൾക്ക് മാത്രം. ആദ്യ ദിവസം തന്നെ ആ ലിസ്റ്റ് പ്രിന്റ് എടുത്ത് വെക്ക്.'),
 ('V', 'wide', 'ലിസ്റ്റ് നോക്കി ചെലവ്.'),
 ('A', 'wide', 'തിരിച്ചടവ് ഒഴിവാക്കാം.')],
 'ലിസ്റ്റ് നോക്കി\nചെലവ്', CS, theme='tip',
 cap_ml='പല ഗ്രാന്റുകളിലും ഫൗണ്ടർ ശമ്പളവും വാടകയും അനുവദിക്കില്ല. അനുമതി രേഖയിൽ പറഞ്ഞ കാര്യങ്ങൾക്ക് മാത്രം ചെലവാക്കുക; അല്ലെങ്കിൽ പണം തിരിച്ചു നൽകേണ്ടി വരാം. നിങ്ങളുടെ അനുമതി രേഖ വായിച്ചോ?',
 cap_en="Many grants don't allow founder salaries or rent. Spend only on what the sanction letter lists, or you may have to return the money. Have you read yours?",
 cap_mg='Pala grant-ukalilum founder shambalavum vaadakayum anuvadikkilla. Anumathi rekhayil paranja kaaryangalkku maathram chelavaakkuka; allenkil panam thirichu nalkendi varaam. Ningalude anumathi rekha vaayicho?')

duo('ibt009', 'grant_hunt', 'B', 'metro', 'സ്കീം തുറന്നോ?\n2 മിനിറ്റിൽ\nഉറപ്പാക്കാം', [
 ('A', 'wide', 'സനലേ, വാട്സ്ആപ്പിൽ ഒരു സ്കീമിന്റെ പോസ്റ്റർ വന്നു. ഇന്ന് അവസാന ദിവസം എന്ന്.'),
 ('V', 'V', 'ആമിനേ, ആദ്യം സ്കീമിന്റെ ഔദ്യോഗിക സൈറ്റ് തുറക്ക്. ഇപ്പോഴത്തെ കോൾ ഉണ്ടോ, അവസാന തീയതി എന്ത്.'),
 ('A', 'A', 'പോസ്റ്ററിലെ ലിങ്ക് മതിയോ?'),
 ('V', 'V', 'ഇല്ല. സർക്കാർ സൈറ്റ് സ്വയം തിരഞ്ഞ് തുറക്ക്. പണം ചോദിക്കുന്ന ഇടനിലക്കാരെ സൂക്ഷിക്ക്.'),
 ('A', 'wide', 'പോസ്റ്റർ അല്ല, സൈറ്റ്.'),
 ('V', 'wide', 'എപ്പോഴും.')],
 'പോസ്റ്റർ അല്ല,\nസൈറ്റ്', CS, theme='tip',
 cap_ml='ഒരു സ്കീം തുറന്നിട്ടുണ്ടോ എന്ന് അറിയാൻ ഔദ്യോഗിക സൈറ്റ് സ്വയം തിരഞ്ഞ് തുറക്കുക: ഇപ്പോഴത്തെ കോളും അവസാന തീയതിയും അവിടെ നോക്കുക. ഫോർവേഡ് ചെയ്ത പോസ്റ്ററിലെ ലിങ്കും പണം ചോദിക്കുന്ന ഇടനിലക്കാരും സൂക്ഷിക്കുക. നിങ്ങൾക്ക് ഇങ്ങനെ പോസ്റ്റർ വന്നിട്ടുണ്ടോ?',
 cap_en="To know if a scheme is open, search for and open the official site yourself and check the live call and last date. Be careful with links in forwarded posters and middlemen asking for money. Have you received one?",
 cap_mg='Oru scheme thurannittundo ennu ariyaan audyogika site swayam thiranju thurakkuka: ippozhatthe call-um avasaana theeyathiyum avide nokkuka. Forward cheytha poster-ile link-um panam chodikkunna idanilakkaarum sookshikkuka. Ningalkku ingane poster vannittundo?')
