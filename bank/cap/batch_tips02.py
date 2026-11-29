# cap tips 02 (30 Nov), theme="tip". Facts only from topics.FACTS_CAP. No value, price or fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_CAPTABLE, CTA_SHARES = topics.CTA_CAPTABLE, topics.CTA_SHARES

duo('ctt002', 'messy_shares', 'A', 'library', 'ക്യാപ് ടേബിൾ\nഒത്തുനോക്കാൻ\n3 രേഖകൾ', [('A', 'wide', 'അനൂപേ, ക്യാപ് ടേബിൾ ശരിയാണോ എന്ന് എന്തുമായി ഒത്തുനോക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഒന്ന്: ഷെയർ സർട്ടിഫിക്കറ്റുകൾ അല്ലെങ്കിൽ ഡീമാറ്റ് രേഖകൾ.'), ('A', 'A', 'രണ്ടും മൂന്നും?'), ('V', 'V', 'രണ്ട്: രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, കമ്പനിയുടെ ഷെയർഹോൾഡർ പട്ടിക. മൂന്ന്: ഓരോ ഇഷ്യൂവിന്റെയും കൈമാറ്റത്തിന്റെയും ROC ഫയലിംഗ്.'), ('A', 'wide', 'മൂന്നിലും ഒരേ പേര്, ഒരേ എണ്ണം.'), ('V', 'wide', 'മൂന്നും ഒത്താൽ ടേബിൾ ശരി.')],
 'മൂന്നും ഒത്താൽ\nടേബിൾ ശരി', CTA_CAPTABLE, theme='tip',
 cap_ml='ക്യാപ് ടേബിൾ ഒത്തുനോക്കാൻ 3 രേഖകൾ: ഷെയർ സർട്ടിഫിക്കറ്റ് അല്ലെങ്കിൽ ഡീമാറ്റ് രേഖ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, ഓരോ ഇഷ്യൂവിന്റെയും കൈമാറ്റത്തിന്റെയും ROC ഫയലിംഗ്. നിങ്ങളുടേത് മൂന്നും ഒത്തോ?',
 cap_en='Three records your cap table must match: share certificates or demat records, the register of members (the company\'s own shareholder list), and the ROC filings for every share issue and transfer. Same names, same numbers. Do all three agree?',
 cap_mg='Cap table otthunokkaan 3 rekhakal: share certificate allenkil demat rekha, register of members, oro issue-inteyum transfer-inteyum ROC filing. Ningaludethu moonnum ottho?')

duo('ctt003', 'demat_due', 'B', 'office', 'പുതിയ ഷെയർ\nഇറക്കും മുമ്പ്\n3 ചോദ്യം', [('A', 'wide', 'രാഹുലേ, അടുത്ത മാസം പുതിയ ഷെയർ ഇറക്കണം. മുമ്പ് എന്ത് നോക്കണം?'), ('V', 'V', 'നേഹേ, ഒന്ന്: നമ്മൾ സ്മോൾ കമ്പനിയാണോ? അല്ലെങ്കിൽ ഇഷ്യൂ ഡീമാറ്റിൽ മാത്രം.'), ('A', 'A', 'രണ്ടാമത്?'), ('V', 'V', 'പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഷെയർ ഇഷ്യൂവിന് മുമ്പ് ഡീമാറ്റിലാക്കണം. മൂന്ന്: അലോട്ട്മെന്റിന് ശേഷം PAS-3.'), ('A', 'wide', 'പിന്നെ രജിസ്റ്ററും ക്യാപ് ടേബിളും പുതുക്കണം.'), ('V', 'wide', 'ചോദ്യം ആദ്യം, ഷെയർ പിന്നെ.')],
 'ചോദ്യം ആദ്യം,\nഷെയർ പിന്നെ', CTA_SHARES, theme='tip',
 cap_ml='പുതിയ ഷെയർ ഇറക്കും മുമ്പ്: സ്മോൾ കമ്പനി ആണോ (അല്ലെങ്കിൽ ഡീമാറ്റിൽ മാത്രം), പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഷെയർ ഡീമാറ്റിലാണോ, അലോട്ട്മെന്റിന് ശേഷം PAS-3 (റിട്ടേൺ ഓഫ് അലോട്ട്മെന്റ്). നിങ്ങൾ ഏത് ഘട്ടത്തിൽ?',
 cap_en="Before a new share issue: are you a small company (if not, demat only)? Are promoters' and directors' shares already in demat? After allotment, file PAS-3, the return of allotment, and update the register and cap table. Which step are you on?",
 cap_mg='Puthiya share irakkum mumpu: small company aano (allenkil demat-il maathram), promoters-inteyum directors-inteyum share demat-ilaano, allotment-inu sesham PAS-3. Ningal ethu ghattathil?')

