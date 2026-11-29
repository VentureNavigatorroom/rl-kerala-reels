# lean tips 01 (29 Nov evening), theme="tip". Facts only from topics.FACTS_LEAN.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('lnt001', 'mvp_builder', 'A', 'office', 'MVP ആപ്പ്\nആകണമെന്നില്ല', [('A', 'wide', 'രാഹുലേ, MVP എന്ന് പറയുമ്പോൾ എപ്പോഴും ആപ്പ് ആണോ?'), ('V', 'V', 'നേഹ, അല്ല. ഒരു പ്രീ-ഓർഡർ പേജ് ആകാം.'), ('A', 'A', 'വേറെ?'), ('V', 'V', 'കൈകൊണ്ട് ചെയ്യുന്ന സർവീസ്, പിന്നിൽ ആളുകൾ ചെയ്യുന്ന "ഓട്ടോമാറ്റിക്" സർവീസ്, അല്ലെങ്കിൽ കുറച്ച് കസ്റ്റമർമാരുമായി പൈലറ്റ്.'), ('A', 'wide', 'സംശയം ടെസ്റ്റ് ചെയ്യുന്ന ഏറ്റവും ചെറുത്.'), ('V', 'wide', 'അത് തിരഞ്ഞെടുക്കൂ.')],
 'ഏറ്റവും ചെറിയ\nടെസ്റ്റ്', topics.CTA_LEAN, theme='tip',
 cap_ml='ടിപ്പ്: MVP (മിനിമം വയബിൾ പ്രോഡക്റ്റ്) ആപ്പ് ആകണമെന്നില്ല. പ്രീ-ഓർഡർ പേജ്, കൈകൊണ്ട് ചെയ്യുന്ന സർവീസ്, പിന്നിൽ ആളുകൾ ചെയ്യുന്ന "ഓട്ടോമാറ്റിക്" സർവീസ്, കുറച്ച് പേരുമായി പൈലറ്റ്: നിങ്ങളുടെ സംശയം ടെസ്റ്റ് ചെയ്യുന്ന ഏറ്റവും ചെറുത് തിരഞ്ഞെടുക്കൂ. നിങ്ങൾക്ക് ഏതാണ് ചേരുന്നത്?',
 cap_en="Tip: an MVP (minimum viable product) doesn't have to be an app. A pre-order page, a service done by hand, an 'automatic' service with people behind it, or a pilot with a few customers: pick the smallest one that tests your doubt. Which fits yours?",
 cap_mg='Tip: MVP app aakanamennilla. Pre-order page, kaikondu cheyyunna service, pinnil aalukal cheyyunna "automatic" service, kurachu perumaayi pilot: ningalude samshayam test cheyyunna ettavum cheruthu thiranjedukku. Ningalkku ethaanu cherunnathu?')

duo('lnt002', 'preorder_test', 'B', 'metro', 'ടെസ്റ്റിന് മുമ്പ്\nപാസ് മാർക്ക്', [('A', 'wide', 'കിരണേ, പാസ് മാർക്ക് എങ്ങനെ എഴുതും?'), ('V', 'V', 'അഞ്ജലീ, ലളിതമായി: എത്ര പേരോട് ചോദിക്കും, അതിൽ എത്ര പേർ പണം തന്നാൽ തുടരും.'), ('A', 'A', 'എപ്പോൾ എഴുതണം?'), ('V', 'V', 'ടെസ്റ്റ് തുടങ്ങുന്നതിന് മുമ്പ്. ടീമിനോടും പറയൂ, പിന്നെ മാറ്റരുത്.'), ('A', 'wide', 'എഴുതി വെച്ചാൽ തീരുമാനം എളുപ്പം.'), ('V', 'wide', 'അതെ.')],
 'മുമ്പേ എഴുതൂ,\nമാറ്റരുത്', topics.CTA_PIVOT, theme='tip',
 cap_ml='ടിപ്പ്: ഓരോ ടെസ്റ്റിനും മുമ്പ് പാസ് മാർക്ക് എഴുതൂ: എത്ര പേരോട് ചോദിക്കും, അതിൽ എത്ര പേർ പണം തന്നാൽ തുടരും. ടീമിനോട് പറയൂ, പിന്നെ മാറ്റരുത്. ഫലം വന്നാൽ തീരുമാനം എളുപ്പം. നിങ്ങളുടെ അടുത്ത ടെസ്റ്റിന്റെ പാസ് മാർക്ക് എന്താണ്?',
 cap_en="Tip: before every test, write the pass mark: how many people you'll ask, and how many must pay for you to continue. Tell your team and don't change it; then the decision is easy when results come in. What's the pass mark for your next test?",
 cap_mg='Tip: oro test-inum mumbu pass mark ezhuthu: ethra perodu chodikkum, athil ethra per panam thannaal thudarum. Team-inodu parayu, pinne maattaruthu. Phalam vannaal theerumaanam eluppam. Ningalude adutha test-inte pass mark enthaanu?')

