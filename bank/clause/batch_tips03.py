# clause tips 03 (2 Dec, 00:17 slot), theme="tip". Facts only from topics.FACTS_CLAUSE. General information, not legal advice; no interest % or stamp duty figures.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CC, CR = topics.CTA_CLAUSE, topics.CTA_REDFLAG

duo('clt006', 'late_payment', 'A', 'office', 'ചെറുകിട സപ്ലയർ:\n45 ദിവസം\nഓർത്തു വെക്കുക', [
 ('V', 'V', 'റസിയേ, വലിയ കമ്പനിക്ക് സാധനം കൊടുത്തു. അവർ 120 ദിവസം കഴിഞ്ഞ് തരാം എന്ന്.'),
 ('A', 'A', 'ദിലീപേ, നീ രജിസ്റ്റർ ചെയ്ത മൈക്രോ, ചെറുകിട സപ്ലയർ ആണെങ്കിൽ എം.എസ്.എം.ഇ.ഡി ആക്ട് സഹായിക്കും.'),
 ('V', 'V', 'എങ്ങനെ?'),
 ('A', 'A', 'സമ്മതിച്ച സമയത്ത്, പരമാവധി 45 ദിവസം. എഴുതിയ കരാർ ഇല്ലെങ്കിൽ 15 ദിവസം. വൈകിയാൽ കരാർ എന്ത് പറഞ്ഞാലും കൂട്ടുപലിശ.'),
 ('V', 'wide', 'നിയമം ചെറിയവർക്കൊപ്പം.'),
 ('A', 'wide', 'അറിഞ്ഞാൽ മാത്രം.')],
 'നിയമം ചെറിയവർക്കൊപ്പം,\nഅറിഞ്ഞാൽ മാത്രം', CR, theme='tip',
 cap_ml='എം.എസ്.എം.ഇ.ഡി ആക്ട് (ചെറുകിട സംരംഭ നിയമം) പ്രകാരം രജിസ്റ്റർ ചെയ്ത മൈക്രോ, ചെറുകിട സപ്ലയർമാർക്ക് സമ്മതിച്ച സമയത്ത്, പരമാവധി 45 ദിവസത്തിനകം, എഴുതിയ കരാർ ഇല്ലെങ്കിൽ 15 ദിവസത്തിനകം പണം നൽകണം. വൈകിയാൽ കരാർ എന്ത് പറഞ്ഞാലും കൂട്ടുപലിശ വരും. പൊതുവായ വിവരം മാത്രം. നിങ്ങൾക്ക് പണം വൈകുന്നുണ്ടോ?',
 cap_en="Under the MSMED Act, registered micro and small suppliers must be paid within the agreed time, never more than 45 days, or 15 days with no written agreement. Late payment carries compound interest whatever the contract says. General information only. Are your payments delayed?",
 cap_mg='MSMED Act (cherukida samrambha niyamam) prakaaram register cheytha micro, cherukida supplier-maarkku sammathicha samayatthu, paramaavadhi 45 divasathinakam, ezhuthiya karaar illenkil 15 divasathinakam panam nalkanam. Vaikiyaal karaar enthu paranjaalum koottupalisha varum. Pothuvaaya vivaram maathram. Ningalkku panam vaikunnundo?')

duo('clt007', 'dev_contract', 'B', 'library', '"വെബ്സൈറ്റ്"\nഎന്ന ഒരു വാക്ക്\nപോരാ', [
 ('A', 'wide', 'ജെറിൻ, കരാറിൽ വെബ്സൈറ്റ് നിർമ്മാണം എന്ന് മാത്രം. അത് മതിയോ?'),
 ('V', 'V', 'ഫാത്തിമേ, പോരാ. ഡെലിവറബിൾസ് എഴുത്: എത്ര പേജ്, ഏതൊക്കെ ഫീച്ചർ, ആര് കണ്ടന്റ് തരും.'),
 ('A', 'A', 'പിന്നെ?'),
 ('V', 'V', 'അക്സെപ്റ്റൻസ്: പണി പൂർത്തിയായി എന്ന് എങ്ങനെ തീരുമാനിക്കും. ഇത് ഇല്ലെങ്കിൽ പിന്നെ തർക്കം.'),
 ('A', 'wide', 'എന്ത്, എപ്പോൾ തീർന്നു.'),
 ('V', 'wide', 'രണ്ടും എഴുതുക.')],
 'എന്ത്, എപ്പോൾ\nതീർന്നു: എഴുതുക', CC, theme='tip',
 cap_ml='"വെബ്സൈറ്റ്" അല്ലെങ്കിൽ "ആപ്പ്" എന്ന ഒരു വാക്ക് കരാറിൽ പോരാ. ഡെലിവറബിൾസ് (എന്തൊക്കെ കിട്ടും: പേജുകൾ, ഫീച്ചറുകൾ) ഉം അക്സെപ്റ്റൻസ് (പണി തീർന്നു എന്ന് എങ്ങനെ തീരുമാനിക്കും) ഉം എഴുതുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ കരാറിൽ ഇവ ഉണ്ടോ?',
 cap_en='One word like "website" or "app" is not enough in a contract. Write the deliverables (what you get: pages, features) and acceptance criteria (how you decide it is done). General information only. Does your contract have them?',
 cap_mg='"Website" allenkil "app" enna oru vaakku karaaril poraa. Deliverables (enthokke kittum: pages, features)-um acceptance (pani theernnu ennu engane theerumaanikkum)-um ezhuthuka. Pothuvaaya vivaram maathram. Ningalude karaaril iva undo?')

