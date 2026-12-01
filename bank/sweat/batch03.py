# sweat batch 03 (2 Dec, 00:17 slot): 3D explainers + deeper angles (lock-in vs vesting, milestone vesting, phantom equity, tax for the receiver, advisor equity, dead equity, registered valuer, co-founder or vendor). Facts only from topics.FACTS_SWEAT. Never sweat equity for an agency, never "no tax", no standard %, no company value.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CD, CW = topics.CTA_DEVSHARE, topics.CTA_SWEAT

duo('swd012', 'tech_cofounder', 'A', 'office', '"3 വർഷം ലോക്ക്-ഇൻ\nഉണ്ടല്ലോ, വെസ്റ്റിംഗ്\nവേണ്ട"', [
 ('V', 'V', 'അശ്വതീ, ജീവനക്കാരന് കൊടുത്ത സ്വെറ്റ് ഇക്വിറ്റിക്ക് മൂന്ന് വർഷം ലോക്ക്-ഇൻ ഉണ്ട്. വെസ്റ്റിംഗ് വേണ്ടല്ലോ?'),
 ('A', 'A', 'സുധീറേ, രണ്ടും വേറെയാണ്. ലോക്ക്-ഇൻ വിൽക്കുന്നത് മാത്രം തടയും.'),
 ('V', 'V', 'വെസ്റ്റിംഗോ?'),
 ('A', 'A', 'ജോലി ചെയ്യുന്നതിനനുസരിച്ച് ഷെയർ സ്വന്തമാകുന്നത്. ലോക്ക്-ഇൻ മാത്രമെങ്കിൽ രണ്ടാം മാസം പോയാലും ഷെയർ കയ്യിൽ.'),
 ('V', 'wide', 'ലോക്ക്-ഇൻ പൂട്ട്, വെസ്റ്റിംഗ് കൂലി.'),
 ('A', 'wide', 'രണ്ടും വേണം.')],
 'ലോക്ക്-ഇൻ പൂട്ട്,\nവെസ്റ്റിംഗ് കൂലി', CW, theme='faq',
 cap_ml='സ്വെറ്റ് ഇക്വിറ്റിയുടെ 3 വർഷ ലോക്ക്-ഇൻ ഷെയർ വിൽക്കുന്നത് മാത്രം തടയും; അത് വെസ്റ്റിംഗ് അല്ല. വെസ്റ്റിംഗ് എന്നാൽ ജോലി ചെയ്യുന്നതിനനുസരിച്ച് ഷെയർ സ്വന്തമാകുന്നത്. നേരത്തെ പോകുന്നവരുടെ കാര്യത്തിൽ ഈ വ്യത്യാസം വലുതാണ്. നിങ്ങളുടെ രേഖകളിൽ വെസ്റ്റിംഗ് ഉണ്ടോ?',
 cap_en="The 3-year lock-in on sweat equity only stops selling; it is not vesting. Vesting means shares are earned as the person keeps working. The difference matters when someone leaves early. Do your papers have vesting?",
 cap_mg='Sweat equity-yude 3 varsha lock-in share vilkkunnathu maathram thadayum; athu vesting alla. Vesting ennaal joli cheyyunnathinanusarichu share swanthamaakunnath. Nerathe pokunnavarude kaaryatthil ee vyathyaasam valuthaanu. Ningalude rekhakalil vesting undo?')