duo('lnt003', 'interview_mistake', 'A', 'office', 'ശരിയായ\nമൂന്ന്\nചോദ്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമറോട് എന്ത് ചോദിക്കണം?'), ('V', 'V', 'നേഹ, ഒന്ന്: ഈ പ്രശ്നം അവസാനം എപ്പോൾ വന്നു?'), ('A', 'A', 'രണ്ട്?'), ('V', 'V', 'അന്ന് എന്ത് ചെയ്തു? മൂന്ന്: അതിന് എത്ര പണവും സമയവും ചെലവായി?'), ('A', 'wide', 'ഭാവിയല്ല, കഴിഞ്ഞത് ചോദിക്കുക.'), ('V', 'wide', 'അതാണ് സത്യം പറയുന്നത്.')],
 'കഴിഞ്ഞത്\nചോദിക്കൂ', topics.CTA_LEAN, theme='tip',
 cap_ml='ടിപ്പ്: കസ്റ്റമർ ഇന്റർവ്യൂവിൽ മൂന്ന് ചോദ്യങ്ങൾ: ഈ പ്രശ്നം അവസാനം എപ്പോൾ വന്നു? അന്ന് എന്ത് ചെയ്തു? എത്ര പണവും സമയവും ചെലവായി? "വാങ്ങുമോ" എന്ന ഭാവി ചോദ്യത്തേക്കാൾ സത്യം പറയുന്നത് കഴിഞ്ഞ കാര്യങ്ങളാണ്. നിങ്ങൾ ഇങ്ങനെ ചോദിക്കാറുണ്ടോ?',
 cap_en="Tip: three interview questions: when did this problem last happen? What did you do? What did it cost you in money and time? Past behaviour tells you more than 'would you buy?'. Do you ask this way?",
 cap_mg='Tip: customer interview-il moonnu chodyangal: ee prashnam avasaanam eppol vannu? Annu enthu cheythu? Ethra panavum samayavum chelavaayi? "Vaangumo" enna bhaavi chodyathekkaal sathyam parayunnathu kazhinja kaaryangalaanu. Ningal ingane chodikkaarundo?')

duo('lnt004', 'pivot_point', 'B', 'metro', 'തുടരണോ,\nമാറ്റണോ,\nപിവറ്റോ?', [('A', 'wide', 'കിരണേ, ടെസ്റ്റ് കഴിഞ്ഞു. ഇനി എന്ത് തീരുമാനിക്കും?'), ('V', 'V', 'അഞ്ജലീ, പാസ് മാർക്ക് കിട്ടിയാൽ തുടരുക.'), ('A', 'A', 'കുറച്ച് മാത്രം കിട്ടിയാലോ?'), ('V', 'V', 'ഒരു കാര്യം മാറ്റി വീണ്ടും ടെസ്റ്റ്. ഒട്ടും ഇല്ലെങ്കിൽ കസ്റ്റമറോ പ്രശ്നമോ ചാനലോ മാറ്റി പിവറ്റ്.'), ('A', 'wide', 'മൂന്ന് വഴി, ഫലം നോക്കി.'), ('V', 'wide', 'തോന്നൽ നോക്കിയല്ല.')],
 'ഫലം നോക്കി\nതീരുമാനം', topics.CTA_PIVOT, theme='tip',
 cap_ml='ടിപ്പ്: ഓരോ ടെസ്റ്റിനും ശേഷം മൂന്ന് വഴി: പാസ് മാർക്ക് കിട്ടിയാൽ തുടരുക; കുറച്ച് കിട്ടിയാൽ ഒരു കാര്യം മാറ്റി വീണ്ടും ടെസ്റ്റ്; ഒട്ടും ഇല്ലെങ്കിൽ കസ്റ്റമറോ പ്രശ്നമോ ചാനലോ മാറ്റി പിവറ്റ്. തോന്നലല്ല, ഫലം തീരുമാനിക്കട്ടെ. നിങ്ങളുടെ അവസാന ടെസ്റ്റിന്റെ ഫലം എന്തായിരുന്നു?',
 cap_en='Tip: after every test there are three ways forward: hit the pass mark, continue; partly there, change one thing and test again; nothing, pivot by changing the customer, the problem or the channel. Let the result decide, not your feelings. What did your last test show?',
 cap_mg='Tip: oro test-inum shesham moonnu vazhi: pass mark kittiyaal thudaruka; kurachu kittiyaal oru kaaryam maatti veendum test; ottum illenkil customer-o prashnamo channel-o maatti pivot. Thonnalalla, phalam theerumaanikkatte. Ningalude avasaana test-inte phalam enthaayirunnu?')
