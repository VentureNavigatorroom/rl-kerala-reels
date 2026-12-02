# lean tips 02 (2 Dec, 19:17 refill), theme="tip". Facts only from topics.FACTS_LEAN.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('lnt005', 'mvp_builder', 'A', 'office', 'ഓരോ ടെസ്റ്റിനും\nഒരു കാർഡ്', [('A', 'wide', 'രാഹുലേ, ടെസ്റ്റുകൾ കുഴഞ്ഞുപോകുന്നു.'), ('V', 'V', 'നേഹ, ഓരോന്നിനും ഒരു കാർഡ്: സംശയം, ടെസ്റ്റ്, പാസ് മാർക്ക്, അവസാന തീയതി.'), ('A', 'A', 'ഫലം വന്നാൽ?'), ('V', 'V', 'അതേ കാർഡിൽ: എന്ത് കിട്ടി, തീരുമാനം: തുടരണോ, ഒന്ന് മാറ്റണോ, പിവറ്റോ.')],
 'ഒരു ടെസ്റ്റ്,\nഒരു കാർഡ്', topics.CTA_LEAN, theme='tip',
 cap_ml='ടിപ്പ്: ഓരോ ടെസ്റ്റിനും ഒരു കാർഡ് എഴുതൂ: ഏത് സംശയം, എന്ത് ടെസ്റ്റ്, പാസ് മാർക്ക്, അവസാന തീയതി. ഫലം വന്നാൽ അതേ കാർഡിൽ: എന്ത് കിട്ടി, എന്ത് തീരുമാനം. നിങ്ങളുടെ അടുത്ത ടെസ്റ്റ് കാർഡ് എന്താണ്?',
 cap_en="Tip: write one card per test: the doubt, the test, the pass mark, the end date. When results come in, add what you got and your decision on the same card. What's on your next test card?",
 cap_mg='Tip: oro test-inum oru card ezhuthu: ethu samshayam, enthu test, pass mark, avasaana theeyathi. Phalam vannaal athe card-il: enthu kitti, enthu theerumaanam. Ningalude aduthha test card enthaanu?')

duo('lnt006', 'interview_mistake', 'B', 'metro', 'അഭിനന്ദനം കിട്ടിയാൽ\nഒരു ചെറിയ\nചോദ്യം കൂടി', [('A', 'wide', 'കിരണേ, എല്ലാവരും നല്ല ഐഡിയ എന്ന് പറയുന്നു.'), ('V', 'V', 'അഞ്ജലീ, അപ്പോൾ ഒരു ചെറിയ ഉറപ്പ് ചോദിക്ക്: ഒരു പ്രീ-ഓർഡർ, ഒരു മീറ്റിംഗ് സമയം, അല്ലെങ്കിൽ ഒരാളെ പരിചയപ്പെടുത്തൽ.'), ('A', 'A', 'അവർ ഒഴിഞ്ഞുമാറിയാൽ?'), ('V', 'V', 'അതും ഒരു ഉത്തരമാണ്. അഭിനന്ദനം തെളിവല്ല.')],
 'അഭിനന്ദനം\nതെളിവല്ല', topics.CTA_LEAN, theme='tip',
 cap_ml='ടിപ്പ്: ആരെങ്കിലും "നല്ല ഐഡിയ" എന്ന് പറഞ്ഞാൽ ഒരു ചെറിയ ഉറപ്പ് ചോദിക്കൂ: ഒരു പ്രീ-ഓർഡർ, ഒരു മീറ്റിംഗ് സമയം, അല്ലെങ്കിൽ മറ്റൊരാളെ പരിചയപ്പെടുത്തൽ. ഒഴിഞ്ഞുമാറിയാൽ അതും ഉത്തരമാണ്. നിങ്ങൾക്ക് എത്ര ഉറപ്പുകൾ കിട്ടി?',
 cap_en="Tip: when someone says 'great idea', ask for a small commitment: a pre-order, a meeting slot, or an introduction to someone. If they dodge, that's an answer too. How many commitments have you got?",
 cap_mg='Tip: aarenkilum "nalla idea" ennu paranjaal oru cheriya urappu chodikku: oru pre-order, oru meeting samayam, allenkil mattoraale parichayappeduthal. Ozhinjumaariyaal athum uttharamaanu. Ningalkku ethra urappukal kitti?')