duo('swd013', 'dev_for_equity', 'B', 'library', 'സമയം വെച്ചല്ല,\nപണി വെച്ച്\nഷെയർ', [
 ('A', 'wide', 'കിഷോറേ, ഡെവലപ്പർക്ക് ഷെയർ കൊടുക്കുന്നു. വർഷം വെച്ച് വെസ്റ്റിംഗ് ചേരുമോ എന്ന് സംശയം.'),
 ('V', 'V', 'മഞ്ജൂ, മൈൽസ്റ്റോൺ വെസ്റ്റിംഗ് നോക്ക്. എം.വി.പി, ലോഞ്ച്, മെയിന്റനൻസ് എന്നിങ്ങനെ ഘട്ടങ്ങൾ.'),
 ('A', 'A', 'എം.വി.പി എന്നാൽ?'),
 ('V', 'V', 'ആദ്യത്തെ ചെറിയ, ഉപയോഗിക്കാവുന്ന പതിപ്പ്. ഓരോ ഘട്ടം തീരുമ്പോൾ ഒരു ഭാഗം ഷെയർ.'),
 ('A', 'wide', 'പണി തീരും, ഷെയർ വരും.'),
 ('V', 'wide', 'രണ്ട് പേർക്കും വ്യക്തം.')],
 'പണി തീരും,\nഷെയർ വരും', CD, theme='faq',
 cap_ml='മൈൽസ്റ്റോൺ വെസ്റ്റിംഗ്: എം.വി.പി (ആദ്യത്തെ ഉപയോഗിക്കാവുന്ന ചെറിയ പതിപ്പ്), ലോഞ്ച്, മെയിന്റനൻസ് എന്നിങ്ങനെ ഓരോ ഘട്ടം തീരുമ്പോൾ ഷെയറിന്റെ ഒരു ഭാഗം. ഡെവലപ്പർക്കും ഫൗണ്ടർക്കും എന്ത് എപ്പോൾ എന്ന് വ്യക്തമാകും. പൊതുവായ വിവരം മാത്രം. നിങ്ങൾ ഏത് രീതി ആലോചിക്കുന്നു?',
 cap_en='Milestone vesting gives part of the shares as each stage is done: MVP (the first small usable version), launch, maintenance. Both developer and founder know what comes when. General information only. Which way are you considering?',
 cap_mg='Milestone vesting: MVP (aadyatthe upayogikkaavunna cheriya pathippu), launch, maintenance enningane oro ghattam theerumbol share-inte oru bhaagam. Developer-kkum founder-kkum enthu eppol ennu vyakthamaakum. Pothuvaaya vivaram maathram. Ningal ethu reethi aalochikkunnu?')

duo('swd014', 'agency_equity', 'A', 'metro', 'ഷെയർ ഇല്ലാതെ\nലാഭത്തിൽ പങ്ക്:\nഫാന്റം ഇക്വിറ്റി', [
 ('V', 'V', 'ദിവ്യാ, മാർക്കറ്റിംഗ് ഏജൻസിക്ക് വളർച്ചയിൽ പങ്ക് വേണം. പക്ഷേ ഷെയർ കൊടുക്കാൻ താല്പര്യമില്ല.'),
 ('A', 'A', 'ഷാജീ, ഫാന്റം ഇക്വിറ്റി എന്ന് കേട്ടിട്ടുണ്ടോ? ഷെയർ ഇല്ല, കരാർ പ്രകാരമുള്ള ഒരു പങ്ക്.'),
 ('V', 'V', 'എങ്ങനെ?'),
 ('A', 'A', 'കമ്പനി വിറ്റാലോ ലക്ഷ്യം എത്തിയാലോ കരാറിൽ പറഞ്ഞ തുക. ക്യാഷും ചെറിയ വെസ്റ്റിംഗ് സ്റ്റേക്കും മറ്റൊരു വഴി.'),
 ('V', 'wide', 'ഷെയർ ഇല്ലാതെ പങ്കാളിത്തം.'),
 ('A', 'wide', 'കരാർ വ്യക്തമായാൽ.')],
 'ഷെയർ ഇല്ലാതെ\nപങ്കാളിത്തം', CD, theme='faq',
 cap_ml='ഫാന്റം ഇക്വിറ്റി എന്നാൽ ഷെയർ നൽകാതെ കരാർ പ്രകാരം കമ്പനിയുടെ വളർച്ചയിൽ ഒരു പങ്ക് നൽകുന്നത്. പുറത്തുള്ള ഏജൻസിക്കോ ഡെവലപ്പർക്കോ ഇത്, അല്ലെങ്കിൽ ക്യാഷും ചെറിയ വെസ്റ്റിംഗ് സ്റ്റേക്കും, കൺവെർട്ടിബിൾ രീതിയും വഴികളാണ്. പൊതുവായ വിവരം മാത്രം. ഇത് നിങ്ങൾക്ക് പുതിയതാണോ?',
 cap_en='Phantom equity is a contract-based share of the upside without issuing shares. For an outside agency or developer, it is one route, alongside cash plus a smaller vesting stake or a convertible arrangement. General information only. Is this new to you?',
 cap_mg='Phantom equity ennaal share nalkaathe karaar prakaaram company-yude valarcchayil oru panku nalkunnath. Puratthulla agency-kko developer-kko ithu, allenkil cash-um cheriya vesting stake-um, convertible reethiyum vazhikalaanu. Pothuvaaya vivaram maathram. Ithu ningalkku puthiyathaano?')

