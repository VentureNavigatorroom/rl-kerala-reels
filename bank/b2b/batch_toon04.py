# b2b toon series ep 8 (4 Dec, 08:17 refill), SHORT format. A large company's vendor form: legal name, GSTIN, Udyam number;
# their 90-day payment term vs the 45-day Udyam limit; check TDS. Facts only from topics.FACTS_B2B. Not legal advice.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('bzx08', 'corporate_vendor', 'B', {'A': 'ഹരി', 'B': 'അപ്പൂപ്പൻ'}, 'വലിയ കമ്പനിയുടെ\nവെണ്ടർ ഫോം.\n"പണം 90 ദിവസത്തിൽ"', [
 ('A', 'അപ്പൂപ്പാ, വലിയ കമ്പനി വെണ്ടർ ഫോം അയച്ചു. അതിൽ പണം 90 ദിവസത്തിൽ എന്ന്.'),
 ('B', 'നിന്റെ ഉദ്യം നമ്പർ ഫോമിൽ എഴുത്. മൈക്രോ, സ്മോൾ സപ്ലയർക്ക് 45 ദിവസമാണ് പരമാവധി.'),
 ('A', 'വൈകിയാലോ?'),
 ('B', 'വാങ്ങുന്നവർ പലിശ കൊടുക്കണം. പരാതിക്ക് എംഎസ്എംഇ സമാധാൻ പോർട്ടൽ ഉണ്ട്.')],
 {'title': 'വെണ്ടർ ഫോമിൽ', 'rows': [('പേര്, ജിഎസ്ടിഐഎൻ', 'രേഖയിലുള്ളതുപോലെ'), ('ഉദ്യം നമ്പർ', 'എഴുതുക'), ('പണം', '45 ദിവസത്തിനകം')], 'total': ('ടിഡിഎസ്', 'ബാധകമാണോ നോക്കുക')},
 ['ഫോം ഒപ്പിടും മുമ്പ് പേയ്മെന്റ് ദിവസം വായിക്കുക.', 'ഉദ്യം നമ്പർ ഇൻവോയ്സിലും.'], 'ഉദ്യം നമ്പർ\nഫോമിലും ഇൻവോയ്സിലും', topics.CTA_DEAL,
 mentor='B', series='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ', ep=8, next='രണ്ട് കമ്പനി ഒന്നിച്ച് ഒരു ടെൻഡർ', scene='office', theme='faq',
 cap_ml='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ, എപ്പിസോഡ് 8: വലിയ കമ്പനിയുടെ വെണ്ടർ ഫോമിൽ നിയമപരമായ പേര്, GSTIN (ജിഎസ്ടി രജിസ്ട്രേഷൻ നമ്പർ), ഉദ്യം നമ്പർ (MSME രജിസ്ട്രേഷൻ) എന്നിവ എഴുതുക. ഉദ്യം ഉള്ള മൈക്രോ, സ്മോൾ സപ്ലയർക്ക് സമ്മതിച്ച ദിവസത്തിനകം പണം കിട്ടണം, എന്നാൽ 45 ദിവസത്തിൽ കൂടരുത്; വൈകിയാൽ വാങ്ങുന്നവർ പലിശ കൊടുക്കണം, പരാതിക്ക് MSME Samadhaan പോർട്ടൽ. TDS (പണം കൊടുക്കുമ്പോൾ പിടിക്കുന്ന നികുതി) ബാധകമാണോ എന്നും നോക്കുക. പൊതുവിവരം മാത്രം. നിങ്ങൾക്ക് ഉദ്യം ഉണ്ടോ?',
 cap_en="Hari's First Company Deal, episode 8: on a large company's vendor form, write your legal name, GSTIN (GST registration number) and Udyam number (MSME registration). Udyam micro and small suppliers must be paid within the agreed time, never more than 45 days; if the buyer is late, interest is owed, and the MSME Samadhaan portal takes complaints. Also check whether TDS (tax deducted when paying) applies. General information only. Do you have Udyam?",
 cap_mg='Hariyude aadya company deal, episode 8: valiya company-ude vendor form-il niyamaparamaaya peru, GSTIN (GST registration number), Udyam number (MSME registration) ennivayezhuthuka. Udyam ulla micro, small supplier-kku sammathicha divasathinakam panam kittanam, ennaal 45 divasathil koodaruthu; vaikiyaal vaangunnavar palisha kodukkanam, paraathikku MSME Samadhaan portal. TDS (panam kodukkumbol pidikkunna nikuthi) baadhakamaano ennum nokkuka. Pothuvivaram maathram. Ningalkku Udyam undo?')
