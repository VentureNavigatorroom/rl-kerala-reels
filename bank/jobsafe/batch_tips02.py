# jobsafe tips 02 (3 Dec): tip reels, theme="tip". Facts only from topics.FACTS_JOBSAFE. 1 employer, 1 job seeker.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('jst003', 'employer_fix', 'A', 'hospital', 'PF പിടിച്ചു.\nഅടച്ചത്\nരണ്ട് മാസം വൈകി', [
 ('V', 'V', 'ലക്ഷ്മീ, ക്യാഷ് കുറവായിരുന്നു. സ്റ്റാഫിന്റെ PF പിടിച്ചു, പക്ഷേ അടയ്ക്കാൻ രണ്ട് മാസം വൈകി.'),
 ('A', 'A', 'ജോസഫേ, പിടിച്ച PF സ്റ്റാഫിന്റെ പണമാണ്, അടച്ചേ പറ്റൂ. വൈകിയാൽ പലിശയും നഷ്ടപരിഹാരവും ചേർത്ത് തിരിച്ചു പിടിക്കാം.'),
 ('V', 'V', 'അപ്പോ ഇനി എന്ത് ചെയ്യും?'),
 ('A', 'A', 'ഉടനെ അടയ്ക്ക്. സ്റ്റാഫിനോട് തുറന്ന് പറയ്. ഇനി ശമ്പളത്തിന് മുമ്പേ PF തുക മാറ്റി വെക്ക്.'),
 ('V', 'wide', 'ആദ്യം PF, പിന്നെ ബാക്കി.'),
 ('A', 'wide', 'അതാണ് ശരി.')],
 'ആദ്യം PF,\nപിന്നെ ബാക്കി', topics.CTA_PFCHECK, theme='tip',
 cap_ml='ശമ്പളത്തിൽ നിന്ന് പിടിച്ച PF (പ്രോവിഡന്റ് ഫണ്ട്) അടയ്ക്കണം; വൈകിയാൽ പലിശയും നഷ്ടപരിഹാരവും ചേർത്ത് തിരിച്ചു പിടിക്കാം, സ്റ്റാഫിന്റെ വിശ്വാസവും പോകും. ശമ്പളത്തിന് മുമ്പേ PF തുക മാറ്റി വെക്കുക. നിങ്ങൾ എങ്ങനെയാണ് ചെയ്യുന്നത്?',
 cap_en='PF (Provident Fund) deducted from salaries must be deposited; if it is late it can be recovered with interest and damages, and staff trust goes too. Set the PF amount aside before paying salaries. How do you handle it?',
 cap_mg='Shambalathil ninnu pidicha PF (Provident Fund) adaykkanam; vaikiyaal palishayum nashtaparihaaravum cherthu thirichu pidikkaam, staff-nte vishwaasavum pokum. Shambalathinu munpe PF thuka maatti vekkuka. Ningal enganeyaanu cheyyunnath?')

duo('jst004', 'job_seeker', 'B', 'gym', 'ജോലിക്ക് മുമ്പ്\nനോക്കേണ്ട\n4 സൂചനകൾ', [
 ('A', 'wide', 'ജസ്റ്റിനേ, ഒരു ജോലി ഓഫർ വന്നു. സേഫ് ആണോ എന്ന് എങ്ങനെ അറിയും?'),
 ('V', 'V', 'റിയേ, നാല് കാര്യം. ഒന്ന്, ജോലി കിട്ടാൻ പണം ചോദിച്ചാൽ നിൽക്ക്. രണ്ട്, കമ്പനി വിവരം നോക്കി ഉറപ്പാക്കാൻ പറ്റണം.'),
 ('A', 'A', 'ബാക്കി രണ്ട്?'),
 ('V', 'V', 'ഇന്ന് തന്നെ ഒപ്പിടണം എന്ന തിരക്ക്. പിന്നെ രസീത് ഇല്ലാതെ ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങി വെക്കൽ.'),
 ('A', 'wide', 'നാലിൽ ഒന്ന് കണ്ടാൽ ഞാൻ ചോദ്യം ചോദിക്കും.'),
 ('V', 'wide', 'ചോദ്യം നിന്റെ അവകാശം.')],
 'ചോദ്യം\nനിന്റെ അവകാശം', topics.CTA_OFFERCHECK, theme='tip',
 cap_ml='ജോലി ഓഫറിലെ നാല് സൂചനകൾ: ജോലി കിട്ടാൻ പണം ചോദിക്കൽ, ഉറപ്പാക്കാൻ പറ്റാത്ത കമ്പനി വിവരം, ഇന്ന് തന്നെ ഒപ്പിടാനുള്ള തിരക്ക്, രസീത് ഇല്ലാതെ ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങി വെക്കൽ. ഒന്ന് കണ്ടാൽ ചോദിക്കുക, ഉറപ്പാക്കുക. ഇതിൽ ഏതാണ് നിങ്ങൾ കണ്ടിട്ടുള്ളത്?',
 cap_en='Four warning signs in a job offer: being asked for money to get the job, company details you cannot verify, pressure to sign the same day, and originals kept without a written receipt. If you see one, ask and verify. Which have you seen?',
 cap_mg='Joli offer-ile naalu soochanakal: joli kittaan panam chodikkal, urappaakkaan pattaattha company vivaram, innu thanne oppidaanulla thirakku, raseethu illaathe original certificate vaangi vekkal. Onnu kandaal chodikkuka, urappaakkuka. Ithil ethaanu ningal kandittullath?')