duo('swd015', 'dev_for_equity', 'B', 'rooftop', '"ഏഞ്ചൽ ടാക്സ് പോയി,\nഇനി ടാക്സേ\nഇല്ല"', [
 ('A', 'wide', 'ജോജോ, ഏഞ്ചൽ ടാക്സ് പോയി എന്ന് വായിച്ചു. ഡെവലപ്പർക്ക് ഷെയർ കൊടുത്താൽ ഇനി ടാക്സേ ഇല്ലല്ലോ?'),
 ('V', 'V', 'ആര്യേ, ഏഞ്ചൽ ടാക്സ് 2025-26 അസസ്മെന്റ് വർഷം മുതൽ ഇല്ല. അത് കമ്പനിയുടെ ഭാഗത്തെ കാര്യം.'),
 ('A', 'A', 'അപ്പോൾ ഷെയർ കിട്ടുന്ന ആളോ?'),
 ('V', 'V', 'അവർക്ക് ടാക്സ് വരാം. വിദേശത്തുള്ള ആളാണെങ്കിൽ ഫെമ നിയമങ്ങളും. ഒരു സി.എയോട് ചോദിച്ചിട്ട് ചെയ്യ്.'),
 ('A', 'wide', 'ഒരു ടാക്സ് പോയി, എല്ലാം പോയില്ല.'),
 ('V', 'wide', 'അതാണ് സത്യം.')],
 'ഒരു ടാക്സ് പോയി,\nഎല്ലാം പോയില്ല', CW, theme='faq',
 cap_ml='ഏഞ്ചൽ ടാക്സ് (സെക്ഷൻ 56(2)(viib)) 2025-26 അസസ്മെന്റ് വർഷം മുതൽ ബാധകമല്ല. പക്ഷേ ഷെയർ കിട്ടുന്ന ആൾക്ക് ടാക്സ് വരാം; വിദേശത്തുള്ളവർക്ക് ഫെമ (വിദേശ വിനിമയ നിയമം) പാലിക്കണം. സി.എയോട് ചോദിക്കുക. ഇത് നിങ്ങൾ അറിഞ്ഞിരുന്നോ?',
 cap_en="Angel tax (Section 56(2)(viib)) no longer applies from AY 2025-26. But the person receiving shares can still be taxed, and non-residents need FEMA (foreign exchange law) compliance. Ask a CA. Did you know this?",
 cap_mg='Angel tax (Section 56(2)(viib)) 2025-26 assessment varsham muthal baadhakamalla. Pakshe share kittunna aalkku tax varaam; videshatthullavarkku FEMA (videsha vinimaya niyamam) paalikkanam. CA-yodu chodikkuka. Ithu ningal arinjirunno?')

duo('swd016', 'tech_cofounder', 'A', 'classroom', 'അഡ്വൈസർ ഒരു\nമീറ്റിംഗിന് വന്നു.\nഷെയർ എന്നേക്കും', [
 ('V', 'V', 'ലക്ഷ്മീ, ഒരു അഡ്വൈസർക്ക് തുടക്കത്തിൽ ഷെയർ കൊടുത്തു. പിന്നെ ഒരു മീറ്റിംഗിന് മാത്രം വന്നു.'),
 ('A', 'A', 'നിധീഷേ, അഡ്വൈസർ ഷെയറിന് ഒരു പരിധി വെക്കണം. അവർ സഹായിക്കുന്ന കാലത്ത് മാത്രം വെസ്റ്റ് ആകണം.'),
 ('V', 'V', 'ഇപ്പോൾ എന്ത് ചെയ്യാം?'),
 ('A', 'A', 'എഴുതിയ കരാർ നോക്ക്. ഇനിയുള്ളവർക്ക് പരിധിയും വെസ്റ്റിംഗും ആദ്യമേ എഴുതുക.'),
 ('V', 'wide', 'സഹായിക്കുന്നിടത്തോളം ഷെയർ.'),
 ('A', 'wide', 'അതാണ് ന്യായം.')],
 'സഹായിക്കുന്നിടത്തോളം\nഷെയർ', CW, theme='faq',
 cap_ml='അഡ്വൈസർമാർക്കുള്ള ഇക്വിറ്റിക്ക് ഒരു പരിധി വെക്കുക; അവർ സഹായിക്കുന്ന കാലത്ത് മാത്രം വെസ്റ്റ് ആകുന്ന രീതിയിൽ എഴുതുക. ഇല്ലെങ്കിൽ ഇടപെടാത്തവരുടെ കയ്യിൽ ഷെയർ നിൽക്കും. പൊതുവായ വിവരം മാത്രം. നിങ്ങൾക്ക് അഡ്വൈസർമാർ ഉണ്ടോ?',
 cap_en="Cap advisor equity and let it vest only while they actually help. Otherwise shares sit with people who are no longer involved. General information only. Do you have advisors?",
 cap_mg='Advisor-maarkkulla equity-kku oru paridhi vekkuka; avar sahaayikkunna kaalatthu maathram vest aakunna reethiyil ezhuthuka. Illenkil idapedaatthavarude kayyil share nilkkum. Pothuvaaya vivaram maathram. Ningalkku advisor-maar undo?')