duo('ctt004', 'founder_split', 'A', 'classroom', 'ഷെയർ വാക്ക്\nകൊടുക്കും മുമ്പ്\n3 പടി', [('A', 'wide', 'ആദർശേ, ഒരു അഡ്വൈസർക്ക് കുറച്ച് ഷെയർ തരാമെന്ന് പറയാൻ പോകുന്നു. എങ്ങനെ ചെയ്യണം?'), ('V', 'V', 'നിമ്മീ, ഒന്ന്: വാക്കായി അല്ല, എഴുതി വെക്കുക. എത്ര, എപ്പോൾ, എന്തിന്.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'രണ്ട്: ബോർഡിന്റെയും ഷെയർഹോൾഡർമാരുടെയും ശരിയായ അംഗീകാരം. മൂന്ന്: ക്യാപ് ടേബിളിൽ കാണിക്കുക.'), ('A', 'wide', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ ചോദ്യം ഉണ്ടാകില്ല.'), ('V', 'wide', 'എഴുതി, അംഗീകരിച്ച്, കാണിച്ച്.')],
 'എഴുതി, അംഗീകരിച്ച്,\nകാണിച്ച്', CTA_SHARES, theme='tip',
 cap_ml='അഡ്വൈസർക്കോ ആദ്യകാല സഹായിക്കോ ഷെയർ വാഗ്ദാനം ചെയ്യുമ്പോൾ 3 പടി: എഴുതി വെക്കുക, ശരിയായി അംഗീകരിക്കുക, ക്യാപ് ടേബിളിൽ കാണിക്കുക. നിങ്ങൾ ആർക്കെങ്കിലും വാഗ്ദാനം ചെയ്തിട്ടുണ്ടോ?',
 cap_en='About to promise an adviser some shares? Three steps: write it down (how many, when, for what), get it approved properly, and show it in the cap table. Then it never surprises an investor. Have you promised any?',
 cap_mg='Adviser-kko aadyakaala sahaayikko share vaagdaanam cheyyumpol 3 padi: ezhuthi vekkuka, shariyaayi angeekarikkuka, cap table-il kaanikkuka. Ningal aarkkenkilum vaagdaanam cheythittundo?')

duo('ctt005', 'pre_round', 'B', 'rooftop', 'റൗണ്ടിന് മുമ്പ്\nഡൈല്യൂഷൻ:\n2 കോളം', [('A', 'wide', 'ശ്യാമേ, അടുത്ത റൗണ്ടിൽ ഞങ്ങളുടെ ശതമാനം എത്ര കുറയും എന്ന് എങ്ങനെ കാണാം?'), ('V', 'V', 'ആര്യേ, ക്യാപ് ടേബിളിൽ രണ്ട് കോളം: റൗണ്ടിന് മുമ്പ്, റൗണ്ടിന് ശേഷം.'), ('A', 'A', 'ആരെയൊക്കെ ചേർക്കണം?'), ('V', 'V', 'ഓരോ ഫൗണ്ടറും, നിലവിലെ ഇൻവെസ്റ്റർമാരും, ഇസോപ് പൂളും, പുതിയ ഇൻവെസ്റ്ററും. ഓരോരുത്തരുടെ ഷെയർ ആകെ ഷെയർ കൊണ്ട് ഹരിക്കുക.'), ('A', 'wide', 'അപ്പോൾ ഒപ്പിടും മുമ്പ് എല്ലാവരും കാണും.'), ('V', 'wide', 'മുമ്പും ശേഷവും, ഒറ്റനോട്ടത്തിൽ.')],
 'മുമ്പും ശേഷവും,\nഒറ്റനോട്ടത്തിൽ', CTA_CAPTABLE, theme='tip',
 cap_ml='ഡൈല്യൂഷൻ കാണാൻ ക്യാപ് ടേബിളിൽ 2 കോളം: റൗണ്ടിന് മുമ്പും ശേഷവും. ഫൗണ്ടർമാർ, ഇൻവെസ്റ്റർമാർ, ഇസോപ് പൂൾ, പുതിയ ഇൻവെസ്റ്റർ എല്ലാവരും. ഓരോരുത്തരുടെ ഷെയർ ÷ ആകെ ഷെയർ. നിങ്ങൾ ഈ കോളം ഉണ്ടാക്കിയോ?',
 cap_en="See dilution before you sign: two columns in the cap table, before and after the round, listing every founder, existing investor, the ESOP pool and the new investor. Each holder's shares divided by total shares gives the percentage. Built yours?",
 cap_mg='Dilution kaanaan cap table-il 2 column: round-inu mumpum sheshavum. Founders, investors, ESOP pool, puthiya investor ellaavarum. Oro aalude share / aake share. Ningal ee column undaakkiyo?')