duo('clt008', 'about_to_sign', 'A', 'rooftop', 'കരാറിലെ "പിഴ"\nതുക മുഴുവൻ\nകിട്ടുമോ?', [
 ('V', 'V', 'ജ്യോതീ, വൈകിയാൽ വലിയ പിഴ എന്ന് കരാറിൽ എഴുതി. മുഴുവൻ വാങ്ങാമല്ലോ?'),
 ('A', 'A', 'ഷിനോജേ, അങ്ങനെ ഉറപ്പില്ല. കോൺട്രാക്ട് ആക്ടിലെ സെക്ഷൻ 74 പ്രകാരം കോടതി ന്യായമായ നഷ്ടപരിഹാരം നൽകും, എഴുതിയ തുക വരെ.'),
 ('V', 'V', 'അപ്പോൾ എഴുതിയത് ഒരു പരിധി മാത്രം?'),
 ('A', 'A', 'അതെ. യഥാർത്ഥ നഷ്ടത്തോട് ചേർന്ന തുക എഴുതുക, അതിന്റെ കാരണവും.'),
 ('V', 'wide', 'വലിയ പിഴയല്ല, ന്യായമായ തുക.'),
 ('A', 'wide', 'അതാണ് നിൽക്കുന്നത്.')],
 'വലിയ പിഴയല്ല,\nന്യായമായ തുക', CC, theme='tip',
 cap_ml='കരാറിലെ "പിഴ" തുക മുഴുവൻ കിട്ടും എന്ന് ഉറപ്പില്ല: ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ടിലെ സെക്ഷൻ 74 പ്രകാരം കോടതികൾ എഴുതിയ തുക വരെയുള്ള ന്യായമായ നഷ്ടപരിഹാരമാണ് നൽകുക. യഥാർത്ഥ നഷ്ടത്തോട് ചേർന്ന തുക എഴുതുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ കരാറിൽ പിഴ എങ്ങനെ?',
 cap_en="A 'penalty' figure in a contract isn't automatically paid in full: under Section 74 of the Indian Contract Act, courts award reasonable compensation up to the stated amount. Write a figure tied to real loss. General information only. How is it written in yours?",
 cap_mg='Karaarile "pizha" thuka muzhuvan kittum ennu urappilla: Indian Contract Act-ile Section 74 prakaaram kodathikal ezhuthiya thuka vareyulla nyaayamaaya nashtaparihaaramaanu nalkuka. Yathaarththa nashtathodu chernna thuka ezhuthuka. Pothuvaaya vivaram maathram. Ningalude karaaril pizha engane?')

duo('clt009', 'dev_contract', 'B', 'home', 'കരാർ നിർത്തിയാൽ\nചെയ്ത പണിക്ക്\nആര് തരും?', [
 ('A', 'wide', 'അഫ്സലേ, ക്ലയന്റിന് ഏത് സമയത്തും കരാർ നിർത്താം എന്ന്. എനിക്ക് അങ്ങനെ ഒരു വരിയുമില്ല.'),
 ('V', 'V', 'ലീനേ, ഒരു വശത്തിന് മാത്രം നിർത്താനുള്ള അവകാശം. ചെയ്ത പണിയുടെ പണവും ഇല്ല.'),
 ('A', 'A', 'എന്ത് ചോദിക്കണം?'),
 ('V', 'V', 'രണ്ട് വശത്തിനും നോട്ടീസോടെ നിർത്താം, നിർത്തുന്ന ദിവസം വരെയുള്ള പണിക്ക് പണം. അത് എഴുതി വാങ്ങ്.'),
 ('A', 'wide', 'നിർത്താം, പക്ഷേ ചെയ്തതിന് പണം.'),
 ('V', 'wide', 'ന്യായം.')],
 'നിർത്താം, പക്ഷേ\nചെയ്തതിന് പണം', CR, theme='tip',
 cap_ml='ഒരു വശത്തിന് മാത്രം കരാർ നിർത്താനുള്ള അവകാശം, ചെയ്ത പണിക്ക് പണമില്ലാതെ: ഇത് ഒരു റെഡ് ഫ്ലാഗാണ്. രണ്ട് വശത്തിനും നോട്ടീസോടെ നിർത്താനും നിർത്തുന്ന ദിവസം വരെയുള്ള പണിക്ക് പണം നൽകാനും എഴുതുക. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ കരാറിൽ ഇത് എങ്ങനെ?',
 cap_en="A right for only one side to terminate, with no payment for work done, is a red flag. Write that both sides can end it with notice and that work done up to that day is paid. General information only. How does yours read?",
 cap_mg='Oru vashathinu maathram karaar nirtthaanulla avakaasham, cheytha panikku panamillaathe: ithu oru red flag aanu. Randu vashathinum notice-ode nirtthaanum nirtthunna divasam vareyulla panikku panam nalkaanum ezhuthuka. Pothuvaaya vivaram maathram. Ningalude karaaril ithu engane?')