duo('swd017', 'left_halfway', 'B', 'beach', 'ക്യാപ് ടേബിളിൽ\nനാല് പേർ.\nരണ്ട് പേർ എവിടെ?', [
 ('A', 'wide', 'സനൂപേ, ഇൻവെസ്റ്റർ ചോദിച്ചു: ഷെയർ ഉള്ള ഈ രണ്ട് പേർ ഇപ്പോൾ എന്ത് ചെയ്യുന്നു?'),
 ('V', 'V', 'ഗായത്രീ, അവർ രണ്ട് വർഷം മുമ്പ് പോയി. ഇതിനെയാണ് ഡെഡ് ഇക്വിറ്റി എന്ന് പറയുന്നത്.'),
 ('A', 'A', 'ഇൻവെസ്റ്റർക്ക് എന്താ പ്രശ്നം?'),
 ('V', 'V', 'ജോലി ചെയ്യാത്തവരുടെ കയ്യിൽ വലിയ ഭാഗം. ഇനി ലീവർ നിബന്ധനയും വാങ്ങിയെടുക്കൽ വ്യവസ്ഥയും ആദ്യമേ എഴുതുക.'),
 ('A', 'wide', 'പോയവർ, പക്ഷേ ഷെയർ ഇവിടെ.'),
 ('V', 'wide', 'അതാണ് ഡെഡ് ഇക്വിറ്റി.')],
 'പോയവർ,\nപക്ഷേ ഷെയർ ഇവിടെ', CW, theme='faq',
 cap_ml='ഡെഡ് ഇക്വിറ്റി എന്നാൽ ഇപ്പോൾ കമ്പനിയിൽ ഇല്ലാത്തവരുടെ കയ്യിലുള്ള ഷെയർ. ഇത് ഇൻവെസ്റ്റർമാരെ ആശങ്കപ്പെടുത്തും. വെസ്റ്റിംഗ്, ഗുഡ് ലീവർ, ബാഡ് ലീവർ, വെസ്റ്റ് ആകാത്ത ഷെയർ തിരിച്ചു വാങ്ങൽ ഇവ ആദ്യമേ എഴുതുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ ക്യാപ് ടേബിളിൽ ഇങ്ങനെ ഉണ്ടോ?',
 cap_en="Dead equity is shares held by people no longer involved in the company, and it worries investors. Write vesting, good-leaver / bad-leaver terms and buy-back of unvested shares from the start. General information only. Is there any in your cap table?",
 cap_mg='Dead equity ennaal ippol company-yil illaatthavarude kayyilulla share. Ithu investor-maare aashankappeduthum. Vesting, good leaver, bad leaver, vest aakaattha share thirichu vaangal iva aadyame ezhuthuka. Pothuvaaya vivaram maathram. Ningalude cap table-il ingane undo?')