duo('lnt007', 'app_first_trap', 'A', 'office', 'ഏറ്റവും\nചെലവ് കുറഞ്ഞ\nടെസ്റ്റ് ആദ്യം', [('A', 'wide', 'രാഹുലേ, ഏത് ടെസ്റ്റ് ആദ്യം ചെയ്യണം?'), ('V', 'V', 'നേഹ, ഏണി പോലെ: ആദ്യം ഒരു മെസ്സേജ്, പിന്നെ ഒരു പേജ്, പിന്നെ കൈകൊണ്ട് സർവീസ്, അവസാനം ആപ്പ്.'), ('A', 'A', 'ഓരോ പടിയും കഴിഞ്ഞാൽ?'), ('V', 'V', 'പാസ് മാർക്ക് കിട്ടിയാൽ മാത്രം അടുത്ത പടി.')],
 'മെസ്സേജ്, പേജ്,\nകൈ, ആപ്പ്', topics.CTA_LEAN, theme='tip',
 cap_ml='ടിപ്പ്: ടെസ്റ്റുകൾ ഏണി പോലെ: ആദ്യം ഒരു മെസ്സേജ്, പിന്നെ ഒരു ലളിതമായ പേജ്, പിന്നെ കൈകൊണ്ട് ചെയ്യുന്ന സർവീസ്, അവസാനം ആപ്പ്. പാസ് മാർക്ക് കിട്ടിയാൽ മാത്രം അടുത്ത പടി. നിങ്ങൾ ഏത് പടിയിലാണ്?',
 cap_en="Tip: treat tests like a ladder: a message first, then a simple page, then a service done by hand, and the app last. Climb only when you hit the pass mark. Which step are you on?",
 cap_mg='Tip: tests eni pole: aadyam oru message, pinne oru lalithamaaya page, pinne kaikondu cheyyunna service, avasaanam app. Pass mark kittiyaal maathram aduthha padi. Ningal ethu padiyilaanu?')

duo('lnt008', 'pivot_point', 'B', 'metro', 'ഓരോ ടെസ്റ്റിനും\nശേഷം\nമൂന്ന് വരി', [('A', 'wide', 'കിരണേ, പഠിച്ചതൊക്കെ മറന്നുപോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഓരോ ടെസ്റ്റിനും ശേഷം മൂന്ന് വരി എഴുതൂ: എന്ത് പ്രതീക്ഷിച്ചു, എന്ത് നടന്നു, അടുത്തത് എന്ത്.'), ('A', 'A', 'ടീമിനും കാണിക്കാം.'), ('V', 'V', 'അതെ, ഒരേ തെറ്റ് വീണ്ടും ചെയ്യില്ല.')],
 'പ്രതീക്ഷ, ഫലം,\nഅടുത്തത്', topics.CTA_PIVOT, theme='tip',
 cap_ml='ടിപ്പ്: ഓരോ ടെസ്റ്റിനും ശേഷം മൂന്ന് വരി എഴുതൂ: എന്ത് പ്രതീക്ഷിച്ചു, എന്ത് നടന്നു, അടുത്തത് എന്ത്. ഈ ലേണിംഗ് ലോഗ് ടീമിനും ഭാവിയിലെ പിച്ചിനും ഉപകാരപ്പെടും. നിങ്ങൾ എഴുതി വെക്കാറുണ്ടോ?',
 cap_en="Tip: after every test, write three lines: what you expected, what happened, what's next. This learning log helps your team and your future pitch. Do you keep one?",
 cap_mg='Tip: oro test-inum shesham moonnu vari ezhuthu: enthu pratheekshichu, enthu nadannu, aduthathu enthu. Ee learning log team-inum bhaaviyile pitch-inum upakaarappedum. Ningal ezhuthi vekkaarundo?')