duo('swd018', 'tech_cofounder', 'A', 'hospital', 'സ്വെറ്റ് ഇക്വിറ്റിക്ക്\n"രജിസ്റ്റേർഡ് വാല്യൂവർ"\nആര്?', [
 ('V', 'V', 'നിഷാ, ജീവനക്കാരന് സ്വെറ്റ് ഇക്വിറ്റി കൊടുക്കാൻ രജിസ്റ്റേർഡ് വാല്യൂവറുടെ റിപ്പോർട്ട് വേണം എന്ന്. ആരാ അത്?'),
 ('A', 'A', 'രാജീവേ, ഷെയറിന്റെ മൂല്യം കണക്കാക്കാൻ അംഗീകാരമുള്ള വിദഗ്ധൻ. സ്വെറ്റ് ഇക്വിറ്റിക്ക് അവരുടെ റിപ്പോർട്ട് വേണം.'),
 ('V', 'V', 'വേറെ എന്തൊക്കെ?'),
 ('A', 'A', 'ഷെയർഹോൾഡർമാരുടെ സ്പെഷ്യൽ റെസല്യൂഷൻ, പരിധികൾ. ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം, പുറത്തുള്ള ഏജൻസിക്ക് പറ്റില്ല.'),
 ('V', 'wide', 'മൂല്യം കടലാസിൽ, സമ്മതം യോഗത്തിൽ.'),
 ('A', 'wide', 'അതാണ് ക്രമം.')],
 'മൂല്യം കടലാസിൽ,\nസമ്മതം യോഗത്തിൽ', CW, theme='faq',
 cap_ml='കമ്പനീസ് ആക്ട് സെക്ഷൻ 54 പ്രകാരം സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം: സ്പെഷ്യൽ റെസല്യൂഷനും രജിസ്റ്റേർഡ് വാല്യൂവറുടെ (ഷെയർ മൂല്യം കണക്കാക്കാൻ അംഗീകാരമുള്ള വിദഗ്ധൻ) റിപ്പോർട്ടും പരിധികളും വേണം. പുറത്തുള്ള ഏജൻസിക്ക് ഇത് പറ്റില്ല. പൊതുവായ വിവരം മാത്രം. ഇത് നിങ്ങൾക്ക് പുതിയതാണോ?',
 cap_en="Under Section 54 of the Companies Act, sweat equity is only for employees and directors: it needs a special resolution, a registered valuer's report (an approved expert who values the shares) and stays within limits. It can't go to an outside agency. General information only. Is this new to you?",
 cap_mg='Companies Act Section 54 prakaaram sweat equity jeevanakkaarkkum director-maarkkum maathram: special resolution-um registered valuer-ude (share moolyam kanakkaakkaan amgeekaaramulla vidagdhan) report-um paridhikalum venam. Puratthulla agency-kku ithu pattilla. Pothuvaaya vivaram maathram. Ithu ningalkku puthiyathaano?')

duo('swd019', 'tech_cofounder', 'B', 'gym', 'കോ-ഫൗണ്ടറോ\nഷെയർ വാങ്ങുന്ന\nവെണ്ടറോ?', [
 ('A', 'wide', 'വരുണേ, ഒരു ഡെവലപ്പർ പറയുന്നു അവൻ കോ-ഫൗണ്ടർ ആണെന്ന്. ആഴ്ചയിൽ രണ്ട് മണിക്കൂർ മാത്രം വരും.'),
 ('V', 'V', 'സ്വാതീ, ഒരു ചോദ്യം: മുഴുവൻ സമയം, ദീർഘകാലം കൂടെ നിൽക്കുമോ? എങ്കിൽ കോ-ഫൗണ്ടർ.'),
 ('A', 'A', 'അല്ലെങ്കിലോ?'),
 ('V', 'V', 'ഷെയർ വാങ്ങി പണി ചെയ്യുന്ന വെണ്ടർ. രണ്ട് പേരെയും വേറെ രീതിയിൽ കൈകാര്യം ചെയ്യണം: ഷെയറും നിബന്ധനയും.'),
 ('A', 'wide', 'പേരല്ല, പങ്കാളിത്തമാണ് നോക്കേണ്ടത്.'),
 ('V', 'wide', 'കൃത്യം.')],
 'പേരല്ല,\nപങ്കാളിത്തം നോക്കുക', CD, theme='faq',
 cap_ml='ഒരാൾ യഥാർത്ഥ കോ-ഫൗണ്ടറാണോ (മുഴുവൻ സമയം, ദീർഘകാലം) അതോ ഷെയറിന് പകരം പണി ചെയ്യുന്ന വെണ്ടറാണോ എന്ന് ആദ്യം തീരുമാനിക്കുക. രണ്ട് പേർക്കും ഷെയറും നിബന്ധനകളും വ്യത്യസ്തമായിരിക്കണം. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ ടീമിൽ ആരാണ് ഏത്?',
 cap_en="First decide whether someone is a real co-founder (full-time, long-term) or a vendor paid in equity. The shares and the terms should differ for each. General information only. Who is which in your team?",
 cap_mg='Oraal yathaarththa co-founder aano (muzhuvan samayam, deerghakaalam) atho share-nu pakaram pani cheyyunna vendor aano ennu aadyam theerumaanikkuka. Randu perkkum share-um nibandhanakalum vyathyasthamaayirikkanam. Pothuvaaya vivaram maathram. Ningalude team-il aaraanu eth?')
